"""Backfill ``reasoning_effort`` on history records from agent session logs.

Each history record is matched to the agent session that wrote it, using the
compact session index built by :mod:`ai_gene_review.history_effort.session_index`
from Codex rollouts and Claude Code transcripts. The effort is read from the
log at the moment the session touched the record. Nothing is guessed: a record
without a single, consistent match from the same agent tool gets ``unknown``.

Match methods, strongest first:

``created``
    A session of the record's agent tool wrote the record file (the
    ``new_history.py`` banner, an ``apply_patch`` ``Add File`` hunk, or a
    Write tool call names its path).
``active_mention``
    No session shows the write, but a session of the same tool was running
    at the record's timestamp and names the record's path within
    ``MENTION_WINDOW`` after it (bulk scripts that write records without
    printing a creation banner are usually followed by ``git status`` or a
    validation run that lists them).

When candidate sessions disagree on the effort, or the record names a model
the log contradicts, the record gets ``unknown`` and the reason is reported.

With ``correct_models``, a ``created`` match whose single host and single
model differ from the record's ``model`` also corrects that field to the
log's model (records already given an effort are re-examined for this, and
their effort is never changed). An ``active_mention`` match never rewrites a
model: there, a differing model is evidence that the session is a reader,
not the writer.
"""

from __future__ import annotations

import copy
import json
import re
from collections import Counter, defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path

import yaml

UNKNOWN = "unknown"
# HistoryReasoningEffortEnum in src/ai_gene_review/schema/history.yaml
# (pinned by tests/test_history_effort.py).
EFFORT_LEVELS = ("none", "minimal", "low", "medium", "high", "xhigh", "max", "ultra", UNKNOWN)
MENTION_WINDOW = timedelta(hours=2)
MENTION_SLACK = timedelta(minutes=2)


def tool_family(*values: str | None) -> str | None:
    """Map an actor's ``agent_tool``/``name``/``model`` to a log family.

    The first value that names a known tool wins, so ``agent_tool`` should be
    passed first.

    >>> tool_family("codex", "claude-code", None)
    'codex'
    >>> tool_family(None, "Claude (AI-assisted)", None)
    'claude-code'
    >>> tool_family(None, "annotation-reviewer", "claude-opus-4-8")
    'claude-code'
    >>> tool_family("antigravity", "antigravity", "gemini-4-carbon") is None
    True
    """
    for value in values:
        token = (value or "").lower()
        if not token:
            continue
        if "codex" in token or token.startswith("gpt"):
            return "codex"
        if "claude" in token:
            return "claude-code"
        if any(t in token for t in ("antigravity", "agy", "gemini")):
            return None
    return None


def normalize_model(model: str | None) -> str | None:
    """Normalize a model id for comparison (case, ``[1m]`` context suffix).

    >>> normalize_model("claude-opus-5[1m]")
    'claude-opus-5'
    >>> normalize_model("GPT-6")
    'gpt-6'
    """
    if not model:
        return None
    return re.sub(r"\[[^\]]*\]$", "", model.strip().lower())


def strip_release_date(model: str | None) -> str | None:
    """Drop a trailing ``-YYYYMMDD`` release date from a model id.

    >>> strip_release_date("claude-haiku-4-5-20251001")
    'claude-haiku-4-5'
    """
    return re.sub(r"-\d{8}$", "", model) if model else model


def models_compatible(record_model: str | None, log_model: str | None) -> bool:
    """A record's model agrees with the log unless both are set and differ.

    >>> models_compatible(None, "gpt-6")
    True
    >>> models_compatible("claude-opus-5[1m]", "claude-opus-5")
    True
    >>> models_compatible("claude-opus-5", "claude-opus-5-5")
    False

    A named variant of the same model (``gpt-6`` run as ``gpt-6-astra``) is
    compatible; a different version number is not.

    >>> models_compatible("gpt-6", "gpt-6-astra")
    True
    >>> models_compatible("gpt-5", "gpt-rosalind-5.5")
    False
    >>> models_compatible("claude-haiku-4-5", "claude-haiku-4-5-20251001")
    True
    """
    a, b = normalize_model(record_model), normalize_model(log_model)
    if a is None or b is None or a == b:
        return True
    short, long = sorted((a, b), key=len)
    suffix = long[len(short) :]
    return long.startswith(short) and bool(re.fullmatch(r"-(?:[a-z]+|\d{8})", suffix))


@dataclass(frozen=True)
class Ref:
    """One session's reference to a history record path."""

    session: str
    tool: str
    host: str
    kind: str  # "create" or "mention"
    ts: str | None
    model: str | None
    effort: str | None
    start: str | None
    end: str | None


@dataclass
class Match:
    """Outcome for one history record."""

    path: str
    effort: str
    method: str
    sessions: list[str] = field(default_factory=list)
    note: str = ""
    family: str | None = None
    hosts: list[str] = field(default_factory=list)
    record_model: str | None = None
    log_models: list[str] = field(default_factory=list)
    corrected_model: str | None = None

    @property
    def log_source(self) -> str:
        """Where the matched log was found: ``<family>/<host>[+host]`` or ``/unmatched``.

        >>> Match("p", "xhigh", "created", family="codex", hosts=["rosalind"]).log_source
        'codex/rosalind'
        >>> Match("p", "unknown", "no_log", family="codex").log_source
        'codex/unmatched'
        """
        return f"{self.family or 'other'}/{'+'.join(self.hosts) or 'unmatched'}"

    @property
    def model_disagrees(self) -> bool:
        """The record names a model and a matched log ran a different one.

        Stricter than :func:`models_compatible`: a named variant counts.

        >>> Match("p", "xhigh", "created", record_model="gpt-6", log_models=["gpt-6-astra"]).model_disagrees
        True
        >>> Match("p", "xhigh", "created", record_model="GPT-6", log_models=["gpt-6"]).model_disagrees
        False

        A release-date suffix is the same model, not a disagreement.

        >>> Match("p", "low", "created", record_model="claude-haiku-4-5",
        ...       log_models=["claude-haiku-4-5-20251001"]).model_disagrees
        False
        """
        rm = strip_release_date(normalize_model(self.record_model))
        return rm is not None and any(
            strip_release_date(normalize_model(m)) != rm for m in self.log_models
        )


def load_refs(index_files: Iterable[Path]) -> dict[str, list[Ref]]:
    """Read session index JSONL files into ``record path -> [Ref]``."""
    refs: dict[str, list[Ref]] = defaultdict(list)
    for index_file in index_files:
        with index_file.open(encoding="utf-8") as fh:
            for line in fh:
                s = json.loads(line)
                session = f"{s.get('host')}:{s.get('session_id') or s['file']}"
                for path, (kind, ts, model, effort) in s["refs"].items():
                    refs[path].append(
                        Ref(
                            session=session,
                            tool=s["tool"],
                            host=s.get("host") or "",
                            kind=kind,
                            ts=ts,
                            model=model,
                            effort=effort,
                            start=s.get("start"),
                            end=s.get("end"),
                        )
                    )
    return refs


def parse_ts(ts: str) -> datetime:
    """Parse an ISO UTC timestamp to a naive UTC datetime (seconds precision).

    >>> parse_ts("2026-10-04T06:37:32.517Z")
    datetime.datetime(2026, 10, 4, 6, 37, 32)
    """
    return datetime.fromisoformat(ts[:19])


def mentioned_near(ref: Ref, record_time: datetime) -> bool:
    """True when a session mentions the record shortly after its timestamp.

    >>> r = Ref("h:s", "codex", "h", "mention", "2026-10-26T18:53:17Z", None, "high", None, None)
    >>> mentioned_near(r, parse_ts("2026-10-26T18:51:56Z"))
    True
    >>> mentioned_near(r, parse_ts("2026-10-20T18:51:56Z"))
    False
    """
    if not ref.ts:
        return False
    delta = parse_ts(ref.ts) - record_time
    return -MENTION_SLACK <= delta <= MENTION_WINDOW


def decide(
    path: str,
    family: str | None,
    record_model: str | None,
    record_ts: str,
    refs: list[Ref],
    correct_models: bool = False,
) -> Match:
    """Like :func:`_decide`, also recording where the log was found and its models.

    With ``correct_models``, a record whose model differs from its matched
    log is corrected to the log's model and takes the log's effort, but only
    when every matched session is on one host and ran one model. Records whose
    matched logs span hosts or models keep their model and stay ``unknown``.

    >>> r = Ref("h:s", "codex", "h", "create", "2026-10-04T06:38:00Z", "gpt-rosalind-5.5", "xhigh", None, None)
    >>> m = decide("p", "codex", "GPT-5", "2026-10-04T06:37:32Z", [r])
    >>> m.effort, m.corrected_model
    ('unknown', None)
    >>> m = decide("p", "codex", "GPT-5", "2026-10-04T06:37:32Z", [r], correct_models=True)
    >>> m.effort, m.method, m.corrected_model
    ('xhigh', 'created', 'gpt-rosalind-5.5')
    """
    match, chosen = _decide(path, family, None if correct_models else record_model, record_ts, refs)
    if correct_models and match.method != "created":
        # Only a demonstrated write can overrule the record's model.
        match, chosen = _decide(path, family, record_model, record_ts, refs)
    match.family = family
    match.record_model = record_model
    match.hosts = sorted({r.host for r in chosen})
    match.log_models = sorted({r.model for r in chosen if r.model})
    if correct_models and match.method == "created" and match.model_disagrees:
        single = len(match.hosts) == 1 and len(match.log_models) == 1
        if single and match.effort != UNKNOWN:
            match.corrected_model = match.log_models[0]
        elif match.effort != UNKNOWN:
            # Matched logs span hosts or models: keep the model, stay unknown.
            match.effort, match.method = UNKNOWN, "model_mismatch"
            match.note = f"record model {record_model} vs logs {match.log_models} on {match.hosts}"
    return match


def _decide(
    path: str, family: str | None, record_model: str | None, record_ts: str, refs: list[Ref]
) -> tuple[Match, list[Ref]]:
    """Choose the effort for one record from the sessions that reference it.

    >>> r = Ref("h:s1", "codex", "h", "create", "2026-10-04T06:38:00Z", "gpt-6", "xhigh", None, None)
    >>> decide("p", "codex", "gpt-6", "2026-10-04T06:37:32Z", [r]).effort
    'xhigh'
    >>> decide("p", "claude-code", None, "2026-10-04T06:37:32Z", [r]).method
    'no_log'
    >>> r2 = Ref("h:s2", "codex", "h", "create", "2026-10-04T06:39:00Z", "gpt-6", "high", None, None)
    >>> decide("p", "codex", None, "2026-10-04T06:37:32Z", [r, r2]).method
    'conflict'
    """
    if family is None:
        return Match(path, UNKNOWN, "no_log", note="agent tool has no session logs"), []
    same_tool = [r for r in refs if r.tool == family]
    created = [r for r in same_tool if r.kind == "create"]
    if created:
        method, chosen = "created", created
    else:
        t = parse_ts(record_ts)
        method = "active_mention"
        chosen = [r for r in same_tool if mentioned_near(r, t)]
    if not chosen:
        return Match(path, UNKNOWN, "no_log", note="no session of this tool wrote it or named it near its time"), chosen
    sessions = sorted({r.session for r in chosen})
    logged = {r.effort for r in chosen}
    if None in logged:
        return Match(path, UNKNOWN, "no_effort_in_log", sessions, "log predates effort field"), chosen
    efforts = {e for e in logged if e is not None}
    if len(efforts) > 1:
        return Match(path, UNKNOWN, "conflict", sessions, f"efforts {sorted(efforts)}"), chosen
    effort = efforts.pop()
    if effort not in EFFORT_LEVELS:
        return Match(path, UNKNOWN, "unrecognized_effort", sessions, f"log effort {effort!r}"), chosen
    bad_models = {r.model for r in chosen if not models_compatible(record_model, r.model)}
    if bad_models:
        return Match(
            path,
            UNKNOWN,
            "model_mismatch",
            sessions,
            f"record model {record_model} vs log {sorted(m or '' for m in bad_models)}",
        ), chosen
    return Match(path, effort, method, sessions), chosen


def record_family(record: dict) -> str | None:
    """Log family of a record's single ai_agent actor (see :func:`tool_family`)."""
    agents = [a for a in record["session"]["actors"] if a.get("type") == "ai_agent"]
    if len(agents) != 1:
        return None
    a = agents[0]
    return tool_family(a.get("agent_tool"), a.get("name"), a.get("model"))


def iter_records(history_dir: Path) -> Iterator[Path]:
    yield from sorted(history_dir.rglob("*.yaml"))


def agent_index(record: dict, where: str = "record") -> int:
    """Index of the record's single ``ai_agent`` actor.

    >>> agent_index({"session": {"actors": [{"type": "human"}, {"type": "ai_agent"}]}})
    1
    """
    idx = [i for i, a in enumerate(record["session"]["actors"]) if a.get("type") == "ai_agent"]
    if len(idx) != 1:
        raise ValueError(f"{where}: backfill expects one ai_agent actor, found {len(idx)}")
    return idx[0]


def match_records(
    history_dir: Path,
    refs: dict[str, list[Ref]],
    root: Path,
    revisit_unknown: bool = False,
    correct_models: bool = False,
) -> Iterator[tuple[Path, dict, Match | None]]:
    """Yield ``(file, record, match)``; ``match`` is None when nothing to do.

    A record whose agent already has ``reasoning_effort`` is skipped, except
    that ``revisit_unknown`` re-matches ``unknown`` ones (for example after
    indexing another host's logs) and ``correct_models`` re-examines set ones
    for a model correction (the caller keeps their effort).
    """
    for f in iter_records(history_dir):
        record = yaml.safe_load(f.read_text(encoding="utf-8"))
        actors = record["session"]["actors"]
        if not any(a.get("type") == "ai_agent" for a in actors):
            yield f, record, None
            continue
        a = actors[agent_index(record, str(f))]
        current = a.get("reasoning_effort")
        reopen = (revisit_unknown and current == UNKNOWN) or (
            correct_models and current not in (None, UNKNOWN)
        )
        if current is not None and not reopen:
            yield f, record, None
            continue
        rel = f.relative_to(root).as_posix()
        yield f, record, decide(
            rel,
            record_family(record),
            a.get("model"),
            record["session"]["timestamp"],
            refs.get(rel, []),
            correct_models,
        )


def set_effort_text(
    text: str, actor: int, value: str, key: str = "reasoning_effort", replace_only: bool = False
) -> str:
    """Set ``key`` (default ``reasoning_effort``) on the ``actor``-th entry of ``session.actors``.

    Replaces an existing ``key`` line in that entry, or appends one as its
    last key; with ``replace_only`` a missing key is an error rather than an
    append. Only that line changes; the rest is byte-identical.

    >>> rec = '''session:
    ...   id: x
    ...   actors:
    ...   - type: human
    ...     name: cjm
    ...   - type: ai_agent
    ...     name: codex
    ...     agent_tool: codex
    ... links:
    ...   issues: []
    ... '''
    >>> out = set_effort_text(rec, 1, "xhigh")
    >>> print(out, end="")
    session:
      id: x
      actors:
      - type: human
        name: cjm
      - type: ai_agent
        name: codex
        agent_tool: codex
        reasoning_effort: xhigh
    links:
      issues: []
    >>> print(set_effort_text(out, 1, "high").splitlines()[8])
        reasoning_effort: high
    """
    lines = text.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.strip() == "actors:")
    first = lines[start + 1]
    item_indent = len(first) - len(first.lstrip())
    if not first.lstrip().startswith("- "):
        raise ValueError("actors list not in block style")
    # Locate the item boundaries: lines starting "- " at item_indent.
    items: list[int] = []
    end = start + 1
    while end < len(lines):
        line = lines[end]
        stripped = line.lstrip()
        indent = len(line) - len(stripped)
        if stripped and indent < item_indent:
            break
        if stripped and indent == item_indent:
            if not stripped.startswith("- "):
                break
            items.append(end)
        end += 1
    items.append(end)
    lo, hi = items[actor], items[actor + 1]
    while hi > lo + 1 and not lines[hi - 1].strip():
        hi -= 1
    key_indent = " " * (item_indent + 2)
    new_line = f"{key_indent}{key}: {value}\n"
    for i in range(lo, hi):
        if lines[i].startswith(f"{key_indent}{key}:"):
            lines[i] = new_line
            return "".join(lines)
    if replace_only:
        raise ValueError(f"actor {actor} has no {key} line to replace")
    if not lines[hi - 1].endswith("\n"):
        lines[hi - 1] += "\n"
    lines.insert(hi, new_line)
    return "".join(lines)


def apply_match(f: Path, record: dict, match: Match) -> None:
    """Write the effort into ``f``; fail unless exactly that key changed."""
    idx = agent_index(record)
    new_text = set_effort_text(f.read_text(encoding="utf-8"), idx, match.effort)
    expected = copy.deepcopy(record)
    expected["session"]["actors"][idx]["reasoning_effort"] = match.effort
    if match.corrected_model:
        new_text = set_effort_text(new_text, idx, match.corrected_model, key="model", replace_only=True)
        expected["session"]["actors"][idx]["model"] = match.corrected_model
    if yaml.safe_load(new_text) != expected:
        raise ValueError(f"{f}: the edit changed content other than reasoning_effort/model")
    f.write_text(new_text, encoding="utf-8")


def summarize(matches: list[Match]) -> dict:
    """Coverage counts by method and by effort."""
    return {
        "records": len(matches),
        "set_from_logs": sum(1 for m in matches if m.effort != UNKNOWN),
        "unknown": sum(1 for m in matches if m.effort == UNKNOWN),
        "by_method": dict(Counter(m.method for m in matches).most_common()),
        "by_effort": dict(Counter(m.effort for m in matches).most_common()),
        "by_log_source": {
            src: dict(Counter(m.effort for m in matches if m.log_source == src).most_common())
            for src, _ in Counter(m.log_source for m in matches).most_common()
        },
        "model_disagreements": sum(1 for m in matches if m.model_disagrees),
        "models_corrected": sum(1 for m in matches if m.corrected_model),
    }


def model_disagreements(matches: list[Match]) -> list[dict]:
    """Records whose model field differs from the model in their matched log."""
    return [
        {
            "path": m.path,
            "record_model": m.record_model,
            "log_models": m.log_models,
            "log_source": m.log_source,
            "method": m.method,
            "effort": m.effort,
            "corrected_model": m.corrected_model,
        }
        for m in matches
        if m.model_disagrees
    ]
