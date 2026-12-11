"""List, triage and work through ``full_text_request`` items, as far as the caller's access allows.

A ``full_text_request`` on a ``supported_by`` item asks someone with the cited paper's full
text to check a quote (see ``validation.full_text_request``). ``just full-text-requests``
collects every request from the quote-carrying files, joins each with what the publications
cache says about the paper (``supporting_text.reference_availability``), places it in one of
the states shared with dismech and the mechmaker template (:class:`State`: resolved, read,
refetch, needs access, not cached, unobtainable), then works through three tiers and reports
which ones it skipped and why:

1. **Anyone.** List and triage the requests. Re-run the public full-text fetch
   (``etl.publication_warm``) for ``refetch`` requests: the paper is open access but no full
   text is cached, and the fetcher may simply have missed it (``--no-fetch`` skips this). The
   sweep reads ``PMID_*.md`` records, so DOI-only ``refetch`` papers are reported, not fetched.
2. **Read access to go-claimstore** (a local clone; ``--claimstore`` or
   ``GO_CLAIMSTORE_DIR``, default ``~/repos/go-claimstore``). Sync the signed excerpts that
   answer requests, and report which requested papers the store holds in full.
3. **Write access to go-claimstore plus a full-text source** (a Zotero library), and only
   with ``--deposit``, since it pushes to the store. Hand the open requests to the store's
   ``ingest-requests`` recipe, which deposits PDFs and converted Markdown and curates
   excerpts for the requested quotes; run the store's validation; commit and push the store;
   then sync the signed excerpts back here. Commit ``signed_excerpts/`` in a PR.

Full texts never enter this repository: only signed excerpts are synced.

``migrate`` converts the retired ``full_text_unavailable`` boolean into requests (see
:func:`migrate_text`).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
from collections import Counter
from dataclasses import asdict, dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

import typer
import yaml

from ai_gene_review.validation.full_text_request import (
    SLOT,
    Grade,
    RequestedQuote,
    cache_holds_full_text,
    grade_result,
    is_requested_literature_quote,
    scan_files,
)
from ai_gene_review.validation.local_source_text import PROJECT_ROOT
from ai_gene_review.validation.supporting_text import (
    FullTextAvailability,
    build_supporting_text_validator,
    clear_publication_caches,
    reference_availability,
)

CONFIG = Path("conf") / "reference_validator_config.yaml"
CLAIMSTORE_REPO = "ai4curation/go-claimstore"
DEFAULT_CLAIMSTORE = Path.home() / "repos" / "go-claimstore"


class State(str, Enum):
    """Where a request stands. Shared with dismech and the mechmaker template."""

    #: Matches a signed excerpt, or (VERIFY_SNIPPET_IN_CONTEXT only) validates against
    #: cached full text: remove the request.
    RESOLVED = "resolved"
    #: Full text is cached, and the request still needs someone to read it.
    READ = "read"
    #: Open access, but no full text cached: the public fetch may have missed it.
    REFETCH = "refetch"
    #: Closed or unknown: needs someone with access to the full text.
    NEEDS_ACCESS = "needs access"
    #: The reference is not in the publications cache.
    NOT_CACHED = "not cached"
    #: Marked UNOBTAINABLE: not retried.
    UNOBTAINABLE = "unobtainable"


#: States whose full text someone outside the public cache must supply (tiers 2 and 3).
NEEDS_FULL_TEXT = (State.REFETCH, State.NEEDS_ACCESS)


def state(grade: Optional[Grade], status: str, availability: FullTextAvailability) -> State:
    """Where one request stands; the same rule as dismech's ``state()``.

    >>> closed = FullTextAvailability(cached=True, full_text=False)
    >>> full = FullTextAvailability(cached=True, full_text=True)
    >>> green = FullTextAvailability(cached=True, full_text=False, oa_status="green")
    >>> state(Grade.RESOLVED, "OPEN", full).value, state(Grade.READ, "OPEN", full).value
    ('resolved', 'read')
    >>> state(Grade.WRONG_QUOTE, "OPEN", full).value
    'read'
    >>> state(Grade.UNVERIFIABLE, "OPEN", green).value, state(Grade.IN_ABSTRACT, "OPEN", closed).value
    ('refetch', 'needs access')
    >>> declined = FullTextAvailability(cached=True, full_text=False, oa_status="bronze",
    ...                                 full_text_declined="landing_page_only")
    >>> state(Grade.UNVERIFIABLE, "OPEN", declined).value
    'needs access'
    >>> state(Grade.UNVERIFIABLE, "OPEN", FullTextAvailability(cached=True, full_text=False, pmcid="PMC1")).value
    'refetch'
    >>> state(None, "OPEN", FullTextAvailability(cached=False)).value
    'not cached'
    >>> state(Grade.RESOLVED, "UNOBTAINABLE", full).value
    'unobtainable'
    """
    if status == "UNOBTAINABLE":
        return State.UNOBTAINABLE
    if not availability.cached:
        return State.NOT_CACHED
    if grade == Grade.RESOLVED:
        return State.RESOLVED
    if availability.full_text:
        return State.READ
    # dismech's rule (an open oa_status, nothing declined); a PMC copy counts as open
    # access too, since this repository's older cache records carry a pmcid but no oa_status.
    if availability.open_access and not availability.full_text_declined:
        return State.REFETCH
    return State.NEEDS_ACCESS


@dataclass(frozen=True)
class RequestRow:
    """A request joined with its cache entry and state."""

    file: str
    path: str
    reference_id: str
    reason: str
    status: str
    note: Optional[str]
    claims_to_check: List[str]
    quote: Optional[str]
    grade: Optional[str]
    state: State
    availability: str
    oa_status: Optional[str]
    license: Optional[str]
    doi: Optional[str]
    year: Optional[str]
    journal: Optional[str]


def request_globs(root: Path = PROJECT_ROOT) -> List[str]:
    """The quote-carrying file globs, shared with ``just sync-signed-excerpts``."""
    config = yaml.safe_load((root / CONFIG).read_text())
    return list(config["signed_excerpts_sync"]["referenced_in"])


def request_files(root: Path = PROJECT_ROOT) -> List[Path]:
    """Every quote-carrying file that mentions ``full_text_request``."""
    files = {f for pattern in request_globs(root) for f in root.glob(pattern)}
    return sorted(f for f in files if SLOT in f.read_text())


def build_rows(quotes: List[RequestedQuote], publications_dir: Path) -> List[RequestRow]:
    """Join graded requests with their cache entries."""
    rows = []
    for q in quotes:
        availability = reference_availability(q.reference_id, publications_dir)
        status = str(q.request.get("status") or "OPEN")
        rows.append(RequestRow(
            file=q.file, path=q.path, reference_id=q.reference_id,
            reason=str(q.request.get("reason")), status=status, note=q.request.get("note"),
            claims_to_check=list(q.request.get("claims_to_check") or []),
            quote=q.quote, grade=q.grade.value if q.grade else None,
            state=state(q.grade, status, availability), availability=availability.badge,
            oa_status=availability.oa_status, license=availability.license,
            doi=availability.doi, year=availability.year, journal=availability.journal,
        ))
    return rows


def collect(root: Path = PROJECT_ROOT) -> List[RequestRow]:
    """Collect, grade and place every request under *root*."""
    publications_dir = root / "publications"
    quotes = scan_files(request_files(root), publications_dir, root / "signed_excerpts")
    return build_rows(quotes, publications_dir)


def summarize(rows: List[RequestRow]) -> str:
    """One line of counts by state.

    >>> summarize([])
    'full_text_request items: 0'
    """
    counts = Counter(r.state.value for r in rows)
    detail = ", ".join(f"{k}={v}" for k, v in sorted(counts.items()))
    return f"full_text_request items: {len(rows)}" + (f" ({detail})" if detail else "")


def _paper_ids(rows: List[RequestRow], wanted: State) -> List[str]:
    return sorted({r.reference_id for r in rows if r.state == wanted})


# --- Tier 1: retry the public fetch ---


def retry_open_access(rows: List[RequestRow], publications_dir: Path, limit: Optional[int]) -> Dict[str, int]:
    """Re-run the public full-text fetch for open-access requested papers without full text."""
    from ai_gene_review.etl.publication_warm import warm_publications

    only = {publications_dir / f"PMID_{rid.partition(':')[2]}.md"
            for rid in _paper_ids(rows, State.REFETCH) if rid.upper().startswith("PMID:")}
    stats = warm_publications(publications_dir=publications_dir, limit=limit,
                              retry_attempted=True, only=only)
    clear_publication_caches()
    build_supporting_text_validator.cache_clear()
    return stats


# --- Tiers 2 and 3: go-claimstore ---


@dataclass(frozen=True)
class ClaimstoreAccess:
    """What the caller can do with go-claimstore."""

    clone: Optional[Path]
    #: None when ``gh`` is not installed or cannot see the repository.
    can_push: Optional[bool]
    full_text_source: Optional[Path]

    def read_skip_reason(self) -> Optional[str]:
        """Why tier 2 cannot run, or None."""
        if self.clone is not None:
            return None
        if self.can_push is not None:
            return f"no local clone; run: gh repo clone {CLAIMSTORE_REPO} {DEFAULT_CLAIMSTORE}"
        return f"no local clone of {CLAIMSTORE_REPO}, and gh cannot see it"

    def write_skip_reason(self, deposit: bool) -> Optional[str]:
        """Why tier 3 cannot run, or None."""
        if self.read_skip_reason():
            return "needs the tier 2 clone"
        if self.can_push is None:
            return f"cannot check push access to {CLAIMSTORE_REPO} (gh missing or cannot see it)"
        if not self.can_push:
            return f"no push access to {CLAIMSTORE_REPO}"
        if self.full_text_source is None:
            return "no full-text source (set ZOTERO_DIR to a Zotero data directory)"
        if not deposit:
            return "pass --deposit to deposit, push to go-claimstore and sync back"
        return None


def detect_access(claimstore: Path) -> ClaimstoreAccess:
    """Detect the local clone, push access (via ``gh``) and a Zotero library."""
    clone = claimstore if (claimstore / "signed_excerpts").is_dir() else None
    can_push = None
    if shutil.which("gh"):
        result = subprocess.run(
            ["gh", "api", f"repos/{CLAIMSTORE_REPO}", "--jq", ".permissions.push"],
            capture_output=True, text=True, timeout=60,
        )
        if result.returncode == 0:
            can_push = result.stdout.strip() == "true"
    zotero = Path(os.environ.get("ZOTERO_DIR", Path.home() / "Zotero")).expanduser()
    source = zotero if (zotero / "zotero.sqlite").is_file() else None
    return ClaimstoreAccess(clone, can_push, source)


def held_full_texts(rows: List[RequestRow], clone: Path) -> List[str]:
    """Requested papers (still needing full text) that go-claimstore holds in full."""
    from linkml_reference_validator.cache import cache_filename

    wanted = {r.reference_id for r in rows if r.state in NEEDS_FULL_TEXT}
    return sorted(rid for rid in wanted if (clone / "references_cache" / cache_filename(rid)).is_file())


def sync_signed_excerpts_from(clone: Path, root: Path = PROJECT_ROOT) -> Any:
    """Copy the store's signed excerpts for every cited reference into ``signed_excerpts/``."""
    from linkml_reference_validator.signed_excerpts import sync_signed_excerpts

    report = sync_signed_excerpts(clone / "signed_excerpts", root / "signed_excerpts",
                                  referenced_in=request_globs(root), base_dir=root)
    build_supporting_text_validator.cache_clear()
    return report


def requests_for_store(rows: List[RequestRow]) -> List[Dict[str, Any]]:
    """The input of go-claimstore's ``ingest-requests`` recipe: one entry per open request.

    Each of ``claims_to_check`` is a target for an excerpt; ``note`` and ``claims_to_check``
    are left out when the request has none.

    >>> row = RequestRow("genes/human/X/X-ai-review.yaml", "p", "PMID:1", "FIND_SUPPORT", "OPEN",
    ...     "Fig. 3", ["c"], "q", "unverifiable", State.NEEDS_ACCESS, "abstract only", None, None,
    ...     None, None, None)
    >>> requests_for_store([row])[0]["claims_to_check"], requests_for_store([row])[0]["note"]
    (['c'], 'Fig. 3')
    """
    entries = []
    for r in rows:
        if r.state not in NEEDS_FULL_TEXT:
            continue
        entry: Dict[str, Any] = {"reference_id": r.reference_id, "reason": r.reason,
                                 "supporting_text": r.quote or "", "target": f"ai-gene-review:{r.file}"}
        if r.note:
            entry["note"] = r.note
        if r.claims_to_check:
            entry["claims_to_check"] = r.claims_to_check
        entries.append(entry)
    return entries


def _run(cmd: List[str], cwd: Path) -> None:
    typer.echo(f"$ {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def deposit(rows: List[RequestRow], clone: Path) -> None:
    """Tier 3: curate excerpts for the open requests in go-claimstore, validate, commit and push."""
    entries = requests_for_store(rows)
    just = ["just", "--justfile", str(clone / "justfile"), "--working-directory", str(clone)]
    with tempfile.TemporaryDirectory() as tmp:
        requests_file = Path(tmp) / "requests.yaml"
        requests_file.write_text(yaml.safe_dump({"requests": entries}, sort_keys=False, allow_unicode=True))
        _run([*just, "ingest-requests", str(requests_file)], clone)
    _run([*just, "validate"], clone)
    _run(["git", "add", "references_cache", "excerpts", "signed_excerpts", "cache"], clone)
    staged = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=clone)
    if staged.returncode == 0:
        typer.echo("go-claimstore: nothing new to commit")
        return
    _run(["git", "commit", "-m", f"Curate excerpts for {len(entries)} ai-gene-review full-text requests"], clone)
    _run(["git", "push"], clone)


# --- Migration of the retired full_text_unavailable boolean ---

OLD_FLAG = "full_text_unavailable"
_FLAG_LINE = re.compile(
    rf"^(?P<indent> *)(?P<dash>- )?{OLD_FLAG}:[ \t]*(?:true|false|null|~)?[ \t]*$", re.MULTILINE
)

#: Requests written for flagged quotes, by grade. Every other flag is dropped: availability
#: is worked out from the cache, a quote found in the cache needs no request, and a flag on
#: a reference or a finding never carried one.
MIGRATED_REQUESTS = {
    Grade.UNVERIFIABLE: {
        "reason": "VERIFY_SNIPPET_IN_CONTEXT",
        "note": "Migrated from the full_text_unavailable flag; the quote is not in the "
                "cached record, which holds no full text.",
    },
    Grade.WRONG_QUOTE: {
        "reason": "FIND_SUPPORT",
        "note": "Migrated from the full_text_unavailable flag; the cached full text does "
                "not contain this quote.",
    },
}


def _iter_flag_keys(node: yaml.Node, path: str = "") -> Iterator[Tuple[str, yaml.Node]]:
    """Yield ``(path of the mapping, key node)`` for every ``full_text_unavailable`` key."""
    if isinstance(node, yaml.MappingNode):
        for key, value in node.value:
            if key.value == OLD_FLAG:
                yield path, key
            yield from _iter_flag_keys(value, f"{path}.{key.value}" if path else str(key.value))
    elif isinstance(node, yaml.SequenceNode):
        for i, value in enumerate(node.value):
            yield from _iter_flag_keys(value, f"{path}[{i}]")


def _item_at(data: Any, path: str) -> dict:
    """The mapping at a ``a.b[0].c`` path (the empty path is the document).

    >>> _item_at({"a": [{"b": {"c": 1}}]}, "a[0].b")
    {'c': 1}
    """
    for name, index in re.findall(r"([^.\[\]]+)|\[(\d+)\]", path):
        data = data[int(index)] if index else data[name]
    return data


def migrate_text(text: str, grade_quote) -> Tuple[str, Counter]:  # type: ignore[no-untyped-def]
    """Replace every ``full_text_unavailable`` key in a YAML document; returns the text and counts.

    A flagged ``supported_by`` quote that *grade_quote(reference_id, quote)* grades
    ``unverifiable`` or ``wrong_quote`` gets a ``full_text_request``; every other flag is
    removed. Edits are line-level, so the rest of the file is byte-identical, and the result
    is checked to load to exactly the intended data.

    >>> doc = '''supported_by:
    ... - reference_id: PMID:1
    ...   supporting_text: a quote
    ...   full_text_unavailable: true
    ... - full_text_unavailable: false
    ...   reference_id: PMID:2
    ... '''
    >>> new, counts = migrate_text(doc, lambda rid, q: Grade.UNVERIFIABLE)
    >>> print(new)
    supported_by:
    - reference_id: PMID:1
      supporting_text: a quote
      full_text_request:
        reason: VERIFY_SNIPPET_IN_CONTEXT
        note: "Migrated from the full_text_unavailable flag; the quote is not in the cached record, which holds no full text."
    - reference_id: PMID:2
    <BLANKLINE>
    >>> sorted(counts.items())
    [('removed', 1), ('request:unverifiable', 1)]
    """
    lines = text.splitlines(keepends=True)
    data = yaml.safe_load(text)
    edits = {}
    for item_path, key in _iter_flag_keys(yaml.compose(text)):
        if key.start_mark.line in edits:
            continue  # the same node reached again through a YAML alias
        item = _item_at(data, item_path)
        request = None
        if item[OLD_FLAG] is True and is_requested_literature_quote({**item, SLOT: {}}, item_path):
            verdict = grade_quote(item["reference_id"].strip(), item["supporting_text"])
            request = (verdict, MIGRATED_REQUESTS[verdict]) if verdict in MIGRATED_REQUESTS else None
        edits[key.start_mark.line] = (item_path, request)
    counts: Counter = Counter()
    for line_no, (item_path, request) in sorted(edits.items(), reverse=True):
        match = _FLAG_LINE.match(lines[line_no].rstrip("\n"))
        if match is None:
            raise ValueError(f"line {line_no + 1}: not a one-line {OLD_FLAG} key: {lines[line_no]!r}")
        indent, dash = match["indent"], match["dash"] or ""
        item = _item_at(data, item_path)
        del item[OLD_FLAG]
        if request is None:
            counts["removed"] += 1
            if dash:
                following = lines[line_no + 1]
                child = indent + "  "
                if not following.startswith(child) or following[len(child)] == " ":
                    raise ValueError(f"line {line_no + 1}: cannot fold the list item's next key")
                lines[line_no + 1] = indent + dash + following[len(child):]
            del lines[line_no]
            continue
        verdict, fields = request
        counts[f"request:{verdict.value}"] += 1
        item[SLOT] = dict(fields)
        inner = indent + (" " * len(dash)) + "  "
        lines[line_no:line_no + 1] = [
            f"{indent}{dash}{SLOT}:\n",
            f"{inner}reason: {fields['reason']}\n",
            f"{inner}note: {json.dumps(fields['note'])}\n",
        ]
    new_text = "".join(lines)
    if yaml.safe_load(new_text) != data:
        raise ValueError("migrated YAML does not load to the intended data")
    return new_text, counts


def migration_files(root: Path = PROJECT_ROOT) -> List[Path]:
    """Curated files validated against the gene review schema that still use the old flag.

    ``*-source-evidence.yaml`` sidecars are not validated against this schema (their
    reference entries are frozen copies, kept as recorded), and ``history/``, ``analysis/``
    and ``projects/`` hold records and snapshots that are not rewritten.
    """
    candidates = [f for d in ("genes", "modules", "interpro", "gocams", "rules")
                  for f in (root / d).glob("**/*.yaml")]
    return sorted(
        f for f in candidates
        if not f.name.endswith("-source-evidence.yaml") and _FLAG_LINE.search(f.read_text())
    )


def migrate_files(files: List[Path], publications_dir: Path) -> Counter:
    """Migrate *files* in place; returns the counts over all of them."""
    validator, publications_dir = build_supporting_text_validator(publications_dir)

    def grade_quote(reference_id: str, quote: str) -> Optional[Grade]:
        return grade_result(validator.validate(quote, reference_id),
                            cache_holds_full_text(reference_id, publications_dir))

    total: Counter = Counter()
    for file in files:
        text = file.read_text()
        new_text, counts = migrate_text(text, grade_quote)
        if new_text != text:
            file.write_text(new_text)
        total.update(counts)
    return total


# --- CLI ---

app = typer.Typer(help=__doc__.splitlines()[0], no_args_is_help=True)


@app.command()
def run(
    fetch: bool = typer.Option(True, "--fetch/--no-fetch", help="Tier 1: retry the public fetch for OA papers."),
    limit: Optional[int] = typer.Option(None, help="At most this many papers to re-fetch."),
    claimstore: Path = typer.Option(
        Path(os.environ.get("GO_CLAIMSTORE_DIR", DEFAULT_CLAIMSTORE)), help="Local go-claimstore clone."
    ),
    do_deposit: bool = typer.Option(False, "--deposit", help="Tier 3: deposit, push to go-claimstore, sync back."),
    report: Optional[Path] = typer.Option(None, help="Write every request, with its state, as YAML here."),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="List every request, not only counts."),
    root: Path = typer.Option(PROJECT_ROOT, help="Repository root."),
) -> None:
    """Collect and triage requests, then do as much as your access allows."""
    publications_dir = root / "publications"
    rows = collect(root)
    typer.echo(summarize(rows))

    typer.echo("Tier 1 (anyone): list and triage: done")
    if not fetch:
        typer.echo("Tier 1 (anyone): OA re-fetch skipped: --no-fetch")
    elif not _paper_ids(rows, State.REFETCH):
        typer.echo("Tier 1 (anyone): OA re-fetch skipped: no request is in the refetch state")
    else:
        doi_only = [rid for rid in _paper_ids(rows, State.REFETCH) if not rid.upper().startswith("PMID:")]
        if doi_only:
            typer.echo(f"Tier 1 (anyone): OA re-fetch skips {len(doi_only)} DOI-only paper(s), "
                       f"which the PMID warm sweep cannot fetch: {', '.join(doi_only)}")
        stats = retry_open_access(rows, publications_dir, limit)
        typer.echo(f"Tier 1 (anyone): OA re-fetch: {stats}")
        rows = collect(root)

    access = detect_access(claimstore)
    reason = access.read_skip_reason()
    if reason:
        typer.echo(f"Tier 2 (go-claimstore read): skipped: {reason}")
    else:
        assert access.clone is not None
        synced = sync_signed_excerpts_from(access.clone, root)
        typer.echo(f"Tier 2 (go-claimstore read): signed excerpts added {len(synced.added)}, "
                   f"updated {len(synced.updated)}")
        held = held_full_texts(rows, access.clone)
        typer.echo(f"Tier 2 (go-claimstore read): requested papers held in full text: "
                   f"{len(held)}{(' ' + ', '.join(held)) if held else ''}")
        rows = collect(root)

    reason = access.write_skip_reason(do_deposit)
    if reason:
        typer.echo(f"Tier 3 (go-claimstore write): skipped: {reason}")
    else:
        assert access.clone is not None
        deposit(rows, access.clone)
        synced = sync_signed_excerpts_from(access.clone, root)
        typer.echo(f"Tier 3 (go-claimstore write): synced back {len(synced.added) + len(synced.updated)} "
                   "bundle(s); commit signed_excerpts/ in a PR")
        rows = collect(root)

    typer.echo(summarize(rows))
    if verbose:
        for r in rows:
            typer.echo(f"{r.state.value:16} {r.reference_id:24} {r.reason:26} [{r.availability}] {r.file}: {r.path}")
            for claim in r.claims_to_check:
                typer.echo(f"{'':16} claim to check: {' '.join(claim.split())}")
    if report:
        report.write_text(yaml.safe_dump(
            [{**asdict(r), "state": r.state.value} for r in rows], sort_keys=False, allow_unicode=True,
        ))
        typer.echo(f"Wrote {report}")


@app.command()
def migrate(
    files: List[Path] = typer.Argument(None, help="Files to migrate (default: every curated file using the old flag)"),
) -> None:
    """Replace the retired full_text_unavailable flag with full_text_request where it still applies."""
    targets = files or migration_files()
    counts = migrate_files(targets, PROJECT_ROOT / "publications")
    typer.echo(f"Migrated {len(targets)} file(s): {dict(sorted(counts.items()))}")
