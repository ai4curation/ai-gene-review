"""Translate prokaryotic defense-family calls into reviewable GO suggestions."""

from ai_gene_review.defense_go.models import (
    DefenseFamily,
    DefenseFamilyPrediction,
    GoTermMapping,
    MappingPolicy,
    WrappedDefensePrediction,
)
from ai_gene_review.defense_go.prediction_review import (
    DEFAULT_SOURCE_METHOD,
    DefensePredictionTarget,
    build_prediction_review,
    write_prediction_review,
)
from ai_gene_review.defense_go.registry import (
    DefenseGoRegistry,
    default_registry_path,
    load_default_registry,
    load_registry,
    normalize_family_query,
    wrap_prediction,
    wrap_predictions,
)

__all__ = [
    "DEFAULT_SOURCE_METHOD",
    "DefenseFamily",
    "DefenseFamilyPrediction",
    "DefenseGoRegistry",
    "DefensePredictionTarget",
    "GoTermMapping",
    "MappingPolicy",
    "WrappedDefensePrediction",
    "build_prediction_review",
    "default_registry_path",
    "load_default_registry",
    "load_registry",
    "normalize_family_query",
    "wrap_prediction",
    "wrap_predictions",
    "write_prediction_review",
]
