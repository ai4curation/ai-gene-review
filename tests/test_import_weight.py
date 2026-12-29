"""Light modules must not load the full validator or the renderers at import."""

import subprocess
import sys

import pytest

HEAVY = (
    "ai_gene_review.validation.validator",
    "ai_gene_review.datamodel.gene_review_model",
    "ai_gene_review.render",
    "oaklib",
)


@pytest.mark.parametrize(
    "module",
    [
        "ai_gene_review.etl.panther_release",
        "ai_gene_review.module_logic",
        "ai_gene_review.module_boolean",
        "ai_gene_review.module_fba",
        "ai_gene_review.module_notation",
        "ai_gene_review.sequence_read.core",
        "ai_gene_review.validation.rhea_review_mappings",
        "ai_gene_review.validation.specificity_fingerprint",
        "ai_gene_review.validation.validation_report",
    ],
)
def test_light_module_stays_light(module: str) -> None:
    """Import in a fresh interpreter, since this process has loaded everything."""
    code = (
        f"import sys, {module}; "
        f"print(*[m for m in {HEAVY!r} if m in sys.modules])"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.split() == []


def test_cli_does_not_load_oaklib() -> None:
    """Every command pays for the CLI imports, and only drawing needs oaklib."""
    code = "import sys, ai_gene_review.cli; print('oaklib' in sys.modules)"
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == "False"


def test_validation_reexports_still_resolve() -> None:
    """Every name in ``__all__`` is importable, and unknown names still fail."""
    import ai_gene_review.validation as validation

    for name in validation.__all__:
        assert getattr(validation, name) is not None
    with pytest.raises(AttributeError):
        validation.no_such_name


def test_is_a_literal_matches_oaklib() -> None:
    """The diagram code copies this constant so that it need not import oaklib."""
    from oaklib.datamodels.vocabulary import IS_A

    from ai_gene_review.draw import go_slim_mapper

    assert go_slim_mapper.IS_A == IS_A
