"""A ``full_text_request`` on a ``supported_by`` quote selects a severity; it never skips the check.

The request replaced the ``full_text_unavailable`` boolean (issue #3125, mechmaker #122).
These tests run the real reference validator plugin against a fixture publications cache.
"""

from pathlib import Path
from types import SimpleNamespace
import subprocess

import pytest
import yaml

pytest.importorskip("linkml_reference_validator")

from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_reference_validator.models import ReferenceValidationConfig
from linkml_reference_validator.plugins.reference_validation_plugin import (
    ReferenceValidationPlugin,
)

from ai_gene_review.validation.full_text_request import (
    Grade,
    install_full_text_request_grading,
    iter_requests,
    quote_missing,
    scan_files,
    uninstall_full_text_request_grading,
)
from ai_gene_review.validation.supporting_text import build_supporting_text_validator

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = PROJECT_ROOT / "src/ai_gene_review/schema/gene_review.yaml"
ABSTRACT = "PMID:1"  # cached abstract-only
FULL = "PMID:2"  # cached with full text
IN_ABSTRACT = "The abstract says the protein localises to the nucleus."
IN_FULL_TEXT = "The full text says the protein binds DNA."
INVENTED = "This invented sentence phosphorylates the zebrafish hindbrain."
EXCERPT = "existing_annotations[0].review.supported_by[0].supporting_text"


def _record(pmid: str, title: str, full_text: bool, body: str) -> str:
    return (
        f"---\npmid: '{pmid}'\ntitle: {title}\njournal: Fixture\nyear: '2026'\n"
        f"full_text_available: {str(full_text).lower()}\n"
        f"content_type: {'full_text_xml' if full_text else 'abstract_only'}\n---\n\n"
        f"# {title}\n\n## Abstract\n\n{body}\n"
    )


@pytest.fixture
def pubs(tmp_path: Path) -> Path:
    """A cache with one abstract-only record and one full-text record."""
    d = tmp_path / "publications"
    d.mkdir()
    (d / "PMID_1.md").write_text(_record("1", "Abstract paper", False, IN_ABSTRACT))
    (d / "PMID_2.md").write_text(_record("2", "Full paper", True, IN_FULL_TEXT))
    return d


@pytest.fixture
def grading():
    """Install the request grading for one test."""
    install_full_text_request_grading()
    yield
    uninstall_full_text_request_grading()


REQUEST = {"reason": "VERIFY_SNIPPET_IN_CONTEXT", "note": "Methods", "status": "OPEN"}


def _review(reference_id: str, quote: str, requested: bool) -> dict:
    entry: dict[str, object] = {"reference_id": reference_id, "supporting_text": quote}
    if requested:
        entry["full_text_request"] = dict(REQUEST)
    return {
        "id": "P00918",
        "gene_symbol": "CA2",
        "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        "references": [{"id": reference_id}],
        "existing_annotations": [{
            "term": {"id": "GO:0005634", "label": "nucleus"},
            "evidence_type": "IDA",
            "original_reference_id": reference_id,
            "review": {"summary": "s", "action": "ACCEPT", "supported_by": [entry]},
        }],
    }


def _results(doc: dict, pubs: Path, signed_excerpts_dir: Path | None = None) -> list:
    """(severity, message) for each plugin result at the fixture's quote."""
    config = ReferenceValidationConfig(
        cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True,
        signed_excerpts_dir=signed_excerpts_dir,
    )
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    report = validator.validate(doc, target_class="GeneReview")
    return [(r.severity.value, r.message) for r in report.results if r.instantiates == EXCERPT]


def _schema_errors(doc: dict) -> list:
    doc["references"][0]["title"] = "Abstract paper"
    validator = Validator(schema=str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])
    return [r.message for r in validator.validate(doc, target_class="GeneReview").results]


@pytest.mark.parametrize(
    "reference_id,quote,requested,expected",
    [
        # abstract-only cache: a request does not excuse a miss; a match in the abstract is
        # clean, and the request stays open (only full text shows the quote in context)
        (ABSTRACT, INVENTED, True, ["ERROR"]),
        (ABSTRACT, IN_ABSTRACT, True, []),
        # without a request nothing changes: a miss is an error
        (ABSTRACT, INVENTED, False, ["ERROR"]),
        # full-text cache: a verified quote resolves the request (a cache refresh creates
        # this case without anyone editing the review) ...
        (FULL, IN_FULL_TEXT, True, ["INFO"]),
        # ... but a quote the full text does not contain is an error
        (FULL, INVENTED, True, ["ERROR"]),
        (FULL, IN_FULL_TEXT, False, []),
        # an insubstantial quote is not excused by a request
        (ABSTRACT, "[An editorial assertion, with no quoted passage]", True, ["ERROR"]),
        (FULL, "[An editorial assertion, with no quoted passage]", True, ["ERROR"]),
    ],
)
def test_request_never_excuses_a_quote(pubs, grading, reference_id, quote, requested, expected):
    assert [s for s, _ in _results(_review(reference_id, quote, requested), pubs)] == expected


def test_resolved_request_says_it_can_be_removed(pubs, grading):
    messages = [m for _, m in _results(_review(FULL, IN_FULL_TEXT, True), pubs)]
    assert len(messages) == 1
    assert "resolved" in messages[0] and "cached full text" in messages[0]
    assert "can be removed" in messages[0]


@pytest.mark.parametrize(
    "request_value,valid",
    [
        (REQUEST, True),
        ({"reason": "CHECK_FIGURES_TABLES"}, True),
        ({"reason": "FIND_SUPPORT", "claims_to_check": ["a claim", "another claim"]}, True),
        ({"reason": "FIND_SUPPORT", "claims_to_check": [{"not": "a string"}]}, False),
        ({"reason": "FIND_SUPPORT", "requested_by": "an-agent", "status": "UNOBTAINABLE"}, True),
        ({"reason": "VERIFY_SNIPPET_IN_CONTEXT", "status": "RESOLVED"}, False),  # never stored
        ({"reason": "PLEASE"}, False),
        ({"note": "no reason"}, False),
    ],
)
def test_request_shape(request_value, valid):
    doc = _review(ABSTRACT, IN_ABSTRACT, False)
    doc["existing_annotations"][0]["review"]["supported_by"][0]["full_text_request"] = request_value
    assert (not _schema_errors(doc)) is valid


def test_retired_flag_is_rejected():
    doc = _review(ABSTRACT, IN_ABSTRACT, False)
    doc["existing_annotations"][0]["review"]["supported_by"][0]["full_text_unavailable"] = True
    assert _schema_errors(doc)


#: A passage of PMID:1's full text that the repository may not redistribute: it is
#: absent from the abstract-only cache and recorded only as a signed excerpt.
IN_SIGNED_EXCERPT = "Only the full text says the protein forms nuclear speckles."


@pytest.fixture
def signed(tmp_path: Path) -> Path:
    """A signed-excerpts directory holding one excerpt of PMID:1's full text."""
    d = tmp_path / "signed_excerpts"
    d.mkdir()
    (d / "PMID_1.yaml").write_text(yaml.safe_dump({
        "reference_id": ABSTRACT,
        "title": "Abstract paper",
        "excerpts": [{"text": IN_SIGNED_EXCERPT}],
    }))
    return d


def test_signed_excerpt_resolves_a_request(pubs, grading, signed):
    results = _results(_review(ABSTRACT, IN_SIGNED_EXCERPT, True), pubs, signed)
    assert [s for s, _ in results] == ["INFO"]
    assert "signed excerpt" in results[0][1]


def test_signed_excerpt_verifies_an_unrequested_quote(pubs, grading, signed):
    assert _results(_review(ABSTRACT, IN_SIGNED_EXCERPT, False), pubs, signed) == []


def test_signed_excerpt_does_not_excuse_an_invented_quote(pubs, grading, signed):
    assert [s for s, _ in _results(_review(ABSTRACT, INVENTED, False), pubs, signed)] == ["ERROR"]


@pytest.mark.parametrize(
    "result,missing",
    [
        (SimpleNamespace(is_valid=True, unavailable=False, match_result=None), False),
        (SimpleNamespace(is_valid=False, unavailable=True, match_result=None), True),
        (SimpleNamespace(is_valid=False, unavailable=False, match_result=SimpleNamespace(found=False)), True),
        # an insubstantial quote: rejected before any match is attempted
        (SimpleNamespace(is_valid=False, unavailable=False, match_result=None), False),
        # found, but invalid for another reason (a title mismatch)
        (SimpleNamespace(is_valid=False, unavailable=False, match_result=SimpleNamespace(found=True)), False),
    ],
)
def test_quote_missing(result, missing):
    assert quote_missing(result) is missing


def test_scan_grades_match_the_plugin(pubs, signed, tmp_path):
    files = []
    for name, (ref, quote) in {
        "a": (ABSTRACT, INVENTED), "b": (ABSTRACT, IN_ABSTRACT),
        "c": (FULL, IN_FULL_TEXT), "d": (FULL, INVENTED),
    }.items():
        f = tmp_path / f"{name}.yaml"
        f.write_text(yaml.safe_dump(_review(ref, quote, True)))
        files.append(f)
    build_supporting_text_validator.cache_clear()
    quotes = scan_files(files, pubs)
    build_supporting_text_validator.cache_clear()
    assert [q.grade for q in quotes] == [
        Grade.UNVERIFIABLE, Grade.IN_ABSTRACT, Grade.RESOLVED, Grade.WRONG_QUOTE,
    ]
    assert {q.request["reason"] for q in quotes} == {"VERIFY_SNIPPET_IN_CONTEXT"}


def test_request_outside_supported_by_is_not_graded(pubs, grading):
    """Findings have their own stricter rule and do not carry requests."""
    doc = _review(ABSTRACT, IN_ABSTRACT, False)
    doc["references"][0]["findings"] = [{"statement": "s", "supporting_text": INVENTED}]
    config = ReferenceValidationConfig(cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True)
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    severities = {r.severity.value for r in validator.validate(doc, target_class="GeneReview").results
                  if "findings" in (r.instantiates or "")}
    assert "WARN" not in severities


@pytest.mark.parametrize(
    "reference_id,quote,exit_code,tag",
    [
        # an invented quote on a full-text record, requested
        (FULL, INVENTED, 1, "[ERROR]"),
        (ABSTRACT, INVENTED, 1, "[ERROR]"),
        # a quote that verifies passes; its resolved request is only a notice
        (ABSTRACT, IN_ABSTRACT, 0, "All validations passed"),
    ],
)
def test_wrapper_checks_requested_quotes_without_rewriting(
    pubs, tmp_path, no_network_subprocess_env, reference_id, quote, exit_code, tag
):
    review = tmp_path / "review" / "review.yaml"
    review.parent.mkdir()
    review.write_text(yaml.safe_dump(_review(reference_id, quote, True)))
    before = review.read_bytes()
    env, network_attempt = no_network_subprocess_env
    env.update(UV_NO_SYNC="1", UV_OFFLINE="1", PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run(
        [
            str(PROJECT_ROOT / "scripts/run_reference_validator.sh"), "validate", "data", str(review),
            "--schema", str(SCHEMA), "--target-class", "GeneReview", "--cache-dir", str(pubs),
            "--config", str(PROJECT_ROOT / "conf/reference_validator_config.yaml"),
        ],
        text=True, capture_output=True, env=env, timeout=120,
    )
    assert not network_attempt.exists(), r.stdout + r.stderr
    assert r.returncode == exit_code, r.stdout + r.stderr
    assert tag in r.stdout
    # validated in place: no stripped temporary copy was written beside it
    assert review.read_bytes() == before
    assert sorted(p.name for p in review.parent.iterdir()) == ["review.yaml"]


def test_scan_paths_equal_plugin_paths(pubs, grading):
    """``just full-text-requests`` reports the path the plugin reports."""
    doc = _review(FULL, INVENTED, True)
    flagged = {"reference_id": FULL, "supporting_text": INVENTED, "full_text_request": dict(REQUEST)}
    doc["existing_annotations"][0]["review"]["supported_by"].insert(0, {
        "reference_id": ABSTRACT, "supporting_text": IN_ABSTRACT})
    doc["core_functions"] = [{"description": "d", "supported_by": [dict(flagged)]}]
    config = ReferenceValidationConfig(cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True)
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    plugin_paths = {
        r.instantiates.removesuffix(".supporting_text")
        for r in validator.validate(doc, target_class="GeneReview").results
        if r.severity.value == "ERROR"
    }
    scan_paths = {p for p, _ in iter_requests(doc)}
    assert scan_paths == {"existing_annotations[0].review.supported_by[1]", "core_functions[0].supported_by[0]"}
    assert plugin_paths == scan_paths


@pytest.mark.parametrize("reason", ["FIND_SUPPORT", "CHECK_FIGURES_TABLES"])
def test_cached_full_text_does_not_resolve_other_reasons(pubs, grading, reason):
    """Finding the quote in cached full text says nothing about a table or missing support."""
    doc = _review(FULL, IN_FULL_TEXT, True)
    doc["existing_annotations"][0]["review"]["supported_by"][0]["full_text_request"]["reason"] = reason
    assert _results(doc, pubs) == []


@pytest.mark.parametrize("reason", ["FIND_SUPPORT", "CHECK_FIGURES_TABLES"])
def test_signed_excerpt_resolves_other_reasons_even_when_in_abstract(pubs, grading, tmp_path, reason):
    """A signed excerpt resolves any request, though the validator matched the abstract first."""
    signed = tmp_path / "signed_abstract"
    signed.mkdir()
    (signed / "PMID_1.yaml").write_text(yaml.safe_dump({"reference_id": ABSTRACT, "excerpts": [{"text": IN_ABSTRACT}]}))
    doc = _review(ABSTRACT, IN_ABSTRACT, True)
    doc["existing_annotations"][0]["review"]["supported_by"][0]["full_text_request"]["reason"] = reason
    results = _results(doc, pubs, signed)
    assert [s for s, _ in results] == ["INFO"] and "signed excerpt" in results[0][1]
