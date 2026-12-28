"""The linkml-reference-validator 0.9 grace baseline downgrades listed failures only, and only shrinks.

The reference validator plugin runs for real against a fixture publications cache.
"""

from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

pytest.importorskip("linkml_reference_validator")

from linkml.validator import Validator
from linkml_reference_validator.models import ReferenceValidationConfig
from linkml_reference_validator.plugins.reference_validation_plugin import (
    ReferenceValidationPlugin,
)

from ai_gene_review.validation import lrv_upgrade_baseline
from ai_gene_review.validation.local_source_text import quote_digest
from ai_gene_review.validation.lrv_upgrade_baseline import (
    BASELINE_PATH,
    Cause,
    classify,
    install_lrv_upgrade_baseline,
    read_baseline_file,
    uninstall_lrv_upgrade_baseline,
    write_baseline,
)
from ai_gene_review.validation.supporting_text import build_supporting_text_validator
from ai_gene_review.validation.validation_report import ValidationReport, ValidationSeverity
from ai_gene_review.validation.validator import validate_reference_finding_supporting_text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = PROJECT_ROOT / "src/ai_gene_review/schema/gene_review.yaml"
REF = "PMID:1"
BODY = (
    "The full text says the protein binds DNA in the nucleus. "
    "Table 1 PP3420sensor histidine kinase3.38 Regulatory. "
    "They identified Sac132 (Table 1) and degradation of TRAP1.31,72 Next, "
    "they compared Cas7.6f and dPld3.1 extracts at EC50=2.4."
)
TRUNCATED = "the protein binds DNA in the nucl"
OTHER_TRUNCATED = "the protein bin"
QUOTE_PATH = "existing_annotations[0].review.supported_by[0].supporting_text"
FINDING_PATH = "references[0].findings[0].supporting_text"


@pytest.fixture
def pubs(tmp_path: Path) -> Path:
    """A cache holding one full-text record."""
    d = tmp_path / "publications"
    d.mkdir()
    (d / "PMID_1.md").write_text(
        "---\npmid: '1'\ntitle: Fixture paper\njournal: Fixture\nyear: '2026'\n"
        "full_text_available: true\ncontent_type: full_text_xml\n---\n\n"
        f"# Fixture paper\n\n## Content\n\n{BODY}\n"
    )
    return d


def _baseline(tmp_path: Path, *keys: tuple) -> Path:
    """A baseline file listing *keys* as ``(path, quote, cause)``."""
    path = tmp_path / "baseline.yaml"
    entries = [
        {"file": "genes/x/X/X-ai-review.yaml", "path": p, "reference_id": REF, "cause": c.value,
         "digest": quote_digest(REF, q)}
        for p, q, c in keys
    ]
    write_baseline(entries, path, "2026-12-02", "2026-12-30", len(entries))
    return path


@pytest.fixture
def installed():
    """Install the baseline grading for one test; yields the installer."""
    yield install_lrv_upgrade_baseline
    uninstall_lrv_upgrade_baseline()
    lrv_upgrade_baseline.load_baseline.cache_clear()


def _review(quote: str) -> dict:
    return {
        "id": "P00918",
        "gene_symbol": "CA2",
        "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        "references": [{"id": REF}],
        "existing_annotations": [{
            "term": {"id": "GO:0005634", "label": "nucleus"},
            "evidence_type": "IDA",
            "original_reference_id": REF,
            "review": {"summary": "s", "action": "ACCEPT",
                       "supported_by": [{"reference_id": REF, "supporting_text": quote}]},
        }],
    }


def _severities(doc: dict, pubs: Path) -> list:
    config = ReferenceValidationConfig(cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True)
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    report = validator.validate(doc, target_class="GeneReview")
    return [(r.severity.value, r.message) for r in report.results if r.instantiates == QUOTE_PATH]


def test_unlisted_truncated_quote_is_an_error(pubs, tmp_path, installed):
    installed(_baseline(tmp_path))
    assert [s for s, _ in _severities(_review(TRUNCATED), pubs)] == ["ERROR"]


def test_listed_failure_is_a_warning_naming_its_cause(pubs, tmp_path, installed):
    installed(_baseline(tmp_path, (QUOTE_PATH, TRUNCATED, Cause.TRUNCATED_QUOTE)))
    [(severity, message)] = _severities(_review(TRUNCATED), pubs)
    assert severity == "WARN"
    assert "truncated_quote" in message and "baseline.yaml" in message


@pytest.mark.parametrize(
    "path,quote",
    [
        (QUOTE_PATH, OTHER_TRUNCATED),  # another quote at the listed path
        ("existing_annotations[1].review.supported_by[0].supporting_text", TRUNCATED),
    ],
)
def test_listing_does_not_cover_a_different_quote_or_place(pubs, tmp_path, installed, path, quote):
    installed(_baseline(tmp_path, (path, quote, Cause.TRUNCATED_QUOTE)))
    assert [s for s, _ in _severities(_review(TRUNCATED), pubs)] == ["ERROR"]


def test_findings_validator_honours_the_baseline(pubs, tmp_path, monkeypatch):
    """The repo's own findings check downgrades the same listed entry."""
    doc = {"references": [{"id": REF, "findings": [{"statement": "s", "supporting_text": TRUNCATED}]}]}
    build_supporting_text_validator.cache_clear()

    def issues() -> list:
        report = ValidationReport(file_path=Path("x"), is_valid=True)
        validate_reference_finding_supporting_text(doc, report, pubs)
        return [i.severity for i in report.issues if i.path == FINDING_PATH]

    assert issues() == [ValidationSeverity.ERROR]
    listed = _baseline(tmp_path, (FINDING_PATH, TRUNCATED, Cause.TRUNCATED_QUOTE))
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", listed)
    assert issues() == [ValidationSeverity.WARNING]
    build_supporting_text_validator.cache_clear()
    lrv_upgrade_baseline.load_baseline.cache_clear()


@pytest.mark.parametrize(
    "message,cause",
    [
        ("Text part occurs only inside longer words: 'the protein binds DNA in the nucl'. A match must", Cause.TRUNCATED_QUOTE),
        ("Text part occurs only inside longer words: 'sensor histidine kinase'. A match must", Cause.WELDED_TABLE),
        ("Text part occurs only inside longer words: 'identified Sac1'. A match must", Cause.WELDED_CITATION),
        ("Text part occurs only inside longer words: 'degradation of TRAP1'. A match must", Cause.WELDED_CITATION),
        ("Text part occurs only inside longer words: 'compared Cas7'. A match must", Cause.TRUNCATED_QUOTE),
        ("Text part occurs only inside longer words: 'and dPld3'. A match must", Cause.TRUNCATED_QUOTE),
        ("Text part occurs only inside longer words: 'at EC50=2.'. A match must", Cause.TRUNCATED_QUOTE),
        ("Text part not found as substring: 'invented'", Cause.NOT_FOUND),
        ("Title mismatch for PMID:1: expected 'x' but got 'y'", Cause.NOT_FOUND),
    ],
)
def test_classify(pubs, message, cause):
    assert classify(message, REF, pubs) == cause


def test_init_refuses_an_existing_baseline(tmp_path, monkeypatch):
    existing = _baseline(tmp_path)
    before = existing.read_text()
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", existing)
    result = CliRunner().invoke(lrv_upgrade_baseline.app, ["init"])
    assert result.exit_code == 2
    assert existing.read_text() == before


def test_deleting_the_baseline_does_not_reenable_init(tmp_path, monkeypatch):
    path = _baseline(tmp_path)
    path.unlink()
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", path)
    result = CliRunner().invoke(lrv_upgrade_baseline.app, ["init"])
    assert result.exit_code == 2
    assert not path.exists()


def test_check_shrink_checks_keys_after_pruning(tmp_path, monkeypatch):
    original = _baseline(tmp_path, (QUOTE_PATH, TRUNCATED, Cause.TRUNCATED_QUOTE))
    previous = original.rename(tmp_path / "previous.yaml")
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", original)

    def check():
        return CliRunner().invoke(lrv_upgrade_baseline.app, ["check-shrink", str(previous)])

    _baseline(tmp_path)
    assert check().exit_code == 0
    _baseline(tmp_path, (QUOTE_PATH, OTHER_TRUNCATED, Cause.TRUNCATED_QUOTE))
    result = check()
    assert result.exit_code == 1
    assert QUOTE_PATH in result.output


def test_committed_baseline_only_shrinks_and_has_a_deadline():
    """The file exists, never exceeds its initial size, and names a target date."""
    assert BASELINE_PATH.exists(), "conf/lrv_upgrade_baseline.yaml should exist"
    stored = read_baseline_file()
    assert len(stored["entries"]) <= stored["initial_count"]
    assert {e["cause"] for e in stored["entries"]} <= {c.value for c in Cause}
    assert stored["initial_count"] == 560
    assert stored["added"] == "2026-12-02"
    assert stored["empty_by"] == "2026-12-30"
    keys = [(e["path"], e["digest"]) for e in stored["entries"]]
    assert len(keys) == len(set(keys))
    text = BASELINE_PATH.read_text()
    assert f"Added {stored['added']}; target: empty by {stored['empty_by']}." in text
    assert yaml.safe_load(text)["entries"] == stored["entries"]


@pytest.mark.parametrize("listed,severity", [
    (False, ValidationSeverity.ERROR),
    (True, ValidationSeverity.WARNING),
])
def test_prediction_evidence_honours_the_baseline(pubs, tmp_path, monkeypatch, listed, severity):
    from ai_gene_review.validation.prediction_evidence import validate_prediction_evidence

    review = tmp_path / "fixture-predictions-review.yaml"
    review.write_text(yaml.safe_dump({
        "references": [{"id": REF, "title": "Fixture paper"}],
        "predictions": [{"review": {
            "assessment": "COR", "confidence_score": 2,
            "supported_by": [{"reference_id": REF, "supporting_text": TRUNCATED}],
        }}],
    }))
    path = "predictions[0].review.supported_by[0]"
    keys = [(f"{path}.supporting_text", TRUNCATED, Cause.TRUNCATED_QUOTE)] if listed else []
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", _baseline(tmp_path, *keys))
    report = validate_prediction_evidence(review, pubs.parent)
    assert [(issue.path, issue.severity) for issue in report.issues] == [(path, severity)]


def test_incoming_quote_check_honours_the_baseline(tmp_path, monkeypatch):
    """A listed quote citing a changed source is marked baselined, an unlisted one is not."""
    from ai_gene_review.validation.incoming_quote_dependencies import _baseline_marked
    from ai_gene_review.validation.quote_check import Outcome, Quote, QuoteResult

    quote = Quote(QUOTE_PATH, REF, TRUNCATED)
    failed = QuoteResult(quote, Outcome.NOT_FOUND, "not found")
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", _baseline(tmp_path))
    assert not _baseline_marked(quote, failed, "x.yaml", {}, {}).baselined
    listed = _baseline(tmp_path, (QUOTE_PATH, TRUNCATED, Cause.TRUNCATED_QUOTE))
    monkeypatch.setattr(lrv_upgrade_baseline, "BASELINE_PATH", listed)
    lrv_upgrade_baseline.load_baseline.cache_clear()
    assert _baseline_marked(quote, failed, "x.yaml", {}, {}).baselined
    lrv_upgrade_baseline.load_baseline.cache_clear()
