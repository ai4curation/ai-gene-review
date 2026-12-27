"""``just full-text-requests`` and the migration from the retired ``full_text_unavailable`` flag."""

from pathlib import Path
from typing import Iterator

import pytest
import yaml
from typer.testing import CliRunner

pytest.importorskip("linkml_reference_validator")

from ai_gene_review.cli import app
from ai_gene_review.tools.full_text_requests import (
    State,
    collect,
    detect_access,
    held_full_texts,
    migrate_text,
    migration_files,
    request_globs,
    requests_for_store,
    request_files,
    sync_signed_excerpts_from,
)
from ai_gene_review.validation.full_text_request import Grade
from ai_gene_review.validation.supporting_text import (
    build_supporting_text_validator,
    clear_publication_caches,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
IN_ABSTRACT = "The abstract says the protein localises to the nucleus."
INVENTED = "This invented sentence phosphorylates the zebrafish hindbrain."


def grade_all(verdict):
    """A grader that grades every flagged quote the same."""
    return lambda reference_id, quote: verdict


FLAGGED = """\
references:
- id: PMID:1
  title: A paper
  full_text_unavailable: true
  findings:
  - statement: s
    supporting_text: the abstract
    full_text_unavailable: false
existing_annotations:
- review:
    supported_by:
    - reference_id: PMID:1
      supporting_text: a quote
      full_text_unavailable: true
    - full_text_unavailable: true
      reference_id: PMID:1
      supporting_text: another quote
    - reference_id: file:human/X/X-notes.md
      supporting_text: a note
      full_text_unavailable: true
"""


@pytest.mark.parametrize(
    "verdict,requests,reason",
    [
        # quote not found, no full text cached: it still needs the full text
        (Grade.UNVERIFIABLE, 2, "VERIFY_SNIPPET_IN_CONTEXT"),
        # full text cached but the quote is not in it: someone must find real support
        (Grade.WRONG_QUOTE, 2, "FIND_SUPPORT"),
        # quote found (abstract, full text, signed excerpt): nothing to request
        (Grade.IN_ABSTRACT, 0, None),
        (Grade.RESOLVED, 0, None),
        # a quote failing for another reason (blank, editorial): the flag said nothing about it
        (None, 0, None),
    ],
)
def test_migrate_text(verdict, requests, reason):
    new, counts = migrate_text(FLAGGED, grade_all(verdict))
    data = yaml.safe_load(new)
    assert "full_text_unavailable:" not in new
    supported = data["existing_annotations"][0]["review"]["supported_by"]
    made = [s["full_text_request"] for s in supported if "full_text_request" in s]
    assert len(made) == requests
    assert {r["reason"] for r in made} == ({reason} if reason else set())
    # references, findings and file: quotes never carry a request
    assert "full_text_request" not in supported[2]
    assert counts["removed"] == 5 - requests
    # the list item that began with the flag still begins with a key
    assert supported[1]["reference_id"] == "PMID:1"


def test_migrate_text_follows_an_alias_once():
    doc = """\
a:
  supported_by:
  - &q
    reference_id: PMID:1
    supporting_text: a quote
    full_text_unavailable: true
b:
  supported_by:
  - *q
"""
    new, counts = migrate_text(doc, grade_all(Grade.UNVERIFIABLE))
    data = yaml.safe_load(new)
    assert data["a"]["supported_by"][0] is data["b"]["supported_by"][0]
    assert data["b"]["supported_by"][0]["full_text_request"]["reason"] == "VERIFY_SNIPPET_IN_CONTEXT"
    assert dict(counts) == {"request:unverifiable": 1}


def test_migrate_text_refuses_a_shape_it_cannot_edit():
    with pytest.raises(ValueError):
        migrate_text("x: {full_text_unavailable: true}\n", grade_all(None))


def test_unchanged_text_is_byte_identical():
    doc = "id: P1\nreferences:\n- id: PMID:1\n  title: 'A: paper'\n"
    assert migrate_text(doc, grade_all(None))[0] == doc


def test_sync_signed_excerpts_reads_the_shared_globs():
    """``just sync-signed-excerpts`` passes no --referenced-in: LRV must read the list from config."""
    from linkml_reference_validator.cli.shared import load_validation_config

    config = load_validation_config(PROJECT_ROOT / "conf/reference_validator_config.yaml", load_custom_sources=False)
    assert config.signed_excerpts_sync.referenced_in == request_globs(PROJECT_ROOT)
    assert "genes/**/*-ai-review.yaml" in config.signed_excerpts_sync.referenced_in


def test_repository_is_migrated():
    """No curated file validated against the schema still uses the retired flag."""
    assert migration_files(PROJECT_ROOT) == []


def _record(pmid: str, full_text: bool, body: str, oa_status: str | None = None) -> str:
    oa = f"oa_status: {oa_status}\n" if oa_status else ""
    return (
        f"---\npmid: '{pmid}'\ntitle: Paper {pmid}\njournal: Fixture\nyear: '2026'\n"
        f"full_text_available: {str(full_text).lower()}\n{oa}---\n\n# Paper {pmid}\n\n## Abstract\n\n{body}\n"
    )


CLAIM = "the protein is nuclear in Fig. 3B"


def _supported(reference_id: str, quote: str, status: str = "OPEN") -> dict:
    return {"reference_id": reference_id, "supporting_text": quote,
            "full_text_request": {"reason": "VERIFY_SNIPPET_IN_CONTEXT", "status": status,
                                  "claims_to_check": [CLAIM]}}


@pytest.fixture
def repo(tmp_path: Path) -> Iterator[Path]:
    """A repository with one review carrying four requests, and its publications cache."""
    (tmp_path / "conf").mkdir()
    (tmp_path / "conf/reference_validator_config.yaml").write_text(yaml.safe_dump(
        {"signed_excerpts_sync": {"referenced_in": ["genes/**/*-ai-review.yaml"]}}
    ))
    pubs = tmp_path / "publications"
    pubs.mkdir()
    (pubs / "PMID_1.md").write_text(_record("1", False, IN_ABSTRACT))
    (pubs / "PMID_2.md").write_text(_record("2", False, IN_ABSTRACT, oa_status="gold"))
    (pubs / "PMID_3.md").write_text(_record("3", True, IN_ABSTRACT))
    review = tmp_path / "genes/human/X/X-ai-review.yaml"
    review.parent.mkdir(parents=True)
    review.write_text(yaml.safe_dump({"core_functions": [{"supported_by": [
        _supported("PMID:1", INVENTED),
        _supported("PMID:2", INVENTED),
        _supported("PMID:3", IN_ABSTRACT),
        _supported("PMID:1", INVENTED, status="UNOBTAINABLE"),
    ]}]}))
    (tmp_path / "genes/human/X/X-notes.md").write_text("no requests here")
    clear_publication_caches()
    build_supporting_text_validator.cache_clear()
    yield tmp_path
    clear_publication_caches()
    build_supporting_text_validator.cache_clear()


def test_collect_places_each_request(repo):
    assert [f.name for f in request_files(repo)] == ["X-ai-review.yaml"]
    rows = collect(repo)
    assert [r.state for r in rows] == [
        State.NEEDS_ACCESS, State.REFETCH, State.RESOLVED, State.UNOBTAINABLE,
    ]
    assert rows[1].availability == "abstract only · gold OA"
    assert rows[2].availability == "full text"
    assert rows[0].path == "core_functions[0].supported_by[0]"
    assert rows[0].claims_to_check == [CLAIM]
    # open requests reach go-claimstore's ingest-requests input with their claims
    assert [e["claims_to_check"] for e in requests_for_store(rows)] == [[CLAIM], [CLAIM]]


@pytest.fixture
def claimstore(tmp_path: Path) -> Path:
    """A go-claimstore clone holding PMID:1 in full, with one signed excerpt of it."""
    clone = tmp_path / "go-claimstore"
    (clone / "signed_excerpts").mkdir(parents=True)
    (clone / "references_cache").mkdir()
    (clone / "references_cache/PMID_1.md").write_text("---\nreference_id: PMID:1\n---\nfull text\n")
    (clone / "signed_excerpts/PMID_1.yaml").write_text(yaml.safe_dump(
        {"reference_id": "PMID:1", "excerpts": [{"text": INVENTED}]}
    ))
    (clone / "signed_excerpts/PMID_99.yaml").write_text(yaml.safe_dump(
        {"reference_id": "PMID:99", "excerpts": [{"text": "uncited"}]}
    ))
    return clone


def test_tier2_syncs_cited_bundles_and_reports_held_full_texts(repo, claimstore):
    assert held_full_texts(collect(repo), claimstore) == ["PMID:1"]
    report = sync_signed_excerpts_from(claimstore, repo)
    assert report.added == ["PMID_1.yaml"]
    assert sorted(p.name for p in (repo / "signed_excerpts").iterdir()) == ["PMID_1.yaml"]
    # the synced signed excerpt is the requested quote, so that request is now resolved
    assert collect(repo)[0].state == State.RESOLVED


def test_access_detection_without_a_clone_or_gh(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path))  # no gh
    monkeypatch.setenv("ZOTERO_DIR", str(tmp_path / "no-zotero"))
    access = detect_access(tmp_path / "missing")
    assert access.clone is None and access.can_push is None and access.full_text_source is None
    assert "no local clone" in access.read_skip_reason()
    assert access.write_skip_reason(deposit=True) == "needs the tier 2 clone"


def test_cli_reports_every_tier(repo, claimstore, tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))  # no gh: push access unknown
    report = tmp_path / "requests.yaml"
    result = CliRunner().invoke(app, [
        "full-text-requests", "run", "--root", str(repo), "--no-fetch",
        "--claimstore", str(claimstore), "--report", str(report), "-v",
    ])
    assert result.exit_code == 0, result.output
    assert "Tier 1 (anyone): OA re-fetch skipped: --no-fetch" in result.output
    assert "Tier 2 (go-claimstore read): signed excerpts added 1" in result.output
    assert "held in full text: 1 PMID:1" in result.output
    assert "Tier 3 (go-claimstore write): skipped: cannot check push access" in result.output
    assert f"claim to check: {CLAIM}" in result.output
    rows = yaml.safe_load(report.read_text())
    # the first request is resolved by the signed excerpt that tier 2 synced
    assert [r["state"] for r in rows] == ["resolved", "refetch", "resolved", "unobtainable"]
    assert rows[0]["claims_to_check"] == [CLAIM]


@pytest.mark.parametrize(
    "reason,expected",
    [
        # cached public full text resolves only a request to read the quote in context ...
        ("VERIFY_SNIPPET_IN_CONTEXT", State.RESOLVED),
        # ... a cached full text also holds the abstract, so finding the quote there says
        # nothing about a table or about support the abstract lacked
        ("FIND_SUPPORT", State.READ),
        ("CHECK_FIGURES_TABLES", State.READ),
    ],
)
def test_cached_full_text_resolves_only_verify(repo, reason, expected):
    review = repo / "genes/human/X/X-ai-review.yaml"
    item = _supported("PMID:3", IN_ABSTRACT)
    item["full_text_request"]["reason"] = reason
    review.write_text(yaml.safe_dump({"core_functions": [{"supported_by": [item]}]}))
    assert [r.state for r in collect(repo)] == [expected]


@pytest.mark.parametrize("reason", ["VERIFY_SNIPPET_IN_CONTEXT", "FIND_SUPPORT", "CHECK_FIGURES_TABLES"])
def test_signed_excerpt_resolves_any_request(repo, reason):
    """A quote that is exactly a signed excerpt resolves the request, even when the abstract also has it."""
    signed = repo / "signed_excerpts"
    signed.mkdir()
    (signed / "PMID_1.yaml").write_text(yaml.safe_dump({"reference_id": "PMID:1", "excerpts": [{"text": IN_ABSTRACT}]}))
    review = repo / "genes/human/X/X-ai-review.yaml"
    item = _supported("PMID:1", IN_ABSTRACT)
    item["full_text_request"]["reason"] = reason
    review.write_text(yaml.safe_dump({"core_functions": [{"supported_by": [item]}]}))
    assert [r.state for r in collect(repo)] == [State.RESOLVED]
