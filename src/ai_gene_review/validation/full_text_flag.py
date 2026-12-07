"""Grade ``supported_by`` quotes flagged ``full_text_unavailable`` instead of skipping them.

``scripts/run_reference_validator.sh`` used to delete ``supporting_text`` from every
``supported_by`` entry flagged ``full_text_unavailable: true`` before the reference
validator ran, so a flagged quote was never checked at any severity, whatever the cache
held (issue #3125). The quote is now always checked, and the flag only selects how a
result is reported:

* Found, cache holds no full text: clean. The flag is accurate.
* Not found, cache is abstract-only, has no body, or is not cached: a **warning**. The
  author declared that the quote may come from text the repository does not hold.
* Found, cache holds full text: a **warning** that the flag is stale and should be
  removed. The quote is verified, so nothing is wrong with the evidence. This is the
  case the weekly cache warmer (``scripts/warm_reference_cache.py``) creates whenever it
  upgrades an abstract to full text, so it must not block unrelated changes.
* Not found, cache holds full text: an **error**. The text the flag said was missing is
  there, and the quote is not in it.

Only ``supported_by`` entries carry this meaning, as before; ``references[].findings``
quotes are graded by ``validator.validate_reference_finding_supporting_text``, which
lets no flag excuse a mismatch. Non-literature references (``file:``, ``Reactome:``)
are skipped by the reference validator and checked by ``local_source_text`` instead.

The reference validator has no per-entry severity, so :func:`install_full_text_flag_grading`
re-grades the results of its LinkML plugin, the way ``title_matching`` extends its
matcher; ``reference_cli`` installs both. Errors that existed when the check was
introduced are listed in ``conf/full_text_flag_allowlist.yaml`` and reported as
warnings. The list only shrinks::

    just full-text-flag-allowlist scan     # counts, and any unlisted error
    just full-text-flag-allowlist prune    # drop fixed entries
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterator, List, Optional, Tuple

import typer
import yaml

from ai_gene_review.validation.local_source_text import PROJECT_ROOT, baseline_key, quote_digest
from ai_gene_review.validation.supporting_text import (
    LITERATURE_PREFIXES,
    build_supporting_text_validator,
    cached_full_text_available,
)

FLAG = "full_text_unavailable"
ALLOWLIST_PATH = PROJECT_ROOT / "conf" / "full_text_flag_allowlist.yaml"

#: The path of a ``supported_by`` list item, as the reference validator writes it.
_SUPPORTED_BY_ITEM = re.compile(r"(?:^|\.)supported_by\[\d+\]$")

_MARKER = "_ai_gene_review_full_text_flag_grading"
_ORIGINAL_ATTR = "_ai_gene_review_original_validate_instance"


class Grade(str, Enum):
    """What a flagged quote's check concluded."""

    #: The quote is in the cached record, and the record holds no full text.
    VERIFIED = "verified"
    #: Not found, but the cache holds no full text: a warning.
    UNVERIFIABLE = "unverifiable"
    #: Found, but the cache holds full text: a warning that the flag is stale.
    STALE_FLAG = "stale_flag"
    #: Not found, and the cache holds full text: an error.
    WRONG_QUOTE = "wrong_quote"


#: Grades that are errors unless allowlisted.
ERROR_GRADES = frozenset({Grade.WRONG_QUOTE})


def is_flagged_literature_quote(instance: Any, path: str) -> bool:
    """True for a ``supported_by`` item flagged ``full_text_unavailable`` that quotes literature.

    >>> item = {"reference_id": "PMID:1", "supporting_text": "x", "full_text_unavailable": True}
    >>> is_flagged_literature_quote(item, "core_functions[0].supported_by[1]")
    True
    >>> is_flagged_literature_quote(item, "references[0].findings[0]")
    False
    >>> is_flagged_literature_quote({**item, "reference_id": "file:x.md"}, "supported_by[0]")
    False
    >>> is_flagged_literature_quote({**item, "full_text_unavailable": False}, "supported_by[0]")
    False
    """
    if not isinstance(instance, dict) or instance.get(FLAG) is not True:
        return False
    reference_id = instance.get("reference_id")
    text = instance.get("supporting_text")
    if not isinstance(reference_id, str) or not isinstance(text, str) or not text.strip():
        return False
    prefix = reference_id.partition(":")[0].strip().upper()
    return prefix in LITERATURE_PREFIXES and bool(_SUPPORTED_BY_ITEM.search(path))


def cache_holds_full_text(reference_id: str, publications_dir: Path) -> bool:
    """True when the cached record for *reference_id* declares full text.

    A record that is abstract-only, records no availability, or is not cached at all
    is not full text: the flag's claim is then not contradicted.
    """
    return cached_full_text_available(reference_id.strip(), Path(publications_dir)) is True


def grade(found: bool, full_text: bool) -> Grade:
    """Grade a flagged quote from whether it matched and whether the cache holds full text.

    >>> grade(True, False), grade(False, False)
    (<Grade.VERIFIED: 'verified'>, <Grade.UNVERIFIABLE: 'unverifiable'>)
    >>> grade(True, True), grade(False, True)
    (<Grade.STALE_FLAG: 'stale_flag'>, <Grade.WRONG_QUOTE: 'wrong_quote'>)
    """
    if full_text:
        return Grade.STALE_FLAG if found else Grade.WRONG_QUOTE
    return Grade.VERIFIED if found else Grade.UNVERIFIABLE


def quote_missing(result: Any) -> bool:
    """True when an upstream ``ValidationResult`` failed only because the text was not there.

    A substring miss, a reference that could not be fetched, or a record with no
    content qualifies; an insubstantial quote (blank, only editorial brackets) or a
    title mismatch does not, since the flag says nothing about those.
    """
    if result.is_valid:
        return False
    if result.unavailable:
        return True
    match = result.match_result
    return match is not None and not match.found


#: An allowlist key: the quote's path in its document, its grade, and
#: ``quote_digest(reference_id, quote)``. The reference validator plugin sees no
#: file name, so the path stands in for it: a listed quote copied to another
#: place is not excused, and neither is a listed quote whose grade changes.
AllowKey = Tuple[str, str, str]


@lru_cache(maxsize=4)
def load_allowlist(path: Path = ALLOWLIST_PATH) -> frozenset[AllowKey]:
    """The ``(path, grade, digest)`` keys of allowlisted flagged quotes.

    >>> load_allowlist(Path("/nonexistent.yaml"))
    frozenset()
    """
    if not path.exists():
        return frozenset()
    loaded = yaml.safe_load(path.read_text()) or {}
    return frozenset(
        (str(e["path"]), str(e["grade"]), str(e["digest"])) for e in loaded.get("entries") or []
    )


def _stale_flag_message(reference_id: str) -> str:
    return (
        f"{FLAG}: true, but the cached record for {reference_id} holds full text and the "
        f"quote is in it; remove the {FLAG} flag"
    )


def install_full_text_flag_grading(allowlist_path: Optional[Path] = None) -> None:
    """Re-grade the reference validator plugin's results for flagged ``supported_by`` quotes.

    *allowlist_path* defaults to ``ALLOWLIST_PATH``. Installing again replaces the
    previous installation, so the latest allowlist always applies.
    """
    from linkml.validator.report import Severity
    from linkml.validator.report import ValidationResult as LinkMLValidationResult
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    from ai_gene_review.validation.signed_excerpts import install_signed_excerpt_matching

    install_signed_excerpt_matching()
    uninstall_full_text_flag_grading()
    original = ReferenceValidationPlugin._validate_instance
    listed_in = ALLOWLIST_PATH if allowlist_path is None else allowlist_path
    allowlist = load_allowlist(listed_in)
    note = f" (known, listed in {baseline_key(listed_in) or listed_in})"

    # The plugin recurses through ``_validate_instance`` with extra positional
    # arguments (inherited references and title, since 0.9); pass them through.
    def _validate_instance(self, instance, class_name, path, *args, **kwargs):  # type: ignore[no-untyped-def]
        if not is_flagged_literature_quote(instance, path):
            yield from original(self, instance, class_name, path, *args, **kwargs)
            return
        results = list(original(self, instance, class_name, path, *args, **kwargs))
        reference_id = instance["reference_id"].strip()
        quote = instance["supporting_text"]
        excerpt_path = f"{path}.supporting_text" if path else "supporting_text"
        full_text = cache_holds_full_text(reference_id, self.cache_dir)
        failed = any(r.instantiates == excerpt_path and r.severity == Severity.ERROR for r in results)
        # Re-check only when a grade depends on it. It runs after the plugin's own
        # check, so the record is already loaded; an unfetchable reference is a
        # warning (unknown_prefix_severity) and is never re-checked here.
        check = (
            self.validator.validate(quote, reference_id, path=excerpt_path)
            if failed or full_text else None
        )
        missing = check is not None and quote_missing(check)
        listed = (path, Grade.WRONG_QUOTE.value, quote_digest(reference_id, quote)) in allowlist
        for result in results:
            if result.instantiates == excerpt_path and result.severity == Severity.ERROR and missing:
                if not full_text:
                    result = result.model_copy(update={
                        "severity": Severity.WARN,
                        "message": f"{result.message} ({FLAG}: the cached record holds no "
                        "full text, so the quote cannot be checked)",
                    })
                elif listed:
                    result = result.model_copy(
                        update={"severity": Severity.WARN, "message": result.message + note}
                    )
            yield result
        if full_text and check is not None and check.is_valid:
            yield LinkMLValidationResult(
                type="reference_validation",
                severity=Severity.WARN,
                message=_stale_flag_message(reference_id),
                instance={"supporting_text": quote, "reference_id": reference_id},
                instantiates=excerpt_path,
                context=[excerpt_path],
                source="ReferenceValidationPlugin",
            )

    setattr(ReferenceValidationPlugin, _ORIGINAL_ATTR, original)
    ReferenceValidationPlugin._validate_instance = _validate_instance  # type: ignore[method-assign]
    setattr(ReferenceValidationPlugin, _MARKER, True)


def uninstall_full_text_flag_grading() -> None:
    """Restore the plugin's own ``_validate_instance``. A no-op when not installed."""
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    if not getattr(ReferenceValidationPlugin, _MARKER, False):
        return
    ReferenceValidationPlugin._validate_instance = getattr(  # type: ignore[method-assign]
        ReferenceValidationPlugin, _ORIGINAL_ATTR
    )
    delattr(ReferenceValidationPlugin, _ORIGINAL_ATTR)
    delattr(ReferenceValidationPlugin, _MARKER)


# --- Corpus scan, for counting and for maintaining the allowlist ---


@dataclass(frozen=True)
class FlaggedQuote:
    """One flagged ``supported_by`` quote and its grade."""

    file: str
    path: str
    reference_id: str
    quote: str
    grade: Grade

    @property
    def key(self) -> AllowKey:
        """The allowlist key."""
        return (self.path, self.grade.value, quote_digest(self.reference_id, self.quote))


def iter_flagged(data: Any, path: str = "") -> Iterator[Tuple[str, dict]]:
    """Yield ``(path, item)`` for every flagged literature ``supported_by`` item in *data*.

    >>> doc = {"core_functions": [{"supported_by": [
    ...     {"reference_id": "PMID:1", "supporting_text": "x", "full_text_unavailable": True},
    ...     {"reference_id": "PMID:2", "supporting_text": "y"}]}]}
    >>> [p for p, _ in iter_flagged(doc)]
    ['core_functions[0].supported_by[0]']
    """
    if isinstance(data, dict):
        if is_flagged_literature_quote(data, path):
            yield path, data
        for key, value in data.items():
            yield from iter_flagged(value, f"{path}.{key}" if path else str(key))
    elif isinstance(data, list):
        for i, value in enumerate(data):
            yield from iter_flagged(value, f"{path}[{i}]")


def scan_files(files: List[Path], publications_dir: Path = PROJECT_ROOT / "publications") -> List[FlaggedQuote]:
    """Grade every flagged ``supported_by`` quote in *files* against the cache.

    A quote that fails for a reason the flag does not cover (blank, editorial-only,
    a title mismatch) is left out: the plugin reports it as an ordinary error.
    """
    validator, publications_dir = build_supporting_text_validator(publications_dir)
    if validator is None:
        raise RuntimeError("linkml_reference_validator is not installed")
    found: List[FlaggedQuote] = []
    for file in files:
        data = yaml.safe_load(file.read_text())
        key = baseline_key(file) or str(file)
        for path, item in iter_flagged(data):
            reference_id = item["reference_id"].strip()
            quote = item["supporting_text"]
            result = validator.validate(quote, reference_id)
            missing = quote_missing(result)
            if not result.is_valid and not missing:
                continue
            found.append(FlaggedQuote(
                key, path, reference_id, quote,
                grade(not missing, cache_holds_full_text(reference_id, publications_dir)),
            ))
    return found


def default_files(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """Gene and family reviews: the documents the reference validator wrapper checks."""
    return sorted(
        [*project_root.glob("genes/*/*/*-ai-review.yaml"), *project_root.glob("interpro/*/*/*-review.yaml")]
    )


ALLOWLIST_HEADER = """\
# supported_by quotes flagged full_text_unavailable whose cached record holds
# full text but does not contain the quote (issue #3125). Generated by
# ai_gene_review.validation.full_text_flag; do not add entries by hand. A listed
# quote (matched on its path, grade and quote digest) is reported as a WARNING;
# any other such quote is an ERROR. Re-quote it verbatim from the full text, or
# move it to supporting_text_fulltext, remove the flag, then shrink this file:
#   just full-text-flag-allowlist prune
# The file name is recorded for readers; matching does not use it.
"""


def write_allowlist(quotes: List[FlaggedQuote], path: Path) -> None:
    """Write the error-graded *quotes* as the allowlist at *path*."""
    entries = [
        {"file": q.file, "path": q.path, "reference_id": q.reference_id, "grade": q.grade.value,
         "digest": q.key[2]}
        for q in sorted(quotes, key=lambda q: (q.file, q.path))
        if q.grade in ERROR_GRADES
    ]
    path.write_text(ALLOWLIST_HEADER + yaml.safe_dump({"entries": entries}, sort_keys=False, width=100))
    load_allowlist.cache_clear()


app = typer.Typer(help=__doc__.splitlines()[0])


@app.command()
def scan(files: List[Path] = typer.Argument(None, help="Files to scan (default: gene and family reviews)")) -> None:
    """Count flagged quotes by grade; list errors not in the allowlist and stale entries."""
    quotes = scan_files(files or default_files())
    allowlist = load_allowlist(ALLOWLIST_PATH)
    counts: dict = {}
    for q in quotes:
        counts[q.grade.value] = counts.get(q.grade.value, 0) + 1
    unlisted = [q for q in quotes if q.grade in ERROR_GRADES and q.key not in allowlist]
    for q in unlisted:
        typer.echo(f"ERROR {q.file}: {q.path} [{q.reference_id}] {q.grade.value}")
    stale = len(allowlist - {q.key for q in quotes}) if not files else 0
    typer.echo(
        f"Flagged quotes: {counts}; errors not allowlisted: {len(unlisted)}; "
        f"allowlist entries that now pass: {stale}"
    )
    raise typer.Exit(1 if unlisted else 0)


@app.command()
def init() -> None:
    """Create the allowlist from every current error. Refuses once it exists: it only shrinks."""
    if ALLOWLIST_PATH.exists():
        typer.echo(f"{ALLOWLIST_PATH} already exists and only shrinks; fix entries and prune instead")
        raise typer.Exit(2)
    write_allowlist(scan_files(default_files()), ALLOWLIST_PATH)
    typer.echo(f"Wrote {len(load_allowlist(ALLOWLIST_PATH))} entries to {ALLOWLIST_PATH}")


@app.command()
def prune() -> None:
    """Drop allowlist entries that no longer fail (never adds one)."""
    before = load_allowlist(ALLOWLIST_PATH)
    still = [q for q in scan_files(default_files()) if q.key in before]
    write_allowlist(still, ALLOWLIST_PATH)
    typer.echo(f"Dropped {len(before) - len(load_allowlist(ALLOWLIST_PATH))} entries that now pass")


if __name__ == "__main__":
    app()
