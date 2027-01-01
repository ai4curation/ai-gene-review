"""The reference validator judges only what it can read, and never only warns."""

from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml_reference_validator.models import ReferenceValidationConfig
from linkml_reference_validator.plugins.reference_validation_plugin import (
    ReferenceValidationPlugin,
)

from ai_gene_review.validation.full_text_request import (
    install_full_text_request_grading,
    uninstall_full_text_request_grading,
)
from ai_gene_review.validation.local_source_text import PROJECT_ROOT
from ai_gene_review.validation.reference_scope import (
    install_reference_scope,
)

SCHEMA = PROJECT_ROOT / "src/ai_gene_review/schema/gene_review.yaml"
TITLE = "Canonical paper"


@pytest.fixture
def check(tmp_path: Path):
    """Return ``(severity, path)`` for each problem in a review with the given references."""
    pubs = tmp_path / "publications"
    pubs.mkdir()
    (pubs / "PMID_2.md").write_text(
        f"---\nreference_id: PMID:2\ntitle: {TITLE}\ncontent_type: abstract_only\n---\n\n"
        f"# {TITLE}\n\n## Content\n\nThe protein binds zinc.\n"
    )
    (pubs / "url_https___example.org_page.md").write_text(
        "---\nreference_id: url:https://example.org/page\nextractor_version: 1\n"
        "url_source_version: 2\ntitle: A page\ncontent_type: url\n---\n\n"
        "# A page\n\n## Content\n\nZinc is bound here.\n"
    )
    config = yaml.safe_load((PROJECT_ROOT / "conf/reference_validator_config.yaml").read_text())
    config.update(cache_dir=pubs, signed_excerpts_dir=None)
    install_reference_scope()
    validator = Validator(
        schema=str(SCHEMA),
        validation_plugins=[ReferenceValidationPlugin(config=ReferenceValidationConfig(**config))],
    )

    def run(*references: dict) -> list[tuple[str, str]]:
        report = validator.validate({"id": "P1", "references": list(references)}, target_class="GeneReview")
        return [(r.severity.value, r.instantiates or "") for r in report.results]

    return run


def test_scope_survives_full_text_request_grading_being_removed(check):
    """The scope is never uninstalled, so test order cannot leave the validator unguarded."""
    install_full_text_request_grading()
    uninstall_full_text_request_grading()
    assert check({"id": "file:x.md", "title": "Any title"}) == []
    replacement = {"reference_id": "PMID:2", "reason": "DUPLICATE_RECORD"}
    reference = {"id": "PMID:1", "title": TITLE, "reference_review": {"replacement": replacement}}
    assert check(reference) == []


@pytest.mark.parametrize("reference_id", ["GO_REF:0000033", "HPA:ENSG1", "file:x.md", "Reactome:R-HSA-1", "P35510"])
def test_references_it_cannot_read_are_left_alone(check, reference_id):
    assert check({"id": reference_id, "title": "Any title"}) == []


@pytest.mark.parametrize("prefix", ["", "url:"])
def test_web_page_is_read_under_either_spelling(check, prefix):
    """``https://...`` and ``url:https://...`` name the same page and get the same check."""
    page = f"{prefix}https://example.org/page"
    assert check({"id": page, "title": "A page"}) == []
    assert check({"id": page, "title": "Another page"}) == [("ERROR", "references[0].title")]
    quoted = {"id": page, "title": "A page", "findings": [{"supporting_text": "not on the page"}]}
    assert ("ERROR", "references[0].findings[0].supporting_text") in check(quoted)


def test_wrong_title_is_an_error(check):
    assert check({"id": "PMID:2", "title": TITLE}) == []
    assert check({"id": "PMID:2", "title": "Another paper"}) == [("ERROR", "references[0].title")]


def test_paper_that_cannot_be_fetched_is_an_error(check, monkeypatch):
    """It was only a warning, so a title nobody had compared with anything passed."""
    monkeypatch.setattr(
        "linkml_reference_validator.etl.reference_fetcher.ReferenceFetcher.fetch",
        lambda self, reference_id, **kwargs: None,
    )
    assert check({"id": "PMID:2", "title": TITLE}) == [("ERROR", "references[0].title")]


@pytest.mark.parametrize(
    "title,problems",
    [(TITLE, []), ("Another paper", [("ERROR", "references[0].title")])],
)
def test_deleted_duplicate_is_checked_against_its_replacement(check, title, problems):
    replacement = {"reference_id": "PMID:2", "reason": "DUPLICATE_RECORD"}
    reference = {"id": "PMID:1", "title": title, "reference_review": {"replacement": replacement}}
    assert check(reference) == problems
