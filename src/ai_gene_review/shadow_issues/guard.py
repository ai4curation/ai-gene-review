"""Detect text that would notify people on upstream trackers.

GitHub turns some text in commit messages, pull-request titles and bodies, and
issue comments into notifications or cross-reference events on *other*
repositories:

- a full issue or pull-request URL (``https://github.com/org/repo/issues/12``),
- the shorthand ``org/repo#12`` (and ``org/repo@<sha>`` for commits),
- an ``@handle`` mention outside code.

Shadowing an upstream tracker must never do either, so every commit message or
PR text we write is checked with :func:`find_notification_hazards`. Text inside
committed *files* creates no cross-reference, so cached issue threads may keep
their URLs and handles; the danger is only text GitHub renders as a message.

This module uses only the standard library so that it can run as a script from
a git ``commit-msg`` hook or a Claude Code hook without the project environment::

    python3 src/ai_gene_review/shadow_issues/guard.py MESSAGE_FILE [...]

The scheduled comment sweep passes ``--jsonl``: each line of the file is a JSON
object with the posted text in ``body`` and a link to it in ``url``, and every
hazard is reported against that link (see :func:`find_hazards_in_items`).

>>> find_notification_hazards("Fixes #12 in this repo")
[]
>>> [h.kind for h in find_notification_hazards("See geneontology/go-annotation#6606")]
['shorthand_reference']
>>> [h.kind for h in find_notification_hazards("https://github.com/geneontology/go-annotation/issues/6606")]
['url_reference']
>>> [h.text for h in find_notification_hazards("thanks @ValWood and @cmungall")]
['@ValWood']
>>> find_notification_hazards("mail noreply@anthropic.com; `@decorator` in code")
[]
>>> find_notification_hazards("Co-authored-by: bot <1+a[bot]@users.noreply.github.com>")
[]
>>> [h.text for h in find_notification_hazards("Thanks @ValWood.")]
['@ValWood']
>>> find_notification_hazards("Shadow work for go-annotation 6606 (issues/go-annotation/6606)")
[]
"""

from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

OWN_REPO = "ai4curation/ai-gene-review"
# Our own GitHub App handles cannot notify an upstream curator, and the mention
# responder in .github/workflows/ai.yml only fires on the prose form.
OWN_APP_HANDLES = frozenset({"ai4c-agent", "ai4c-reviewer"})
ALLOWED_HANDLES = frozenset({"cmungall"}) | OWN_APP_HANDLES

_FENCED_CODE = re.compile(r"```.*?(```|\Z)", re.DOTALL)
_INLINE_CODE = re.compile(r"`[^`\n]*`")
_URL_REF = re.compile(
    r"https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+)/(?:issues|pull|discussions|commit)/\w+",
    re.IGNORECASE,
)
_SHORTHAND_REF = re.compile(
    r"(?<![\w/.-])([\w.-]+)/([\w.-]+)(?:#\d+|@[0-9a-f]{7,40}\b)"
)
# An ``@`` that ends an email local part (``x@lbl.gov``, ``1+bot[bot]@users.noreply``)
# is not a mention: GitHub needs a non-word character before it and no domain after it.
_MENTION = re.compile(
    r"(?<![\w`.@/\]+-])@([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))\b(?!\.\w)"
)


@dataclass(frozen=True)
class Hazard:
    """One piece of text that would notify someone outside this repository."""

    kind: str
    text: str

    def __str__(self) -> str:
        return f"{self.kind}: {self.text}"


def _strip_code(text: str) -> str:
    """Remove fenced and inline code, which GitHub never links.

    >>> _strip_code("a `@x` b\\n```\\n@y\\n```\\nc")
    'a  b\\n\\nc'
    """
    return _INLINE_CODE.sub("", _FENCED_CODE.sub("", text))


def _is_own(owner: str, repo: str) -> bool:
    return f"{owner}/{repo}".lower() == OWN_REPO


def find_notification_hazards(
    text: str, allowed_handles: frozenset[str] = ALLOWED_HANDLES
) -> list[Hazard]:
    """Return every reference or mention in ``text`` that reaches another repository.

    References to this repository and mentions of ``allowed_handles`` are permitted.

    >>> find_notification_hazards("ai4curation/ai-gene-review#5 and @CMungall")
    []
    >>> [h.kind for h in find_notification_hazards("geneontology/go-ontology@0123abcd")]
    ['shorthand_reference']
    """
    prose = _strip_code(text)
    hazards: list[Hazard] = []
    for m in _URL_REF.finditer(prose):
        if not _is_own(m.group(1), m.group(2)):
            hazards.append(Hazard("url_reference", m.group(0)))
    without_urls = _URL_REF.sub("", prose)
    for m in _SHORTHAND_REF.finditer(without_urls):
        if not _is_own(m.group(1), m.group(2)):
            hazards.append(Hazard("shorthand_reference", m.group(0)))
    allowed = {h.lower() for h in allowed_handles}
    for m in _MENTION.finditer(without_urls):
        if m.group(1).lower() not in allowed:
            hazards.append(Hazard("mention", m.group(0)))
    return hazards


def strip_git_comments(text: str) -> str:
    """Drop the ``#`` comment lines git adds to a commit-message template.

    >>> strip_git_comments("Title\\n# Please enter the commit message\\nBody")
    'Title\\nBody'
    """
    return "\n".join(line for line in text.splitlines() if not line.startswith("#"))


# The ``--jsonl`` contract with the comment sweep in
# .github/workflows/upstream-notification-guard.yml, which builds each line with
# jq; tests/test_shadow_issues.py checks the workflow against these names.
JSONL_FLAG = "--jsonl"
ITEM_URL_KEY = "url"
ITEM_BODY_KEY = "body"

# Exit codes: hazards found, or a --jsonl file whose every item was unreadable
# (a broken collection, which must not read as clean or as a leak). Neither is 1,
# which is what an unhandled Python exception exits with, so a crash is never
# reported as a leak.
EXIT_HAZARD = 3
EXIT_NOTHING_CHECKED = 2


@dataclass(frozen=True)
class ItemCheck:
    """Result of checking JSON-lines items: hazards by url, and lines not checked."""

    hazards: list[tuple[str, Hazard]]
    skipped: list[str]
    checked: int

    @property
    def nothing_checked(self) -> bool:
        """True when there were items but none could be read.

        >>> ItemCheck([], ["line 1: no url"], 0).nothing_checked
        True
        >>> ItemCheck([], [], 0).nothing_checked
        False
        """
        return bool(self.skipped) and self.checked == 0


def find_hazards_in_items(lines: Iterable[str]) -> ItemCheck:
    """Check JSON-lines items (``{"url": ..., "body": ...}``); pair hazards with urls.

    Blank lines are skipped silently and a missing or null ``body`` counts as empty
    text. A line that is not a JSON object with a ``url`` is not checked; it is
    reported in ``skipped`` so that a collection fault never reads as a leak.

    >>> lines = [
    ...     '{"url": "u1", "body": "fine"}',
    ...     '',
    ...     '{"url": "u2", "body": "see geneontology/go-annotation#1"}',
    ...     '{"url": "u3", "body": null}',
    ...     'not json',
    ...     '{"body": "no url"}',
    ... ]
    >>> result = find_hazards_in_items(lines)
    >>> [(url, h.kind) for url, h in result.hazards]
    [('u2', 'shorthand_reference')]
    >>> result.skipped
    ['line 5: not valid JSON', 'line 6: no url']
    >>> result.checked
    3
    """
    hazards: list[tuple[str, Hazard]] = []
    skipped: list[str] = []
    checked = 0
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            skipped.append(f"line {number}: not valid JSON")
            continue
        if not isinstance(item, dict) or not item.get(ITEM_URL_KEY):
            skipped.append(f"line {number}: no {ITEM_URL_KEY}")
            continue
        checked += 1
        for hazard in find_notification_hazards(item.get(ITEM_BODY_KEY) or ""):
            hazards.append((item[ITEM_URL_KEY], hazard))
    return ItemCheck(hazards, skipped, checked)


def main(argv: list[str]) -> int:
    """Check each named file; exit 3 on any hazard (2: a ``--jsonl`` file unread).

    With ``--commit-msg`` the files are git commit messages, whose ``#`` lines are
    template comments; otherwise (PR bodies, where ``#`` starts a heading) every
    line is checked. With ``--jsonl`` each file holds one posted item per line
    (see :func:`find_hazards_in_items`); hazards are reported by item url and kind
    only, so the offending text is not repeated. Each skipped line is reported as a
    GitHub Actions ``::warning`` annotation without failing the check, but a file
    whose every item was skipped exits 2: a collection that checked nothing must
    not read as clean.
    """
    commit_msg = "--commit-msg" in argv
    jsonl = JSONL_FLAG in argv
    found = False
    nothing_checked = False
    for name in (a for a in argv if a not in ("--commit-msg", JSONL_FLAG)):
        text = Path(name).read_text(encoding="utf-8")
        if jsonl:
            result = find_hazards_in_items(text.splitlines())
            for reason in result.skipped:
                print(f"::warning::{name}: skipped {reason}")
            if result.nothing_checked:
                nothing_checked = True
                print(
                    f"{name}: none of {len(result.skipped)} items could be read; "
                    "the collection is broken, so nothing was checked.",
                    file=sys.stderr,
                )
            for url, hazard in result.hazards:
                found = True
                print(f"{url}: {hazard.kind}", file=sys.stderr)
            continue
        if commit_msg:
            text = strip_git_comments(text)
        for hazard in find_notification_hazards(text):
            found = True
            print(f"{name}: {hazard}", file=sys.stderr)
    if found:
        print(
            "Upstream references or @mentions would notify curators. Refer to an "
            "upstream issue by its folder (issues/<tracker>/<number>) instead, and "
            "mention no one but @cmungall or our own GitHub Apps.",
            file=sys.stderr,
        )
    if found:
        return EXIT_HAZARD
    return EXIT_NOTHING_CHECKED if nothing_checked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
