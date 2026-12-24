"""Export defense-family calls as reviewable ``PredictionReview`` documents.

This is step 3 of the integration plan in
`projects/PROKARYOTIC_IMMUNITY_TERM_PREDICTION.md`: a predictor emits normalized
family calls, :func:`ai_gene_review.defense_go.wrap_prediction` resolves them to
stable family IDs and mapping policy, and this module turns the resolved calls
into review-ready YAML.

Nothing here decides whether a suggestion is right. Every emitted row is ``UNC``
with ``confidence_score: 1`` -- a family-level call shows that a protein belongs
to a defense system, not that this gene product does the work of the process --
and families with no automatic mapping are named in the document description
rather than dropped.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from ai_gene_review.datamodel.gene_review_model import (
    GeneReviewStatusEnum,
    PredictionAssessmentEnum,
)
from ai_gene_review.defense_go.models import (
    DefenseFamilyPrediction,
    GoTermMapping,
    WrappedDefensePrediction,
)
from ai_gene_review.defense_go.registry import (
    DefenseGoRegistry,
    load_default_registry,
    wrap_predictions,
)
from ai_gene_review.validation.validator import get_project_root

DEFAULT_SOURCE_METHOD = "defense-family-prediction"
"""Source method recorded when a call does not name the predictor that made it."""

UNADJUDICATED_ASSESSMENT = PredictionAssessmentEnum.UNC
"""Every exported row is uncertain until a curator reviews the gene-level evidence."""

UNADJUDICATED_CONFIDENCE_SCORE = 1
"""The confidence score de Crecy-Lagard et al. 2025 pair with ``UNC``."""

_UNADJUDICATED_NOTE = (
    f"No curator has assessed this row: a family-level call places the protein in a "
    f"defense system but does not show that this gene product does the work of the "
    f"term, so the row is exported as {UNADJUDICATED_ASSESSMENT.value} "
    f"(CS={UNADJUDICATED_CONFIDENCE_SCORE}) for gene-level review."
)


@dataclass(frozen=True, slots=True)
class DefensePredictionTarget:
    """The gene product a set of defense-family calls was made on.

    The taxon is supplied by the caller rather than looked up, because
    ``PredictionReview.taxon`` is term-validated against NCBITaxon: the label
    has to be the verbatim NCBITaxon label for the id.
    """

    id: str
    gene_symbol: str
    taxon_id: str
    taxon_label: str
    locus_tag: str | None = None


def build_prediction_review(
    target: DefensePredictionTarget,
    predictions: Iterable[DefenseFamilyPrediction | str],
    *,
    registry: DefenseGoRegistry | None = None,
    default_source_method: str = DEFAULT_SOURCE_METHOD,
    source_version: str | None = None,
    source_reference_id: str | None = None,
    source_documents: Sequence[str] = (),
) -> dict[str, Any]:
    """Build a ``PredictionReview`` payload from defense-family calls.

    Args:
        target: The gene product the calls were made on.
        predictions: Family calls, as :class:`DefenseFamilyPrediction` objects or
            bare family labels. An unregistered family raises ``KeyError``.
        registry: Registry to resolve against; defaults to the packaged one.
        default_source_method: ``source_method`` for calls with no ``source``.
        source_version: Version or date of the predictor, recorded on each row.
        source_reference_id: Citation for the predictor, recorded on each row.
        source_documents: Further provenance paths, after the registry itself.

    Returns:
        A mapping that validates as ``PredictionReview``.

    Example:
        >>> target = DefensePredictionTarget(
        ...     id="Q46896",
        ...     gene_symbol="ygbT",
        ...     taxon_id="NCBITaxon:83333",
        ...     taxon_label="Escherichia coli K-12",
        ... )
        >>> document = build_prediction_review(target, ["CRISPR-Cas"])
        >>> document["predictions"][0]["predicted_term"]["id"]
        'GO:0099048'
        >>> document["predictions"][0]["review"]["assessment"]
        'UNC'
    """
    active_registry = registry or load_default_registry()
    wrapped = wrap_predictions(predictions, registry=active_registry)
    grouped = _group_automatic_mappings(wrapped, default_source_method)

    payload: dict[str, Any] = {
        "id": target.id,
        "gene_symbol": target.gene_symbol,
        "taxon": {"id": target.taxon_id, "label": target.taxon_label},
        "status": GeneReviewStatusEnum.INITIALIZED.value,
        "description": _describe_export(
            target, wrapped, active_registry, grouped, default_source_method
        ),
    }
    if target.locus_tag is not None:
        payload["locus_tag"] = target.locus_tag
    payload["source_documents"] = _provenance_paths(active_registry, source_documents)
    payload["predictions"] = [
        _prediction_row(
            source_method=source_method,
            calls=calls,
            registry=active_registry,
            source_version=source_version,
            source_reference_id=source_reference_id,
        )
        for (source_method, _), calls in grouped.items()
    ]
    return payload


def write_prediction_review(path: Path, document: dict[str, Any]) -> Path:
    """Write an exported ``PredictionReview`` payload to ``path``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=100),
        encoding="utf-8",
    )
    return path


def _group_automatic_mappings(
    wrapped: Sequence[WrappedDefensePrediction], default_source_method: str
) -> dict[tuple[str, str], list[tuple[WrappedDefensePrediction, GoTermMapping]]]:
    """Group automatic mappings by predictor and term, preserving call order.

    Two families that map to the same term under the same predictor are one
    reviewable claim, so they share a row; the same family called by two
    predictors stays two rows, because the provenance differs.
    """
    grouped: dict[
        tuple[str, str], list[tuple[WrappedDefensePrediction, GoTermMapping]]
    ] = {}
    for call in wrapped:
        source_method = call.source or default_source_method
        for mapping in call.automatic_terms:
            grouped.setdefault((source_method, mapping.term.id), []).append(
                (call, mapping)
            )
    return grouped


def _prediction_row(
    *,
    source_method: str,
    calls: Sequence[tuple[WrappedDefensePrediction, GoTermMapping]],
    registry: DefenseGoRegistry,
    source_version: str | None,
    source_reference_id: str | None,
) -> dict[str, Any]:
    """Build one ``PredictedAnnotation`` row for a term under one predictor."""
    mapping = calls[0][1]
    row: dict[str, Any] = {"source_method": source_method}
    if source_version is not None:
        row["source_version"] = source_version
    if source_reference_id is not None:
        row["source_reference_id"] = source_reference_id
    row["predicted_term"] = {"id": mapping.term.id, "label": mapping.term.label}
    row["predicted_term_type"] = mapping.term_type.value
    row["review"] = {
        "assessment": UNADJUDICATED_ASSESSMENT.value,
        "confidence_score": UNADJUDICATED_CONFIDENCE_SCORE,
        "summary": _summarize_row(calls, registry),
    }
    return row


def _summarize_row(
    calls: Sequence[tuple[WrappedDefensePrediction, GoTermMapping]],
    registry: DefenseGoRegistry,
) -> str:
    """State where a suggested term came from, and under what policy."""
    mapping = calls[0][1]
    sentences = [
        "Unadjudicated defense-family export. The predictor called "
        + "; ".join(_describe_call(call) for call, _ in calls)
        + ".",
        f"Defense-family registry version {registry.version} maps "
        + ", ".join(call.family.id for call, _ in calls)
        + f" to {mapping.term.id} ({mapping.term.label}) with relation "
        f"{mapping.relation} under the {mapping.policy.value} policy, "
        f"evidence code {_describe_evidence_code(mapping)}.",
    ]
    rationales = _unique(_flatten_text(each.rationale for _, each in calls))
    if rationales:
        sentences.append("Mapping rationale: " + " ".join(rationales))
    notes = _unique(_flatten_text(call.review_notes for call, _ in calls))
    if notes:
        sentences.append("Family review notes: " + " ".join(notes))
    sentences.append(_UNADJUDICATED_NOTE)
    return " ".join(sentences)


def _describe_export(
    target: DefensePredictionTarget,
    wrapped: Sequence[WrappedDefensePrediction],
    registry: DefenseGoRegistry,
    grouped: dict[
        tuple[str, str], list[tuple[WrappedDefensePrediction, GoTermMapping]]
    ],
    default_source_method: str,
) -> str:
    """Describe the export, including everything it did not emit as a row."""
    header = (
        f"Unadjudicated defense-family export for {target.id} ({target.gene_symbol}). "
    )
    if not wrapped:
        return header + (
            "The predictor returned no defense-family calls, so there is nothing to "
            "review here; this is a recorded absence, not a missing document."
        )

    methods = _unique([call.source or default_source_method for call in wrapped])
    row_count = len(grouped)
    plural = "" if row_count == 1 else "s"
    body = [
        header
        + f"{len(wrapped)} family call(s) from {', '.join(methods)} were resolved "
        f"against defense-family registry version {registry.version}, and "
        f"{row_count} automatic GO suggestion{plural} emitted as "
        f"{UNADJUDICATED_ASSESSMENT.value} "
        f"(CS={UNADJUDICATED_CONFIDENCE_SCORE}) row{plural} awaiting gene-level "
        "review. No row in this document is a curated assessment."
    ]

    unmapped = [call for call in wrapped if not call.automatic_terms]
    if unmapped:
        body.append(
            "Families resolved without an automatic GO mapping, recorded here rather "
            "than dropped: "
            + "; ".join(
                f"{call.family.id} ({call.family.label}): "
                + (" ".join(_flatten_text([call.review_notes])) or "no review notes")
                for call in _unique_by_family(unmapped)
            )
        )

    review_only = [
        (call, mapping) for call in wrapped for mapping in call.review_only_terms
    ]
    if review_only:
        body.append(
            "GO suggestions held back for curator review, not emitted as prediction "
            "rows: "
            + "; ".join(
                f"{mapping.term.id} ({mapping.term.label}) from {call.family.id} "
                f"under the {mapping.policy.value} policy"
                for call, mapping in review_only
            )
        )
    return " ".join(body)


def _describe_call(call: WrappedDefensePrediction) -> str:
    """Describe one resolved family call and its predictor confidence."""
    return (
        f"{call.family.id} ({call.family.label}), matched from "
        f'"{call.matched_input}", {_describe_confidence(call.confidence)}'
    )


def _describe_confidence(confidence: float | None) -> str:
    """Report a predictor confidence, without inventing one when absent."""
    if confidence is None:
        return "confidence not stated"
    return f"confidence {confidence:g}"


def _describe_evidence_code(mapping: GoTermMapping) -> str:
    """Report the evidence code an accepted suggestion would carry."""
    if mapping.evidence_code is None:
        return "not declared"
    return mapping.evidence_code.value


def _provenance_paths(
    registry: DefenseGoRegistry, source_documents: Sequence[str]
) -> list[str]:
    """List the registry that made the calls reviewable, then caller provenance."""
    return _unique([_repo_relative(registry.source_path), *source_documents])


def _repo_relative(path: Path) -> str:
    """Express a path relative to the project root when it sits inside it.

    The project root rather than the working directory: ``source_documents``
    entries are resolved against the project root by
    :func:`ai_gene_review.validation.prediction_evidence.validate_prediction_evidence`,
    so a path relativized against a gene directory would not resolve there.
    """
    resolved = path.resolve()
    project_root = get_project_root().resolve()
    if resolved.is_relative_to(project_root):
        return resolved.relative_to(project_root).as_posix()
    return resolved.as_posix()


def _unique(values: Iterable[str]) -> list[str]:
    """Return values in first-seen order, without duplicates."""
    seen: dict[str, None] = {}
    for value in values:
        seen.setdefault(value, None)
    return list(seen)


def _unique_by_family(
    calls: Iterable[WrappedDefensePrediction],
) -> list[WrappedDefensePrediction]:
    """Return one call per family, in first-seen order."""
    seen: dict[str, WrappedDefensePrediction] = {}
    for call in calls:
        seen.setdefault(call.family.id, call)
    return list(seen.values())


def _flatten_text(values: Iterable[Iterable[str] | str]) -> list[str]:
    """Flatten registry prose into non-empty, whitespace-normalized sentences."""
    flattened: list[str] = []
    for value in values:
        items = [value] if isinstance(value, str) else list(value)
        flattened.extend(" ".join(item.split()) for item in items if item.strip())
    return flattened
