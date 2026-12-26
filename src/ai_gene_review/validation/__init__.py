"""Validation subpackage for ai-gene-review.

Schema, term, and reference validation are handled by CLI tools
(linkml-validate, linkml-term-validator, linkml-reference-validator)
invoked from the justfile.  This package contains only the custom
best-practices checks and validation reporting.

The names in ``__all__`` are loaded from their submodules on first use, so
importing one light check does not load the whole gene-review validator.
``tests/test_import_weight.py`` guards this.
"""

from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ai_gene_review.validation.validation_report import (
        BatchValidationReport,
        ValidationIssue,
        ValidationReport,
        ValidationSeverity,
    )
    from ai_gene_review.validation.validator import (
        check_best_practices_rules,
        get_schema_path,
        get_validation_summary,
        load_schema,
        validate_gene_review,
        validate_multiple_files,
    )

_EXPORTS = {
    "BatchValidationReport": "validation_report",
    "ValidationIssue": "validation_report",
    "ValidationReport": "validation_report",
    "ValidationSeverity": "validation_report",
    "check_best_practices_rules": "validator",
    "get_schema_path": "validator",
    "get_validation_summary": "validator",
    "load_schema": "validator",
    "validate_gene_review": "validator",
    "validate_multiple_files": "validator",
}

__all__ = [
    "BatchValidationReport",
    "ValidationIssue",
    "ValidationReport",
    "ValidationSeverity",
    "check_best_practices_rules",
    "get_schema_path",
    "get_validation_summary",
    "load_schema",
    "validate_gene_review",
    "validate_multiple_files",
]


def __getattr__(name: str) -> Any:
    """Load a re-exported name from its submodule on first access."""
    if name not in _EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    return getattr(import_module(f"{__name__}.{_EXPORTS[name]}"), name)
