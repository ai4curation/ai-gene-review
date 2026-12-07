"""Evidence checks for PredictionReview sidecars, after LinkML shape validation.

Literature titles and quotations use the shared reference validator. Local file
excerpts allow layout whitespace and explicit ellipses, and are matched against the
same renderings of a source that ``validate-quotes`` offers a gene review
(``local_source_text.source_renderings``), so a quote of a UniProt ``CC`` paragraph
may run across the file's line wraps. Missing source text is an
error: an offline run must not certify evidence it cannot inspect. The CLI can
fetch missing PMID caches using the repository's publication fetcher.
A GOA file is never support (``goa_support``): whether a prediction is
already annotated, as a CNN or LSP assessment says, belongs in the summary.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
from typing import Any, Iterable

import yaml

from ai_gene_review.validation.goa_support import validate_goa_support
from ai_gene_review.validation.local_source_text import source_renderings
from ai_gene_review.validation.lrv_upgrade_baseline import baseline_note, baselined_cause
from ai_gene_review.validation.supporting_text import build_supporting_text_validator
from ai_gene_review.validation.validation_report import ValidationReport, ValidationSeverity


SCORES = {"COR": 2, "CNN": 2, "LSP": 2, "UNC": 1, "PLI": 0, "NPI": 0, "REP": 0}


EXTERNAL_SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*://")
# Bare hosts written without a scheme; scripts/hf_to_sft_predictions.py writes the only one.
EXTERNAL_HOSTS = ("huggingface.co/",)


def is_external_source(source: str) -> bool:
    """Whether a ``source_documents`` entry names a remote resource, not a repo file.

    >>> is_external_source("huggingface.co/datasets/wanglab/protein_catalogue")
    True
    >>> is_external_source("https://example.org/data.tsv")
    True
    >>> is_external_source("genes/SCHPO/pmp20/pmp20-goa.tsv")
    False
    >>> is_external_source("pmp20-bioreason-rl-predictions.md")
    False
    >>> is_external_source("SPAC8E11.10-hypotheses/x/openscientist.md")
    False
    """
    return bool(EXTERNAL_SCHEME.match(source)) or source.startswith(EXTERNAL_HOSTS)


def source_path(reference_id: str, root: Path) -> Path | None:
    """Resolve supported reference identifiers without network access."""
    if reference_id.startswith("file:"):
        relative = reference_id.removeprefix("file:")
        gene_path = root / "genes" / relative
        return gene_path if gene_path.is_file() else root / relative
    reference_id = canonical_reference_id(reference_id)
    if reference_id.startswith("PMID:"):
        return root / "publications" / f"PMID_{reference_id[5:]}.md"
    if reference_id.startswith("DOI:"):
        return root / "publications" / f"DOI_{reference_id[4:].replace('/', '_')}.md"
    return None


def canonical_reference_id(reference_id: str) -> str:
    """Upper-case a PMID or DOI prefix; other identifiers are returned unchanged.

    >>> canonical_reference_id("doi:10.64898/2026.03.19.712954")
    'DOI:10.64898/2026.03.19.712954'
    >>> canonical_reference_id("pmid:123")
    'PMID:123'
    >>> canonical_reference_id("file:SCHPO/pmp20/x.md")
    'file:SCHPO/pmp20/x.md'
    """
    prefix, sep, local = reference_id.partition(":")
    if sep and prefix.upper() in ("PMID", "DOI"):
        return f"{prefix.upper()}:{local}"
    return reference_id


def referenced_pmids(documents: Iterable[dict[str, Any]]) -> set[str]:
    """PMIDs listed under ``references``, in canonical form, for ``--fetch``.

    >>> sorted(referenced_pmids([{"references": [{"id": "pmid:42"}, {"id": "PMID:7"},
    ...                                          {"id": "doi:10.1/x"}]}]))
    ['PMID:42', 'PMID:7']
    """
    return {
        canonical_reference_id(ref["id"])
        for document in documents
        for ref in document.get("references", [])
        if canonical_reference_id(ref["id"]).startswith("PMID:")
    }


def local_quote_matches(quote: str, text: str, path: Path | None = None) -> bool:
    r"""Match literal excerpt segments, ignoring only layout whitespace.

    Segments split on ``...`` must occur in order and must not overlap, so a quote
    can neither reorder the source nor spend the same words twice.

    Giving *path* also tries the source's other renderings, from the one shared
    definition in ``local_source_text.source_renderings``: a UniProt flat file is
    offered with its two-letter line codes removed, and then without ``{ECO:...}``
    tags. A ``CC`` paragraph wraps across lines, each reopened with the code, so
    without that rendering a quote of the record's own prose looks interrupted by
    the file's left margin. That was the one asymmetry between this check and
    ``validate-quotes``: the same span was legal in a gene review and an error
    here. Other sources gain no renderings, and no rendering admits text the
    source does not contain.

    >>> local_quote_matches('DOMAIN 40..259 ... Binding domain.', 'DOMAIN  40..259\nBinding domain.')
    True
    >>> local_quote_matches('DOMAIN 41..260', 'DOMAIN 40..259')
    False
    >>> flat = 'CC   -!- FUNCTION: Binds\nCC       DNA.\n'
    >>> local_quote_matches('FUNCTION: Binds DNA.', flat)
    False
    >>> local_quote_matches('FUNCTION: Binds DNA.', flat, Path('X-uniprot.txt'))
    True
    """
    parts = [" ".join(part.split()) for part in re.split(r"\.{3}|…", quote)]
    if not any(parts):
        return False
    renderings = source_renderings(path, text) if path is not None else (text,)
    return any(_segments_in_order(parts, rendering) for rendering in renderings)


def _segments_in_order(parts: list[str], text: str) -> bool:
    """Whether each non-empty segment occurs in *text*, in order and without overlap."""
    normalized = " ".join(text.split())
    offset = 0
    for part in filter(None, parts):
        found = normalized.find(part, offset)
        if found < 0:
            return False
        offset = found + len(part)
    return True


def validate_prediction_evidence(
    path: Path, project_root: Path, *, require_excerpts: bool = False,
) -> ValidationReport:
    """Check sidecar evidence, cached publication titles, and assessment scores."""
    data = yaml.safe_load(path.read_text())
    report = ValidationReport(file_path=path, is_valid=True)
    report.metadata["verified_quotes"] = 0
    report.metadata["verified_titles"] = 0
    root = project_root.resolve()
    validator, _ = build_supporting_text_validator(root / "publications")

    def error(message: str, location: str) -> None:
        report.add_issue(ValidationSeverity.ERROR, message, path=location)

    references = {ref["id"]: ref for ref in data.get("references", [])}
    texts: dict[str, str] = {}
    sources: dict[str, Path] = {}
    for ref_id, ref in references.items():
        source = source_path(ref_id, root)
        if source is None:
            report.add_issue(ValidationSeverity.WARNING, f"Unsupported source: {ref_id}")
            continue
        if not source.is_file():
            error(f"Source unavailable: {ref_id} ({source}); fetch the publication cache if needed",
                  "references")
            continue
        texts[ref_id] = source.read_text()
        sources[ref_id] = source
        if canonical_reference_id(ref_id).startswith(("PMID:", "DOI:")):
            if validator is None:
                error("Reference validation dependency unavailable", "references")
                continue
            result = validator.validate_title(canonical_reference_id(ref_id), ref["title"])
            if not result.is_valid:
                error(f"Publication title mismatch: {ref_id}: {result.message}", "references")
            else:
                report.metadata["verified_titles"] += 1

    for source in data.get("source_documents", []):
        if not is_external_source(source) and not (root / source).is_file():
            error(f"Source document unavailable: {source}", "source_documents")

    for i, prediction in enumerate(data.get("predictions", [])):
        review = prediction.get("review") or {}
        location = f"predictions[{i}].review"
        if not review:
            report.add_issue(ValidationSeverity.WARNING, "Prediction has no assessment", path=location)
            continue
        assessment = review.get("assessment")
        if not isinstance(assessment, str) or review.get("confidence_score") != SCORES.get(assessment):
            error("Assessment and confidence_score disagree", location)
        for j, support in enumerate(review.get("supported_by", [])):
            ref_id = support["reference_id"]
            support_path = f"{location}.supported_by[{j}]"
            if ref_id not in references:
                error(f"Supporting source not listed in references: {ref_id}", support_path)
                continue
            quote = support.get("supporting_text")
            if not quote:
                severity = ValidationSeverity.ERROR if require_excerpts else ValidationSeverity.WARNING
                report.add_issue(severity, f"No supporting excerpt: {ref_id}",
                                 path=support_path)
                continue
            if ref_id not in texts:
                continue  # Source availability already reported above.
            if ref_id.startswith("file:"):
                matched = local_quote_matches(quote, texts[ref_id], sources[ref_id])
            elif validator is not None:
                matched = validator.validate(quote, canonical_reference_id(ref_id)).is_valid
            else:
                matched = False
            cause = (
                None if matched or ref_id.startswith("file:")
                else baselined_cause(f"{support_path}.supporting_text", ref_id, quote)
            )
            if matched:
                report.metadata["verified_quotes"] += 1
            elif cause is not None:
                # Listed in the linkml-reference-validator 0.9 upgrade baseline (shrink-only).
                report.add_issue(
                    ValidationSeverity.WARNING,
                    f"Supporting text does not match source: {ref_id}{baseline_note(cause)}",
                    path=support_path,
                )
            else:
                error(f"Supporting text does not match source: {ref_id}", support_path)
    validate_goa_support(data, report, path, root)
    return report


def main() -> int:
    """Validate supplied sidecars, optionally fetching missing publication caches."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--fetch", action="store_true", help="Fetch missing PMID caches")
    parser.add_argument("--require-excerpts", action="store_true",
                        help="Fail if a supporting source has no excerpt")
    parser.add_argument("--report", type=Path, help="Write detailed JSON validation results")
    args = parser.parse_args()
    if args.fetch:
        from ai_gene_review.etl.publication import cache_publication

        pmids = referenced_pmids(yaml.safe_load(path.read_text()) for path in args.files)
        for pmid in sorted(pmids):
            cache = source_path(pmid, args.project_root)
            if cache is not None and not cache.is_file():
                cache_publication(pmid, args.project_root / "publications")
    reports = [validate_prediction_evidence(path, args.project_root,
                                           require_excerpts=args.require_excerpts)
               for path in args.files]
    for report in reports:
        print(f"{report.file_path}: {report.error_count} errors, {report.warning_count} warnings; "
              f"{report.metadata['verified_titles']} titles, "
              f"{report.metadata['verified_quotes']} quotes verified")
        for issue in report.issues:
            print(issue)
    if args.report:
        import json

        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps([r.model_dump(mode="json") for r in reports], indent=2) + "\n")
    return int(any(not report.is_valid for report in reports))


if __name__ == "__main__":
    raise SystemExit(main())
