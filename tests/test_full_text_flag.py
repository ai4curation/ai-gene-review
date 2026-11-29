"""``full_text_unavailable`` on a ``supported_by`` quote selects a severity; it never skips the check.

Issue #3125: the reference validator wrapper deleted every flagged quote before validation,
so an invented quote on a reference whose cache holds full text passed silently. These tests
run the real reference validator plugin against a fixture publications cache.
"""

from pathlib import Path
from types import SimpleNamespace
import subprocess

import pytest
import yaml

pytest.importorskip("linkml_reference_validator")

from linkml.validator import Validator
from linkml_reference_validator.models import ReferenceValidationConfig
from linkml_reference_validator.plugins.reference_validation_plugin import (
    ReferenceValidationPlugin,
)

from ai_gene_review.validation.full_text_flag import (
    Grade,
    install_full_text_flag_grading,
    quote_missing,
    scan_files,
    uninstall_full_text_flag_grading,
    write_allowlist,
    load_allowlist,
)
from ai_gene_review.validation.local_source_text import quote_digest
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
def grading(tmp_path: Path):
    """Install the grading with an empty allowlist; yields a re-installer for another list."""
    def install(allowlist: Path = tmp_path / "no-allowlist.yaml") -> None:
        uninstall_full_text_flag_grading()
        install_full_text_flag_grading(allowlist)

    install()
    yield install
    uninstall_full_text_flag_grading()


def _review(reference_id: str, quote: str, flagged: bool) -> dict:
    entry: dict[str, object] = {"reference_id": reference_id, "supporting_text": quote}
    if flagged:
        entry["full_text_unavailable"] = True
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


def _results(doc: dict, pubs: Path) -> list:
    """(severity, message) for each plugin result at the fixture's quote."""
    config = ReferenceValidationConfig(
        cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True
    )
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    report = validator.validate(doc, target_class="GeneReview")
    return [(r.severity.value, r.message) for r in report.results if r.instantiates == EXCERPT]


@pytest.mark.parametrize(
    "reference_id,quote,flagged,expected",
    [
        # abstract-only cache: a flagged miss is a warning, a flagged match is clean
        (ABSTRACT, INVENTED, True, ["WARN"]),
        (ABSTRACT, IN_ABSTRACT, True, []),
        # without the flag nothing changes: a miss is an error
        (ABSTRACT, INVENTED, False, ["ERROR"]),
        # full-text cache: the flag itself is an error, matching quote or not
        (FULL, IN_FULL_TEXT, True, ["ERROR"]),
        (FULL, INVENTED, True, ["ERROR", "ERROR"]),
        (FULL, IN_FULL_TEXT, False, []),
        # an insubstantial quote is not excused by the flag
        (ABSTRACT, "[An editorial assertion, with no quoted passage]", True, ["ERROR"]),
    ],
)
def test_flag_selects_severity(pubs, grading, reference_id, quote, flagged, expected):
    assert [s for s, _ in _results(_review(reference_id, quote, flagged), pubs)] == expected


def test_flag_on_full_text_record_names_the_problem(pubs, grading):
    messages = [m for _, m in _results(_review(FULL, IN_FULL_TEXT, True), pubs)]
    assert len(messages) == 1
    assert "holds full text" in messages[0] and "flag must be removed" in messages[0]


def test_allowlisted_errors_are_warnings(pubs, grading, tmp_path):
    allowlist = tmp_path / "allowlist.yaml"
    allowlist.write_text(yaml.safe_dump({"entries": [{"digest": quote_digest(FULL, INVENTED)}]}))
    grading(allowlist)
    results = _results(_review(FULL, INVENTED, True), pubs)
    assert [s for s, _ in results] == ["WARN", "WARN"]
    assert all("known, listed in" in m for _, m in results)
    # the allowlist names one quote; another quote on the same record still errors
    assert [s for s, _ in _results(_review(FULL, IN_FULL_TEXT, True), pubs)] == ["ERROR"]


def test_flag_outside_supported_by_is_not_graded(pubs, grading):
    """Findings have their own stricter rule (``validate_reference_finding_supporting_text``)."""
    doc = _review(ABSTRACT, IN_ABSTRACT, False)
    doc["references"][0]["findings"] = [
        {"statement": "s", "supporting_text": INVENTED, "full_text_unavailable": True}
    ]
    config = ReferenceValidationConfig(cache_dir=pubs, fetch_full_text=False, trust_cached_entries=True)
    validator = Validator(schema=str(SCHEMA), validation_plugins=[ReferenceValidationPlugin(config=config)])
    severities = {r.severity.value for r in validator.validate(doc, target_class="GeneReview").results
                  if "findings" in (r.instantiates or "")}
    assert "WARN" not in severities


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


def test_scan_grades_match_the_plugin(pubs, tmp_path):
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
        Grade.UNVERIFIABLE, Grade.VERIFIED, Grade.FLAG_CONTRADICTED, Grade.WRONG_QUOTE,
    ]
    allowlist = tmp_path / "allowlist.yaml"
    write_allowlist(quotes, allowlist)
    assert load_allowlist(allowlist) == {quotes[2].digest, quotes[3].digest}


def test_committed_allowlist_lists_only_error_grades():
    loaded = yaml.safe_load((PROJECT_ROOT / "conf/full_text_flag_allowlist.yaml").read_text())
    assert {e["grade"] for e in loaded["entries"]} <= {g.value for g in (Grade.FLAG_CONTRADICTED, Grade.WRONG_QUOTE)}
    assert len({e["digest"] for e in loaded["entries"]}) == len(loaded["entries"])


@pytest.mark.parametrize(
    "reference_id,quote,exit_code,tag",
    [
        # the issue's reproduction: an invented quote on a full-text record, flagged
        (FULL, INVENTED, 1, "[ERROR]"),
        (ABSTRACT, INVENTED, 0, "[WARN]"),
    ],
)
def test_wrapper_checks_flagged_quotes_without_rewriting(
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
