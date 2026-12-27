"""AlphaFold Database models as computational evidence in annotation review."""

from ai_gene_review.alphafold.afdb import (
    AlphafoldUnavailable,
    default_cache_dir,
    entry_from_payload,
    fetch_model,
    fetch_prediction,
    load_confidence,
    load_prediction,
    model_path,
    prediction_path,
)
from ai_gene_review.alphafold.features import (
    band_fractions,
    low_confidence_spans,
    mean_plddt,
    ordered_spans,
    parse_pdb_confidence,
)
from ai_gene_review.alphafold.models import (
    AlphafoldEntry,
    ConfidenceBand,
    ConfidenceSpan,
    FeatureConfidence,
    RegionPlacement,
    RegionVerdict,
    StructuralEvidenceReport,
    StructureConfidence,
)
from ai_gene_review.alphafold.review import (
    REVIEW_FEATURE_TYPES,
    build_report,
    classify_region,
    feature_confidence,
    report_for_gene,
    report_to_dict,
)

__all__ = [
    "REVIEW_FEATURE_TYPES",
    "AlphafoldEntry",
    "AlphafoldUnavailable",
    "ConfidenceBand",
    "ConfidenceSpan",
    "FeatureConfidence",
    "RegionPlacement",
    "RegionVerdict",
    "StructuralEvidenceReport",
    "StructureConfidence",
    "band_fractions",
    "build_report",
    "classify_region",
    "default_cache_dir",
    "entry_from_payload",
    "feature_confidence",
    "fetch_model",
    "fetch_prediction",
    "load_confidence",
    "load_prediction",
    "low_confidence_spans",
    "mean_plddt",
    "model_path",
    "ordered_spans",
    "parse_pdb_confidence",
    "prediction_path",
    "report_for_gene",
    "report_to_dict",
]
