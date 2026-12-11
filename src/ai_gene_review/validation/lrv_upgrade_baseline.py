"""Shrink-only grace baseline for quotes that linkml-reference-validator 0.9 newly rejects.

linkml-reference-validator 0.9 checks more than 0.3 did. It requires a quote to start
and end on whole words ("a quote of 'activates' does not match 'inactivates'"), and
it also checks ``references[].findings[]`` quotes and reference titles it used to
skip. On the corpus at the time of the upgrade this turned quotes that had passed for
months into errors. They are listed in ``conf/lrv_upgrade_baseline.yaml`` and
reported as warnings, so the upgrade does not block every pull request that touches
an affected file. Each entry is filed under the cause that has to be fixed:

* ``truncated_quote`` (A): the review's quote stops or starts inside a word or number
  ("COS-7 cel", "EC50=2.", "IL-1" for IL-1β). Fix the quote in the review.
* ``welded_table`` (B): the quote is right, but the cached publication's table text
  runs its cells together ("PP3420sensor histidine kinase3.38"), so no quote taken
  from it can end on a word. Fix the cached publication.
* ``not_found`` (C): the validator cannot match the quote or title in the cached record.
* ``welded_citation`` (D): citation markers run into the quoted token. Restore the
  separator in the cached publication.

The upgrade snapshot is committed. Restore it from git if it is deleted.
``prune`` drops entries that now pass, and CI compares the remaining keys with
the base revision. Unlisted failures are errors.

An entry is keyed on the quote's path in its document and
``quote_digest(reference_id, text)``, as in ``local_source_text``: the reference
validator plugin does not see file names. The file name is recorded for readers.

    just lrv-upgrade-baseline scan     # counts by cause, and entries that now pass
    just lrv-upgrade-baseline prune    # drop entries that now pass

See ``docs/lrv_upgrade_baseline.md``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

import typer
import yaml

from ai_gene_review.validation.local_source_text import PROJECT_ROOT, baseline_key, quote_digest
from ai_gene_review.validation.supporting_text import build_supporting_text_validator

BASELINE_PATH = PROJECT_ROOT / "conf" / "lrv_upgrade_baseline.yaml"

_MARKER = "_ai_gene_review_lrv_upgrade_baseline"
_ORIGINAL_ATTR = "_ai_gene_review_lrv_upgrade_original_process"


class Cause(str, Enum):
    """Why a baselined quote fails, which says where the fix belongs."""

    TRUNCATED_QUOTE = "truncated_quote"
    WELDED_TABLE = "welded_table"
    NOT_FOUND = "not_found"
    WELDED_CITATION = "welded_citation"


#: ``(path, digest)`` -> cause.
Baseline = Dict[Tuple[str, str], Cause]


@lru_cache(maxsize=4)
def load_baseline(path: Path = BASELINE_PATH) -> Baseline:
    """The baselined quotes, keyed on ``(path, quote digest)``.

    >>> load_baseline(Path("/nonexistent.yaml"))
    {}
    """
    if not path.exists():
        return {}
    loaded = yaml.safe_load(path.read_text()) or {}
    return {
        (str(e["path"]), str(e["digest"])): Cause(e["cause"])
        for e in loaded.get("entries") or []
    }


def baselined_cause(
    path: str, reference_id: str, text: str, baseline_path: Optional[Path] = None
) -> Optional[Cause]:
    """The cause a failing quote or title is listed under, or None if it is not listed.

    *path* is the failing value's path in its document, for example
    ``references[0].findings[1].supporting_text``. *baseline_path* defaults to the
    module's ``BASELINE_PATH``, looked up at call time so redirecting it also
    redirects reads.

    >>> baselined_cause("x.supporting_text", "PMID:1", "q", Path("/nonexistent.yaml")) is None
    True
    """
    listed_in = BASELINE_PATH if baseline_path is None else baseline_path
    return load_baseline(listed_in).get((path, quote_digest(reference_id.strip(), text)))


def baseline_note(cause: Cause, baseline_path: Optional[Path] = None) -> str:
    """The suffix added to a downgraded message.

    >>> baseline_note(Cause.WELDED_TABLE, PROJECT_ROOT / "conf" / "lrv_upgrade_baseline.yaml")
    ' (known since the linkml-reference-validator 0.9 upgrade: welded_table, listed in conf/lrv_upgrade_baseline.yaml)'
    """
    path = BASELINE_PATH if baseline_path is None else baseline_path
    listed_in = baseline_key(path) or str(path)
    return (
        f" (known since the linkml-reference-validator 0.9 upgrade: {cause.value}, "
        f"listed in {listed_in})"
    )


def _value_of(instance: Any) -> Optional[Tuple[str, str]]:
    """``(reference_id, text)`` of a plugin result's instance: a quote or a title."""
    if not isinstance(instance, dict):
        return None
    reference_id = instance.get("reference_id")
    text = instance.get("supporting_text", instance.get("title"))
    if isinstance(reference_id, str) and isinstance(text, str):
        return reference_id, text
    return None


def install_lrv_upgrade_baseline(baseline_path: Optional[Path] = None) -> None:
    """Report the reference validator plugin's baselined errors as warnings.

    Wraps ``ReferenceValidationPlugin.process``, the per-document entry point, so each
    result is graded once. Installing again replaces the previous installation.
    """
    from linkml.validator.report import Severity
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    uninstall_lrv_upgrade_baseline()
    original = ReferenceValidationPlugin.process
    listed_in = BASELINE_PATH if baseline_path is None else baseline_path

    def process(self, instance, context):  # type: ignore[no-untyped-def]
        for result in original(self, instance, context):
            value = _value_of(result.instance)
            if result.severity == Severity.ERROR and value is not None:
                cause = baselined_cause(result.instantiates or "", *value, baseline_path=listed_in)
                if cause is not None:
                    result = result.model_copy(update={
                        "severity": Severity.WARN,
                        "message": result.message + baseline_note(cause, listed_in),
                    })
            yield result

    setattr(ReferenceValidationPlugin, _ORIGINAL_ATTR, original)
    ReferenceValidationPlugin.process = process  # type: ignore[method-assign]
    setattr(ReferenceValidationPlugin, _MARKER, True)


def uninstall_lrv_upgrade_baseline() -> None:
    """Restore the plugin's own ``process``. A no-op when not installed."""
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    if not getattr(ReferenceValidationPlugin, _MARKER, False):
        return
    ReferenceValidationPlugin.process = getattr(  # type: ignore[method-assign]
        ReferenceValidationPlugin, _ORIGINAL_ATTR
    )
    delattr(ReferenceValidationPlugin, _ORIGINAL_ATTR)
    delattr(ReferenceValidationPlugin, _MARKER)


# --- Classifying a failure ---

_PARTIAL_WORD = re.compile(r"Text part occurs only inside longer words: '(.*?)'\. A match must")


def _normalize(text: str) -> str:
    return " ".join(text.split()).lower()


def _welded(before: str, right: str) -> bool:
    """Whether text ending in *before* and continuing with *right* has table cells run together.

    A lowercase word followed by a capital, or a letter and a digit side by side, is
    how extracted table cells meet ("kinase3.38", "333PP3420", "oxidaseUnknown"). A
    truncated word ("cel|ls"), number ("2.|4"), symbol ("IL-1|β"), subscript
    ("BH|₂") or one-letter prefix ("(h|ASC-1)") continues in its own way instead.

    >>> _welded("kinase", "3"), _welded("33", "P"), _welded("oxidase", "U")
    (True, True, True)
    >>> _welded("cel", "l"), _welded("2.", "4"), _welded("IL-1", "β"), _welded("BH", "₂"), _welded("(h", "A")
    (False, False, False, False, False)
    """
    left = before[-1:]
    if re.fullmatch(r"[a-z]{3}", before[-3:]) and right.isascii() and right.isupper():
        return True
    return bool(
        (re.fullmatch(r"[A-Za-z]", left) and re.fullmatch(r"[0-9]", right))
        or (re.fullmatch(r"[0-9]", left) and re.fullmatch(r"[A-Za-z]", right))
    )


# In older XML extractions a citation can immediately follow a named token
# ending in a digit ("Sac132" for Sac1, ref. 32). A period between digits
# also survives LRV normalization ("TRAP1.31,72"). Keep decimal quantities,
# table numbers and dotted identifiers such as Cas7.6f out of this class.
_NAMED_TOKEN = re.compile(r"\b[A-Za-z][\w/-]*[0-9]$")
_CITATIONS = re.compile(r"[0-9]{1,3}(?:[,–—-][0-9]{1,3})*(?=[.,;:)\s]|$)")


def _welded_citation(part: str, suffix: str) -> bool:
    token = part.rstrip(".")
    if not _NAMED_TOKEN.search(token):
        return False
    suffix = part[len(token):] + suffix
    if not suffix.startswith("."):
        return _CITATIONS.match(suffix) is not None
    # A single dotted number within a name (dPld3.1 extracts) is ambiguous.
    # Citation lists/ranges or the start of the next sentence distinguish it.
    marker = _CITATIONS.match(suffix, 1)
    return bool(marker and (
        not marker.group().isdigit() or re.match(r"\s+[A-Z]", suffix[marker.end():])
    ))


def classify(message: str, reference_id: str, publications_dir: Path) -> Cause:
    """File a failing quote's message under its cause.

    Inspect the failing edges in the raw cache for joined citations and table cells.
    Other whole-word failures are filed under ``truncated_quote``.
    Everything else (not found, title mismatch) is ``not_found``.
    """
    match = _PARTIAL_WORD.search(message)
    if match is None:
        return Cause.NOT_FOUND
    stem = reference_id.strip().replace(":", "_", 1).replace("/", "_")
    record = publications_dir / f"{stem}.md"
    if not record.exists():
        return Cause.TRUNCATED_QUOTE
    text = " ".join(record.read_text(errors="replace").split())
    lowered = text.lower()
    part = _normalize(match.group(1))
    start = lowered.find(part)
    while start != -1:
        end = start + len(part)
        if _welded_citation(part, text[end:end + 80]):
            return Cause.WELDED_CITATION
        after = text[end] if end < len(text) else " "
        if _welded(text[max(0, start - 3):start], text[start]) or _welded(text[max(0, end - 3):end], after):
            return Cause.WELDED_TABLE
        start = lowered.find(part, start + 1)
    return Cause.TRUNCATED_QUOTE


# --- Scanning the corpus for scan and prune ---


@dataclass(frozen=True)
class Failure:
    """One quote or title that fails, with its cause."""

    file: str
    path: str
    reference_id: str
    text: str
    cause: Cause

    @property
    def key(self) -> Tuple[str, str]:
        """The baseline key."""
        return (self.path, quote_digest(self.reference_id.strip(), self.text))


def gene_review_files(project_root: Path = PROJECT_ROOT) -> List[Path]:
    """The gene reviews, which the reference validator plugin checks."""
    return sorted(project_root.glob("genes/*/*/*-ai-review.yaml"))


def iter_failures(files: List[Path], publications_dir: Path = PROJECT_ROOT / "publications") -> Iterator[Failure]:
    """Every error the reference validator plugin raises in *files*, unbaselined.

    Runs the plugin as ``reference_cli`` does (title matching and full-text-request
    grading installed), so a quote counts here exactly when it would fail there.
    """
    from linkml.validator import Validator
    from linkml.validator.report import Severity
    from linkml_reference_validator.models import ReferenceValidationConfig
    from linkml_reference_validator.plugins.reference_validation_plugin import (
        ReferenceValidationPlugin,
    )

    from ai_gene_review.validation.full_text_request import install_full_text_request_grading
    from ai_gene_review.validation.title_matching import install_title_matching

    install_title_matching()
    install_full_text_request_grading()
    uninstall_lrv_upgrade_baseline()
    config_data = yaml.safe_load((PROJECT_ROOT / "conf" / "reference_validator_config.yaml").read_text())
    config_data.update(
        cache_dir=publications_dir,
        reference_base_dir=PROJECT_ROOT / config_data.get("reference_base_dir", "genes"),
        signed_excerpts_dir=PROJECT_ROOT / config_data.get("signed_excerpts_dir", "signed_excerpts"),
    )
    plugin = ReferenceValidationPlugin(config=ReferenceValidationConfig(**config_data))
    validator = Validator(
        schema=str(PROJECT_ROOT / "src/ai_gene_review/schema/gene_review.yaml"),
        validation_plugins=[plugin],
    )
    for file in files:
        report = validator.validate(yaml.safe_load(file.read_text()), target_class="GeneReview")
        for result in report.results:
            value = _value_of(result.instance)
            if result.severity != Severity.ERROR or value is None:
                continue
            reference_id, text = value
            yield Failure(
                baseline_key(file) or str(file), result.instantiates or "", reference_id, text,
                classify(result.message, reference_id, publications_dir),
            )


def iter_quote_check_failures(files: List[Path]) -> Iterator[Failure]:
    """Every literature quote ``just validate-quotes`` rejects in *files* (non-gene kinds).

    Quotes already listed in ``conf/quote_check_baseline.yaml`` are left to it; only
    literature quotes are considered, since the upgrade changed only that check.
    """
    from ai_gene_review.validation import quote_check

    previous = quote_check.load_baseline()
    validator, _ = build_supporting_text_validator(PROJECT_ROOT / "publications")
    for file in files:
        key = baseline_key(file) or str(file)
        known = previous.get(key, {}).get(quote_check.Outcome.NOT_FOUND.value, set())
        for q in quote_check.iter_quotes(yaml.safe_load(file.read_text())):
            if not q.reference_id or quote_check.literature_prefix(q.reference_id) is None:
                continue
            # check_quote, not check_document: the latter applies this baseline too.
            result = quote_check.check_quote(q, PROJECT_ROOT, validator)
            if (
                result.outcome is not quote_check.Outcome.NOT_FOUND
                or quote_digest(q.reference_id, q.text) in known
            ):
                continue
            yield Failure(
                key, q.path, q.reference_id, q.text,
                classify(result.detail, q.reference_id, PROJECT_ROOT / "publications"),
            )


def all_failures() -> List[Failure]:
    """Unbaselined failures across gene reviews and the other quote-carrying files."""
    from ai_gene_review.validation import quote_check

    return [
        *iter_failures(gene_review_files()),
        *iter_quote_check_failures(quote_check.default_files()),
    ]


def write_baseline(
    entries: List[Dict[str, str]], path: Path, added: str, empty_by: str, initial_count: int
) -> None:
    """Write *entries* as the baseline at *path*, under its header."""
    entries = sorted(entries, key=lambda e: (e["cause"], e["file"], e["path"]))
    header = f"""\
# Grace baseline for quotes and titles that linkml-reference-validator 0.9
# rejects and 0.3 accepted (whole-word matching, newly checked findings and
# titles). Generated by ai_gene_review.validation.lrv_upgrade_baseline; never add
# entries by hand. A listed failure is reported as a WARNING, any other as an
# ERROR. It only shrinks: fix an entry, then `just lrv-upgrade-baseline prune`.
#
# Causes, by where the fix belongs:
#   truncated_quote  (A) the review's quote starts or ends inside a word or number
#   welded_table     (B) the cached publication's table text runs cells together
#   not_found        (C) the validator cannot match the quote or title in the cache
#   welded_citation  (D) separate a citation marker from the quoted token in the cache
#
# Added {added}; target: empty by {empty_by}.
"""
    body = {"added": added, "empty_by": empty_by, "initial_count": initial_count, "entries": entries}
    path.write_text(header + yaml.safe_dump(body, sort_keys=False, width=100, allow_unicode=True))
    load_baseline.cache_clear()


def read_baseline_file(path: Path = BASELINE_PATH) -> Dict[str, Any]:
    """The baseline file's fields: ``added``, ``empty_by``, ``initial_count``, ``entries``."""
    loaded = yaml.safe_load(path.read_text()) or {}
    return {"added": str(loaded["added"]), "empty_by": str(loaded["empty_by"]),
            "initial_count": int(loaded["initial_count"]), "entries": loaded.get("entries") or []}


app = typer.Typer(help=__doc__.splitlines()[0])


@app.command()
def init() -> None:
    """The upgrade snapshot has been taken. Restore it from git if missing."""
    typer.echo("The upgrade baseline is frozen. Restore it from git or use prune.")
    raise typer.Exit(2)


@app.command()
def check_shrink(previous: Path) -> None:
    """Reject entries that were absent in the base revision, even after a prune."""
    if not previous.is_file() or not BASELINE_PATH.is_file():
        raise typer.BadParameter("Both the previous and current baseline must exist")
    added = load_baseline(BASELINE_PATH).keys() - load_baseline(previous).keys()
    for path, digest in sorted(added):
        typer.echo(f"New upgrade baseline entry: {path} ({digest})")
    if added:
        raise typer.Exit(1)


@app.command()
def scan() -> None:
    """Count baselined failures by cause, and report unlisted failures and fixed entries."""
    baseline = load_baseline()
    failures = all_failures()
    current = {f.key for f in failures}
    unlisted = [f for f in failures if f.key not in baseline]
    for f in unlisted:
        typer.echo(f"ERROR {f.file}: {f.path} [{f.reference_id}] {f.cause.value}")
    counts = {c.value: 0 for c in Cause}
    for key, cause in baseline.items():
        if key in current:
            counts[cause.value] += 1
    typer.echo(
        f"Baselined failures by cause: {counts}; unlisted failures: {len(unlisted)}; "
        f"entries that now pass: {len(set(baseline) - current)}"
    )
    raise typer.Exit(1 if unlisted else 0)


@app.command()
def prune() -> None:
    """Drop entries that no longer fail (never adds one)."""
    if not BASELINE_PATH.exists():
        typer.echo(f"{BASELINE_PATH} does not exist")
        raise typer.Exit(2)
    stored = read_baseline_file()
    current = {f.key for f in all_failures()}
    kept = [e for e in stored["entries"] if (str(e["path"]), str(e["digest"])) in current]
    write_baseline(kept, BASELINE_PATH, stored["added"], stored["empty_by"], stored["initial_count"])
    typer.echo(f"Dropped {len(stored['entries']) - len(kept)} entries that now pass; {len(kept)} remain")


if __name__ == "__main__":
    app()
