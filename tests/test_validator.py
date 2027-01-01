"""Tests for the gene review validator.

Schema validation is handled by ``linkml-validate`` CLI (tested via subprocess).
Best-practices checks are tested via ``validate_gene_review()`` Python API.
"""

import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation import (
    ValidationReport,
    validate_gene_review,
    validate_multiple_files,
    ValidationSeverity,
)
from ai_gene_review.validation.validator import get_schema_path
from ai_gene_review.cli import _run_validation_command


# ---------------------------------------------------------------------------
# Schema validation (linkml-validate CLI)
# ---------------------------------------------------------------------------

def test_schema_valid_file():
    """Test that a valid file passes schema validation via CLI."""
    yaml_file = Path("tests/input/CFAP300-ai-review.yaml")
    if not yaml_file.exists():
        pytest.skip("CFAP300 test input not found")

    result = subprocess.run(
        ["uv", "run", "linkml-validate",
         "--schema", str(get_schema_path()),
         "--target-class", "GeneReview",
         str(yaml_file)],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, f"Valid file should pass: {result.stdout + result.stderr}"


def test_schema_invalid_file():
    """Test that missing required fields are caught by schema validation CLI."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump({"id": "TEST123"}, f)  # Missing gene_symbol
        temp_file = Path(f.name)

    try:
        result = subprocess.run(
            ["uv", "run", "linkml-validate",
             "--schema", str(get_schema_path()),
             "--target-class", "GeneReview",
             str(temp_file)],
            capture_output=True, text=True,
        )
        assert result.returncode != 0, "Missing gene_symbol should fail schema validation"
    finally:
        temp_file.unlink()


def test_schema_invalid_taxon_id():
    """Test that numeric taxon ID (should be string) is caught by schema validation CLI."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump({
            "id": "Q456",
            "gene_symbol": "GENE2",
            "description": "Test gene",
            "taxon": {"id": 9606, "label": "Homo sapiens"},
        }, f)
        temp_file = Path(f.name)

    try:
        result = subprocess.run(
            ["uv", "run", "linkml-validate",
             "--schema", str(get_schema_path()),
             "--target-class", "GeneReview",
             str(temp_file)],
            capture_output=True, text=True,
        )
        assert result.returncode != 0, "Numeric taxon ID should fail schema validation"
        assert "not of type 'string'" in result.stdout + result.stderr
    finally:
        temp_file.unlink()


@pytest.mark.parametrize(
    "taxon_id,blocked",
    [
        ("NCBITaxon:3055", False),
        ("NCBITaxon:CHLRE", True),
        ("uniprot:CHLRE", True),
        (9606, True),
    ],
)
def test_best_practices_taxon_id_must_be_numeric_ncbitaxon(tmp_path: Path, taxon_id, blocked: bool):
    """A placeholder taxon id such as NCBITaxon:<CODE> is a best-practices error."""
    review = tmp_path / "X-ai-review.yaml"
    review.write_text(yaml.dump({
        "id": "Q456",
        "gene_symbol": "X",
        "description": "Test gene with a long enough description",
        "taxon": {"id": taxon_id, "label": "Chlamydomonas reinhardtii"},
    }))
    report = validate_gene_review(review, check_best_practices=True)
    taxon_errors = [
        i for i in report.issues
        if i.path == "taxon.id" and i.severity == ValidationSeverity.ERROR
    ]
    assert bool(taxon_errors) is blocked


def test_cli_validate_rejects_schema_structural_errors():
    """The ai-gene-review validate command should run strict schema validation."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump({
            "id": "Q456",
            "gene_symbol": "GENE2",
            "description": "Test gene",
            "taxon": {"id": 9606, "label": "Homo sapiens"},
        }, f)
        temp_file = Path(f.name)

    try:
        result = subprocess.run(
            [
                "uv",
                "run",
                "ai-gene-review",
                "validate",
                "--no-references",
                str(temp_file),
            ],
            capture_output=True,
            text=True,
        )
        output = result.stdout + result.stderr
        assert result.returncode != 0
        assert "not of type 'string'" in output
    finally:
        temp_file.unlink()


def test_cli_validate_rejects_cached_pmid_title_mismatch():
    """Reference.id should enable title identity checks for the references list."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump({
            "id": "Q789",
            "gene_symbol": "GENE3",
            "description": "Test gene",
            "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
            "references": [
                {
                    "id": "PMID:10021351",
                    "title": "This is not the cached publication title",
                }
            ],
        }, f)
        temp_file = Path(f.name)

    try:
        result = subprocess.run(
            [
                "uv",
                "run",
                "ai-gene-review",
                "validate",
                str(temp_file),
            ],
            capture_output=True,
            text=True,
        )
        output = result.stdout + result.stderr
        assert result.returncode != 0
        assert "Title mismatch for PMID:10021351" in output
    finally:
        temp_file.unlink()


def test_cli_subprocess_warning_only_result_is_non_blocking():
    """Warning-only external validator output should not make the report invalid."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Reference validation",
        ["bash", "-c", "printf '  [WARN] Could not fetch reference\\n'; exit 1"],
        "ReferenceValidator",
        "linkml_reference_validator",
        Path.cwd(),
    )

    assert report.is_valid
    assert report.warning_count == 1
    assert report.error_count == 0


def test_cli_subprocess_error_result_is_blocking():
    """Error external validator output should make the report invalid."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Reference validation",
        ["bash", "-c", "printf '  [ERROR] Title mismatch\\n'; exit 1"],
        "ReferenceValidator",
        "linkml_reference_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1


def test_cli_subprocess_error_output_with_zero_exit_is_reported():
    """Error-like output should be surfaced even if the subprocess exits successfully."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Reference validation",
        ["bash", "-c", "printf '  [ERROR] Title mismatch\\n'; exit 0"],
        "ReferenceValidator",
        "linkml_reference_validator",
        Path.cwd(),
    )

    assert report.is_valid
    assert report.warning_count == 1
    assert "error-like output" in report.issues[0].message


def test_cli_term_validator_wrong_go_label_blocks():
    """A GO label mismatch blocks unless the label is known to be current.

    linkml-term-validator 0.4.5 reports every label mismatch as ``⚠️  WARN:`` and
    exits non-zero. The policy declared in ``conf/oak_config.yaml`` makes a label
    mismatch an error, so a wrong GO label invalidates the report (#8825).
    """
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n' "
            "'❌ Validation failed with 1 issue(s):' "
            "\"  ⚠️  WARN: Label mismatch for 'GO:0140597': expected 'a', got 'b'\"; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1


def test_cli_term_validator_declared_current_go_label_is_advisory():
    """A GO label listed in term_label_aliases is release lag: it warns only.

    GO:0008883's alias is declared in ``conf/oak_config.yaml`` because the label
    is newer than the ontology snapshot, so a mismatch on it must not block.
    """
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n' "
            "'❌ Validation failed with 1 issue(s):' "
            "\"  ⚠️  WARN: Label mismatch for 'GO:0008883': expected 'glutamyl-tRNA "
            "reductase activity', got 'glutamyl-tRNA reductase (NADP+) activity'\"; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert report.is_valid
    assert report.warning_count == 1
    assert report.error_count == 0


def test_cli_term_validator_enum_error_is_blocking():
    """linkml-term-validator ``❌ ERROR:`` lines (emoji format) must block."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n' "
            "'❌ file - 1 issue(s):' "
            "'  ❌ ERROR: Value GO:0033178 not in dynamic enum "
            "GOCellularLocationEnum'; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1


def test_cli_term_validator_error_with_warning_still_blocks():
    """A real ``❌ ERROR:`` must block even when a ``⚠️  WARN:`` line is also present."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n' "
            "'  ❌ ERROR: Term GO:9999999 not found in ontology' "
            "'  ⚠️  WARN: Label mismatch for GO:1'; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1


# ---------------------------------------------------------------------------
# Best-practices validation (Python API)
# ---------------------------------------------------------------------------

def test_validate_valid_file():
    """Test best-practices validation of a valid gene review file."""
    yaml_file = Path("tests/input/CFAP300-ai-review.yaml")

    if yaml_file.exists():
        report = validate_gene_review(yaml_file)
        assert report.is_valid, (
            f"Valid file should pass validation, but got errors: {report.issues}"
        )
        assert report.error_count == 0


def test_validate_nonexistent_file():
    """Test validation of a non-existent file."""
    report = validate_gene_review("nonexistent.yaml")
    assert not report.is_valid
    assert any("not found" in issue.message.lower() for issue in report.issues)


def test_validate_multiple_files():
    """Test batch validation of multiple files."""
    test_files = []

    for i in range(2):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
            yaml.dump({
                "id": f"Q{i}",
                "gene_symbol": f"GENE{i}",
                "description": f"Test gene {i}",
                "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
            }, f)
            test_files.append(Path(f.name))

    try:
        batch_report = validate_multiple_files(test_files)
        assert len(batch_report.reports) == 2
        assert batch_report.valid_files == 2
    finally:
        for f in test_files:
            f.unlink()


def test_validation_summary():
    """Test the validation summary function."""
    from ai_gene_review.validation import BatchValidationReport, ValidationReport

    batch = BatchValidationReport()

    batch.reports.append(ValidationReport(file_path=Path("file1.yaml"), is_valid=True))
    batch.reports.append(ValidationReport(file_path=Path("file3.yaml"), is_valid=True))

    invalid_report = ValidationReport(file_path=Path("file2.yaml"), is_valid=False)
    invalid_report.add_issue(
        ValidationSeverity.ERROR,
        "Missing required field: gene_symbol",
        path="gene_symbol",
    )
    batch.reports.append(invalid_report)

    summary = batch.summary()

    assert "3" in summary
    assert "Valid: 2" in summary
    assert "Invalid: 1" in summary


@pytest.mark.parametrize(
    "gene_data,should_be_valid",
    [
        # Valid minimal structure
        (
            {
                "id": "Q123",
                "gene_symbol": "GENE1",
                "description": "Test gene",
                "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
            },
            True,
        ),
        # Valid with references
        (
            {
                "id": "Q789",
                "gene_symbol": "GENE3",
                "description": "Test gene",
                "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
                "references": [{"id": "PMID:12345", "title": "Test paper"}],
            },
            True,
        ),
    ],
)
def test_various_gene_review_structures(gene_data, should_be_valid):
    """Test best-practices validation of various gene review structures."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".yaml", delete=False) as f:
        yaml.dump(gene_data, f)
        temp_file = Path(f.name)

    try:
        report = validate_gene_review(temp_file, check_best_practices=False)
        if should_be_valid:
            assert report.is_valid, f"Should be valid but got errors: {report.issues}"
        else:
            assert not report.is_valid, "Should be invalid but passed validation"
    finally:
        temp_file.unlink()


def test_cli_term_validator_taxon_label_mismatch_is_blocking():
    """An NCBITaxon label mismatch on the bound taxon slot must block.

    The advisory label policy exists for GOA/GO release lag, which does not apply
    to NCBITaxon labels; a wrong taxon label (e.g. a UniProt species code written
    as the label) is a data error.
    """
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n' "
            "'❌ rbcL-ai-review.yaml - 1 issue(s):' "
            "\"  ⚠️  WARN: Label mismatch for 'NCBITaxon:3055': expected "
            "'Chlamydomonas reinhardtii', got 'CHLRE'\"; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1
    assert "NCBITaxon:3055" in report.issues[0].message


def test_cli_term_validator_go_label_lag_stays_advisory_beside_taxon_error():
    """Declared GO label lag stays a warning even when a taxon label mismatch blocks."""
    report = ValidationReport(file_path=Path("test.yaml"), is_valid=True)

    _run_validation_command(
        report,
        "Term validation",
        [
            "bash",
            "-c",
            "printf '%s\\n%s\\n%s\\n' "
            "'❌ x-ai-review.yaml - 2 issue(s):' "
            "\"  ⚠️  WARN: Label mismatch for 'NCBITaxon:9606': expected 'Homo sapiens', got 'HUMAN'\" "
            "\"  ⚠️  WARN: Label mismatch for 'GO:0008883': expected 'a', "
            "got 'glutamyl-tRNA reductase (NADP+) activity'\"; exit 1",
        ],
        "TermValidator",
        "linkml_term_validator",
        Path.cwd(),
    )

    assert not report.is_valid
    assert report.error_count == 1
    assert report.warning_count == 1
