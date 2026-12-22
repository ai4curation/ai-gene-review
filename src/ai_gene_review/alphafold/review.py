"""Place a gene's curated sequence features against its AlphaFold model.

What this answers is narrow and deliberately so: for each UniProt feature a GO
claim might rest on -- an active site, a binding residue, a transmembrane helix, a
domain -- is the predicted model confident enough there to be worth citing at all?
A low-confidence region is a prompt to go back to the claim's own evidence, not a
reason to touch the annotation; a confident region corroborates nothing by itself.
The report is written so a reviewer can quote a span and say which it is.
"""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from ai_gene_review.alphafold.afdb import (
    AlphafoldUnavailable,
    load_confidence,
    load_prediction,
)
from ai_gene_review.alphafold.features import (
    band_fractions,
    disordered_spans,
    mean_plddt,
    ordered_spans,
)
from ai_gene_review.alphafold.models import (
    CONFIDENT_CUTOFF,
    LOW_CUTOFF,
    AlphafoldEntry,
    ConfidenceSpan,
    FeatureConfidence,
    RegionVerdict,
    StructuralEvidenceReport,
    StructureConfidence,
)
from ai_gene_review.sequence_read.core import ProteinRecord, read_uniprot

#: UniProt feature types a molecular-function or cellular-component claim rests on.
REVIEW_FEATURE_TYPES: tuple[str, ...] = (
    "ACT_SITE",
    "BINDING",
    "SITE",
    "DNA_BIND",
    "ZN_FING",
    "DOMAIN",
    "MOTIF",
    "COILED",
    "TRANSMEM",
    "INTRAMEM",
    "SIGNAL",
    "TRANSIT",
    "REGION",
)

STANDING_CAVEAT = (
    "pLDDT is the model's confidence in its own coordinates, not evidence for or "
    "against a function: a confident region corroborates no annotation on its own, "
    "and a low-confidence region is a prompt to re-read the claim's own evidence."
)


def classify_region(
    confidence: StructureConfidence, start: int, end: int
) -> FeatureConfidence:
    """Verdict, mean and minimum pLDDT for one 1-based inclusive range.

    >>> conf = StructureConfidence("P1", (95.0, 93.0, 20.0, 18.0), "MKTA")
    >>> classify_region(conf, 1, 2).verdict.value
    'well_ordered'
    >>> classify_region(conf, 3, 4).verdict.value
    'likely_disordered'
    >>> classify_region(conf, 9, 12).verdict.value
    'out_of_range'
    """
    if end < 1 or start > confidence.length:
        return FeatureConfidence(
            feature_type="", start=start, end=end, verdict=RegionVerdict.OUT_OF_RANGE
        )
    lo, hi = max(1, start), min(confidence.length, end)
    mean = confidence.mean_over(lo, hi)
    minimum = min(confidence.plddt[lo - 1 : hi])
    if mean >= CONFIDENT_CUTOFF:
        verdict = RegionVerdict.WELL_ORDERED
    elif mean >= LOW_CUTOFF:
        verdict = RegionVerdict.PARTLY_ORDERED
    else:
        verdict = RegionVerdict.LIKELY_DISORDERED
    return FeatureConfidence(
        feature_type="",
        start=start,
        end=end,
        verdict=verdict,
        mean_plddt=round(mean, 2),
        min_plddt=round(minimum, 2),
    )


def feature_confidence(
    record: ProteinRecord,
    confidence: StructureConfidence,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> list[FeatureConfidence]:
    """Every curated feature of the given types, with the model's confidence on it."""
    rows: list[FeatureConfidence] = []
    for feature in record.of_type(*feature_types):
        placed = classify_region(confidence, feature.start, feature.end)
        rows.append(
            FeatureConfidence(
                feature_type=feature.type,
                start=feature.start,
                end=feature.end,
                verdict=placed.verdict,
                mean_plddt=placed.mean_plddt,
                min_plddt=placed.min_plddt,
                note=feature.note,
                evidence=feature.evidence,
            )
        )
    return sorted(rows, key=lambda row: (row.start, row.end, row.feature_type))


def build_report(
    record: ProteinRecord,
    confidence: StructureConfidence,
    *,
    entry: AlphafoldEntry | None = None,
    gene: str | None = None,
    organism: str | None = None,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> StructuralEvidenceReport:
    """Assemble the per-gene structural-evidence report.

    >>> rec = ProteinRecord(accession="P1", sequence="MKTA", crc64="", sequence_version=1)
    >>> conf = StructureConfidence("P1", (95.0, 93.0, 20.0, 18.0), "MKTA")
    >>> report = build_report(rec, conf, gene="X")
    >>> report.sequence_matches_uniprot, round(report.mean_plddt, 2)
    (True, 56.5)
    """
    caveats = [STANDING_CAVEAT]
    matches = record.sequence == confidence.sequence if record.sequence else None
    if matches is False:
        if len(confidence.sequence) < len(record.sequence):
            caveats.append(
                f"The cached model covers {confidence.length} of the record's "
                f"{len(record.sequence)} residues: AFDB fragments long proteins, so "
                "positions beyond the fragment are not assessed here."
            )
        else:
            caveats.append(
                "The model sequence differs from the cached UniProt sequence; the "
                "model may be built on another sequence version, so every position "
                "below needs rechecking before it is cited."
            )
    if record.of_type("SIGNAL", "TRANSIT", "PROPEP"):
        caveats.append(
            "Cleaved N-terminal segments (signal, transit, propeptide) model poorly "
            "by construction; low pLDDT there says nothing about the mature protein."
        )

    return StructuralEvidenceReport(
        accession=confidence.accession,
        gene=gene,
        organism=organism,
        model_version=confidence.model_version
        or (entry.model_version if entry else None),
        model_source=confidence.source,
        modelled_length=confidence.length,
        mean_plddt=round(mean_plddt(confidence), 2),
        band_fractions={
            band: round(fraction, 4)
            for band, fraction in band_fractions(confidence).items()
        },
        sequence_matches_uniprot=matches,
        disordered_spans=disordered_spans(confidence),
        ordered_spans=ordered_spans(confidence),
        feature_confidence=feature_confidence(record, confidence, feature_types),
        caveats=caveats,
    )


def report_for_gene(
    organism: str,
    gene: str,
    *,
    genes_root: Path = Path("genes"),
    cache_dir: Path | None = None,
    feature_types: tuple[str, ...] = REVIEW_FEATURE_TYPES,
) -> StructuralEvidenceReport:
    """Build the report for a gene folder from the cached UniProt record and model."""
    uniprot = genes_root / organism / gene / f"{gene}-uniprot.txt"
    if not uniprot.is_file():
        raise FileNotFoundError(
            f"{uniprot} not found; run `just fetch-gene {organism} {gene}` first"
        )
    record = read_uniprot(uniprot)
    confidence = load_confidence(record.accession, cache_dir)
    try:
        entry: AlphafoldEntry | None = load_prediction(record.accession, cache_dir)
    except AlphafoldUnavailable:
        entry = None
    return build_report(
        record,
        confidence,
        entry=entry,
        gene=gene,
        organism=organism,
        feature_types=feature_types,
    )


def _span_dict(span: ConfidenceSpan) -> dict[str, Any]:
    """A span as plain YAML-friendly data."""
    return {
        "start": span.start,
        "end": span.end,
        "length": span.length,
        "band": span.band.value,
        "mean_plddt": round(span.mean_plddt, 2),
    }


def report_to_dict(report: StructuralEvidenceReport) -> dict[str, Any]:
    """The report as plain data, ready to dump as YAML beside a review."""
    data = asdict(report)
    data["disordered_spans"] = [_span_dict(span) for span in report.disordered_spans]
    data["ordered_spans"] = [_span_dict(span) for span in report.ordered_spans]
    data["feature_confidence"] = [
        {
            "feature_type": row.feature_type,
            "start": row.start,
            "end": row.end,
            "verdict": row.verdict.value,
            "mean_plddt": row.mean_plddt,
            "min_plddt": row.min_plddt,
            **({"note": row.note} if row.note else {}),
            **({"evidence": row.evidence} if row.evidence else {}),
        }
        for row in report.feature_confidence
    ]
    return data
