"""Exercise refresh with real LTV and a local ontology; no network or mocks."""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.tools.ontology_cache_coverage import DocumentKind
from ai_gene_review.tools.ontology_cache_refresh import (
    make_candidate,
    refresh,
    write_report,
)


@pytest.fixture
def corpus(tmp_path: Path):
    """A tiny ontology and LinkML binding, with a deliberately stale label cache."""
    ontology = tmp_path / "test.obo"
    ontology.write_text(
        "format-version: 1.2\nontology: test\n\n"
        "[Term]\nid: TEST:0\nname: root\n\n"
        "[Term]\nid: TEST:1\nname: current label\nis_a: TEST:0 ! root\n\n"
        "[Term]\nid: TEST:2\nname: outside the closure\n"
    )
    config = tmp_path / "oak.yaml"
    config.write_text(
        yaml.safe_dump({"ontology_adapters": {"TEST": f"simpleobo:{ontology}"}})
    )
    schema = tmp_path / "schema.yaml"
    schema.write_text("""id: https://example.org/refresh
name: refresh
imports: [linkml:types]
prefixes:
  linkml: https://w3id.org/linkml/
  TEST: http://purl.obolibrary.org/obo/TEST_
  refresh: https://example.org/refresh/
default_prefix: refresh
classes:
  Record:
    attributes:
      term:
        range: Term
        inlined: true
        bindings:
        - range: TestEnum
          binds_value_of: id
  Term:
    attributes:
      id:
        range: uriorcurie
      label:
        range: string
enums:
  TestEnum:
    reachable_from:
      source_nodes: [TEST:0]
      relationship_types: [rdfs:subClassOf]
      include_self: true
""")
    record = tmp_path / "one-ai-review.yaml"
    record.write_text("term: {id: 'TEST:1', label: current label}\n")
    cache = tmp_path / "cache"
    (cache / "test").mkdir(parents=True)
    (cache / "test/terms.csv").write_text(
        "curie,label,retrieved_at\nTEST:1,stale label,2020-01-01\n"
    )
    (cache / "unrelated.txt").write_text("preserve this other cache\n")
    return dict(
        grouped={DocumentKind(schema, "Record"): [record]},
        root=tmp_path,
        cache_dir=cache,
        output_dir=tmp_path / "report",
        oak_config=config,
        attempts=1,
        timeout=30.0,
    )


def snapshot(folder: Path) -> dict[str, bytes]:
    """Read all retained bytes to detect any change on unsuccessful refreshes."""
    return {
        p.relative_to(folder).as_posix(): p.read_bytes()
        for p in folder.rglob("*")
        if p.is_file()
    }


@pytest.fixture
def taxonomy_corpus(corpus):
    """Real local taxonomy alongside an ordinary fully materialized enum."""
    root = corpus["root"]
    ontology = root / "test.obo"
    ontology.write_text(
        ontology.read_text() + "\n"
        "[Term]\nid: NCBITaxon:1\nname: root\n\n"
        "[Term]\nid: NCBITaxon:2\nname: submitted taxon\nis_a: NCBITaxon:1 ! root\n\n"
        "[Term]\nid: NCBITaxon:3\nname: unused taxon\nis_a: NCBITaxon:1 ! root\n"
    )
    config = yaml.safe_load(corpus["oak_config"].read_text())
    config["ontology_adapters"]["NCBITaxon"] = f"simpleobo:{ontology}"
    corpus["oak_config"].write_text(yaml.safe_dump(config))
    schema = next(iter(corpus["grouped"])).schema
    data = yaml.safe_load(schema.read_text())
    data["prefixes"]["NCBITaxon"] = "http://purl.obolibrary.org/obo/NCBITaxon_"
    data["classes"]["Record"]["attributes"]["taxon"] = {
        "range": "Term",
        "inlined": True,
        "bindings": [{"range": "NCBITaxonEnum", "binds_value_of": "id"}],
    }
    data["enums"]["NCBITaxonEnum"] = {
        "reachable_from": {
            "source_nodes": ["NCBITaxon:1"],
            "relationship_types": ["rdfs:subClassOf"],
            "include_self": True,
            "is_direct": False,
        }
    }
    schema.write_text(yaml.safe_dump(data))
    record = root / "one-ai-review.yaml"
    record.write_text(
        record.read_text() + "taxon: {id: 'NCBITaxon:2', label: submitted taxon}\n"
    )
    return corpus


def test_taxonomy_refresh_is_progressive_but_other_enums_are_complete(taxonomy_corpus):
    report = refresh(**taxonomy_corpus, apply=True)
    assert report["ready"]
    enums = taxonomy_corpus["cache_dir"] / "enums"
    taxon = next(enums.glob("ncbitaxonenum_*.csv"))
    assert taxon.read_text().splitlines() == ["curie", "NCBITaxon:2"]
    assert not taxon.with_suffix(".csv.complete").exists()
    other = next(enums.glob("testenum_*.csv"))
    assert other.with_suffix(".csv.complete").exists()
    # A retained positive outside the submitted corpus survives, but is not
    # counted as rechecked and must not carry a stale complete marker forward.
    taxon.write_text(taxon.read_text() + "NCBITaxon:3\n")
    taxon.with_suffix(".csv.complete").write_text("complete\n")
    taxonomy_corpus["output_dir"] = taxonomy_corpus["root"] / "second"
    report = refresh(**taxonomy_corpus, apply=True)
    assert report["ready"] and report["offline"]["complete"]
    assert taxon.read_text().splitlines() == ["curie", "NCBITaxon:2", "NCBITaxon:3"]
    assert not taxon.with_suffix(".csv.complete").exists()
    row = next(e for e in report["changes"]["enums"] if "ncbitaxonenum" in e["file"])
    assert row["refresh_mode"] == "progressive"
    assert row["rechecked"] == 1 and row["retained_unchecked"] == 1
    assert row["complete"] is False
    assert not report["changes"]["incomplete_enums"]
    summary = (taxonomy_corpus["output_dir"] / "summary.md").read_text()
    assert "1 rechecked; 1 retained without rechecking" in summary


def test_progressive_taxonomy_rejects_generated_complete_marker(taxonomy_corpus):
    from ai_gene_review.tools.ontology_refresh_validation import progressive_cache_files

    assert refresh(**taxonomy_corpus)["ready"]
    fresh = taxonomy_corpus["output_dir"] / "fresh-cache"
    taxon = next((fresh / "enums").glob("ncbitaxonenum_*.csv"))
    taxon.with_suffix(".csv.complete").write_text("complete\n")
    files = progressive_cache_files(
        [next(iter(taxonomy_corpus["grouped"])).schema], fresh
    )
    with pytest.raises(ValueError, match="Unexpected complete marker"):
        make_candidate(
            taxonomy_corpus["cache_dir"],
            fresh,
            taxonomy_corpus["root"] / "bad-candidate",
            files,
        )


def test_changed_taxonomy_definition_fails_closed(taxonomy_corpus):
    schema = next(iter(taxonomy_corpus["grouped"])).schema
    data = yaml.safe_load(schema.read_text())
    data["enums"]["NCBITaxonEnum"]["reachable_from"]["traverse_up"] = True
    schema.write_text(yaml.safe_dump(data))
    before = snapshot(taxonomy_corpus["cache_dir"])
    report = refresh(**taxonomy_corpus, apply=True)
    assert not report["ready"] and not report["applied"]
    assert "Unsupported NCBITaxonEnum" in str(report["failures"])
    assert snapshot(taxonomy_corpus["cache_dir"]) == before


@pytest.mark.parametrize("variant", ["renamed", "additional", "multiple_roots"])
def test_noncanonical_taxonomy_root_fails_during_prepare(taxonomy_corpus, variant):
    """A renamed or additional root enum must never start taxonomy expansion."""
    schema = next(iter(taxonomy_corpus["grouped"])).schema
    data = yaml.safe_load(schema.read_text())
    enum_name = "OtherTaxonomyEnum"
    definition = data["enums"]["NCBITaxonEnum"]
    if variant == "renamed":
        del data["enums"]["NCBITaxonEnum"]
    if variant == "multiple_roots":
        definition = {"reachable_from": dict(definition["reachable_from"])}
        definition["reachable_from"]["source_nodes"] = ["NCBITaxon:1", "TEST:0"]
    data["enums"][enum_name] = definition
    data["classes"]["Record"]["attributes"]["taxon"]["bindings"][0]["range"] = enum_name
    schema.write_text(yaml.safe_dump(data))

    before = snapshot(taxonomy_corpus["cache_dir"])
    report = refresh(**taxonomy_corpus, apply=True)

    assert report["status"] == "failed"
    assert not report["ready"] and not report["applied"]
    assert report["progress"]["batches_completed"] == 0
    assert report["failures"][0]["phase"] == "prepare"
    assert enum_name in report["failures"][0]["reason"]
    assert "NCBITaxon:1" in report["failures"][0]["reason"]
    assert not list((taxonomy_corpus["output_dir"] / "fresh-cache").rglob("*.csv"))
    assert snapshot(taxonomy_corpus["cache_dir"]) == before


def test_taxonomy_multifile_batch_does_not_hide_a_missing_label(taxonomy_corpus):
    kind = next(iter(taxonomy_corpus["grouped"]))
    missing = taxonomy_corpus["root"] / "two-ai-review.yaml"
    missing.write_text("taxon: {id: 'NCBITaxon:999', label: absent}\n")
    taxonomy_corpus["grouped"][kind].append(missing)
    report = refresh(**taxonomy_corpus)
    assert not report["ready"]
    assert report["online"]["files_checked"] == 2
    assert "NCBITaxon:999" in str(report["online"])


def test_taxonomy_refresh_does_not_trust_retained_positive(taxonomy_corpus):
    assert refresh(**taxonomy_corpus, apply=True)["ready"]
    before = snapshot(taxonomy_corpus["cache_dir"])
    ontology = taxonomy_corpus["root"] / "test.obo"
    ontology.write_text(
        ontology.read_text().replace(
            "name: submitted taxon\nis_a: NCBITaxon:1 ! root", "name: submitted taxon"
        )
    )
    taxonomy_corpus["output_dir"] = taxonomy_corpus["root"] / "invalid"
    report = refresh(**taxonomy_corpus, apply=True)
    assert not report["ready"] and not report["applied"]
    assert any(
        "NCBITaxon:2" in str(f) and "not in dynamic enum" in str(f)
        for f in report["online"]["other_findings"]
    )
    assert snapshot(taxonomy_corpus["cache_dir"]) == before


def test_refresh_rechecks_stale_labels_and_verifies_membership(corpus):
    before = snapshot(corpus["cache_dir"])
    report = refresh(**corpus)
    assert report["ready"] is True
    assert report["offline"]["covered"] is True
    assert report["offline"]["complete"] is True
    assert snapshot(corpus["cache_dir"]) == before  # preview is read-only
    assert report["changes"]["labels_changed"] == [
        {"curie": "TEST:1", "before": "stale label", "after": "current label"}
    ]
    assert report["changes"]["enum_memberships_added"] == 2  # root + used member
    assert report["provenance"]["local_sources"][0]["sha256"]
    candidate = corpus["output_dir"] / "candidate-cache"
    assert "stale label" not in (candidate / "test/terms.csv").read_text()
    assert len(list(candidate.rglob("*.complete"))) == 1
    fresh_files = [
        p for p in (corpus["output_dir"] / "fresh-cache").rglob("*") if p.is_file()
    ]
    assert {p.suffix for p in fresh_files} <= {".csv", ".complete", ".lock"}
    assert any(p.name == "terms.csv" for p in fresh_files)
    assert not any(p.suffix == ".tsv" for p in fresh_files)


def test_apply_preserves_unrelated_files_and_avoids_timestamp_only_churn(corpus):
    first = refresh(**corpus, apply=True)
    assert first["applied"] is True
    cache = corpus["cache_dir"]
    assert (cache / "unrelated.txt").read_text() == "preserve this other cache\n"
    before = snapshot(cache)
    corpus["output_dir"] = corpus["root"] / "second-report"
    second = refresh(**corpus, apply=True)
    assert second["ready"] is True
    assert second["changed_files"] == []
    assert snapshot(cache) == before


def test_refresh_does_not_reuse_stale_positive_membership(corpus):
    assert refresh(**corpus, apply=True)["ready"]
    before = snapshot(corpus["cache_dir"])
    ontology = corpus["root"] / "test.obo"
    ontology.write_text(ontology.read_text().replace("is_a: TEST:0 ! root\n", ""))
    corpus["output_dir"] = corpus["root"] / "changed-ontology"
    report = refresh(**corpus, apply=True)
    assert not report["ready"]
    assert any(
        "TEST:1" in str(finding) and "not in dynamic enum" in str(finding)
        for finding in report["offline"]["other_findings"]
    )
    assert report["changes"]["enum_memberships_removed"] == 1
    assert snapshot(corpus["cache_dir"]) == before


def test_full_refresh_replaces_old_marker_with_fresh_completion(corpus):
    assert refresh(**corpus, apply=True)["ready"]
    enum = next((corpus["cache_dir"] / "enums").glob("*.csv"))
    enum.with_suffix(".csv.complete").touch()
    corpus["output_dir"] = corpus["root"] / "second-report"
    assert refresh(**corpus, apply=True)["ready"]
    assert enum.with_suffix(".csv.complete").read_text(encoding="utf-8") == "complete\n"


@pytest.mark.parametrize(
    "content",
    [
        "term: {id: 'TEST:2', label: outside the closure}\n",
        "term: {id: 'TEST:1', label: [\n",
    ],
)
def test_invalid_or_unreadable_input_never_replaces_retained_cache(corpus, content):
    record = next(iter(corpus["grouped"].values()))[0]
    record.write_text(content)
    before = snapshot(corpus["cache_dir"])
    report = refresh(**corpus, apply=True)
    assert report["ready"] is False
    assert report["applied"] is False
    assert snapshot(corpus["cache_dir"]) == before
    assert (corpus["output_dir"] / "report.yaml").exists()


def test_timeout_retains_cache_and_records_failure(corpus):
    corpus["timeout"] = 0.000001
    before = snapshot(corpus["cache_dir"])
    report = refresh(**corpus, apply=True)
    assert not report["ready"]
    assert report["failures"][0]["reason"] == "timeout"
    assert snapshot(corpus["cache_dir"]) == before
    summary = (corpus["output_dir"] / "summary.md").read_text(encoding="utf-8")
    assert "offline: not run" in summary
    assert "online: incomplete; files checked: 0/1" in summary


def test_empty_input_cannot_produce_a_successful_refresh(corpus):
    corpus["grouped"] = {}
    with pytest.raises(ValueError, match="No review files"):
        refresh(**corpus, apply=True)


def test_output_may_not_overlap_retained_cache(corpus):
    corpus["output_dir"] = corpus["cache_dir"] / "report"
    with pytest.raises(ValueError, match="overlap"):
        refresh(**corpus, apply=True)


def test_refresh_materializes_members_not_mentioned_in_the_corpus(corpus):
    ontology = corpus["root"] / "test.obo"
    with ontology.open("a", encoding="utf-8") as stream:
        for number in range(3, 53):
            stream.write(
                f"\n[Term]\nid: TEST:{number}\nname: unused {number}\nis_a: TEST:0 ! root\n"
            )
    report = refresh(**corpus)
    assert report["ready"]
    enum = next((corpus["output_dir"] / "candidate-cache/enums").glob("*.csv"))
    assert "TEST:52" in enum.read_text(encoding="utf-8")
    assert len(enum.read_text(encoding="utf-8").splitlines()) == 53
    assert enum.with_suffix(".csv.complete").is_file()


def test_membership_removal_requires_explicit_budget(corpus):
    assert refresh(**corpus, apply=True)["ready"]
    enum = next((corpus["cache_dir"] / "enums").glob("*.csv"))
    enum.write_text(enum.read_text(encoding="utf-8") + "TEST:2\n", encoding="utf-8")
    before = snapshot(corpus["cache_dir"])
    corpus["output_dir"] = corpus["root"] / "guarded"
    report = refresh(**corpus, apply=True)
    assert not report["ready"]
    assert report["changes"]["enum_memberships_removed"] == 1
    assert snapshot(corpus["cache_dir"]) == before
    assert "removed: **1**" in (corpus["output_dir"] / "summary.md").read_text(
        encoding="utf-8"
    )
    corpus["output_dir"] = corpus["root"] / "allowed"
    assert refresh(**corpus, apply=True, max_enum_removals=1)["applied"]
    assert "TEST:2" not in enum.read_text(encoding="utf-8")
    assert enum.with_suffix(".csv.complete").is_file()


def test_candidate_failure_still_writes_durable_report(corpus):
    (corpus["cache_dir"] / "test/terms.csv").write_text(
        "curie,wrong_header\nTEST:1,old\n", encoding="utf-8"
    )
    before = snapshot(corpus["cache_dir"])
    report = refresh(**corpus, apply=True)
    assert not report["ready"] and not report["applied"]
    assert any("Cache format changed" in f["reason"] for f in report["failures"])
    assert (corpus["output_dir"] / "report.yaml").is_file()
    assert "Cache format changed" in (corpus["output_dir"] / "summary.md").read_text(
        encoding="utf-8"
    )
    assert snapshot(corpus["cache_dir"]) == before


def test_total_runtime_budget_leaves_checkpoint_and_retains_cache(corpus):
    before = snapshot(corpus["cache_dir"])
    report = refresh(**corpus, apply=True, max_runtime=0.000001)
    assert not report["ready"] and not report["applied"]
    assert any("runtime budget" in f["reason"] for f in report["failures"])
    saved = yaml.safe_load(
        (corpus["output_dir"] / "report.yaml").read_text(encoding="utf-8")
    )
    assert saved["progress"]["batches_planned"] == 2
    assert saved["progress"]["batches_completed"] == 0
    assert snapshot(corpus["cache_dir"]) == before


def test_summary_keeps_label_changes_and_advisories(corpus):
    report = refresh(**corpus)
    assert report["ready"]
    summary = (corpus["output_dir"] / "summary.md").read_text(encoding="utf-8")
    for text in [
        "TEST:1",
        "stale label",
        "current label",
        "Advisory label mismatches",
        "Memberships added",
    ]:
        assert text in summary


def test_utf8_refresh_under_ascii_locale(corpus):
    import os
    import subprocess
    import sys

    ontology = corpus["root"] / "test.obo"
    ontology.write_text(
        ontology.read_text(encoding="utf-8").replace("current label", "caf\u00e9"),
        encoding="utf-8",
    )
    record = next(iter(corpus["grouped"].values()))[0]
    record.write_text("term: {id: 'TEST:1', label: caf\u00e9}\n", encoding="utf-8")
    program = """
import sys
from pathlib import Path
from ai_gene_review.tools.ontology_cache_coverage import DocumentKind
from ai_gene_review.tools.ontology_cache_refresh import refresh
root = Path(sys.argv[1])
r = refresh({DocumentKind(root/'schema.yaml', 'Record'): [root/'one-ai-review.yaml']},
    root=root, cache_dir=root/'cache', output_dir=root/'report', oak_config=root/'oak.yaml', attempts=1)
assert r['ready'], r['failures']
"""
    result = subprocess.run(
        [sys.executable, "-c", program, str(corpus["root"])],
        env={
            **os.environ,
            "LC_ALL": "C",
            "PYTHONUTF8": "0",
            "PYTHONCOERCECLOCALE": "0",
        },
        capture_output=True,
        encoding="utf-8",
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    assert "caf\u00e9" in (corpus["output_dir"] / "summary.md").read_text(
        encoding="utf-8"
    )


@pytest.mark.parametrize(
    "unexpected", ["ontologies/go.tsv", "unknown.json", "enums/orphan.csv.complete"]
)
def test_candidate_rejects_unrecognized_staging_files(corpus, unexpected):
    """Unknown suffixes and orphan markers must not disappear in a CSV-only glob."""
    fresh = corpus["root"] / "fresh"
    unexpected_file = fresh / unexpected
    unexpected_file.parent.mkdir(parents=True)
    unexpected_file.write_text("unexpected\n", encoding="utf-8")
    before = snapshot(corpus["cache_dir"])
    with pytest.raises(ValueError, match="Unexpected LTV output"):
        make_candidate(corpus["cache_dir"], fresh, corpus["root"] / "candidate")
    assert snapshot(corpus["cache_dir"]) == before


@pytest.fixture
def diagnostic_report():
    """Representative serialized report, for testing the real summary writer."""
    return {
        "ready": False,
        "applied": False,
        "status": "finished",
        "changed_files": [],
        "failures": [{"reason": "contains blocking findings"}],
        "progress": {
            "batches_completed": 2,
            "batches_planned": 2,
            "elapsed_seconds": 5.0,
        },
        "provenance": {"input_files": 200, "input_sha256": "a" * 64},
        "changes": {"labels_added": [], "labels_changed": [], "enums": []},
    }


def test_large_summary_is_bounded_without_truncating_report(
    tmp_path, diagnostic_report
):
    """Large relabel events and long Unicode messages must fit a GitHub PR body."""
    changes = diagnostic_report["changes"]
    changes["labels_added"] = [f"TEST:{i}" for i in range(2000)]
    changes["labels_changed"] = [
        {"curie": f"TEST:{i}", "before": "old label", "after": "new label " + "é" * 600}
        for i in range(2000)
    ]
    diagnostic_report["failures"] = [{"reason": "長" * 2000} for _ in range(20)]
    diagnostic_report["provenance"]["source_note"] = "長" * 70000
    diagnostic_report["provenance"]["local_sources"] = [
        {"prefix": f"TEST{i}", "adapter": "長" * 2000, "sha256": "a" * 64}
        for i in range(20)
    ]
    for phase in ("online", "offline"):
        diagnostic_report[phase] = {
            "complete": True,
            "files_checked": 200,
            "blocking_label_mismatches": [
                {"file": f"{phase}-{i}.yaml", "message": "異" * 2000} for i in range(20)
            ],
            "other_findings": [
                {
                    "file": f"{phase}-{i}.yaml",
                    "severity": "ERROR",
                    "message": "異" * 2000,
                }
                for i in range(20)
            ],
        }
    write_report(diagnostic_report, tmp_path)
    summary = (tmp_path / "summary.md").read_text(encoding="utf-8")
    assert len(summary.encode("utf-8")) < 60000  # reserve space for the workflow link
    assert "labels changed: 2000" in summary
    assert "old label" in summary and "new label" in summary
    assert "omitted" in summary and "report.yaml" in summary
    assert summary.count("# Additional text omitted; see report.yaml.") == 5
    assert (
        yaml.safe_load((tmp_path / "report.yaml").read_text(encoding="utf-8"))
        == diagnostic_report
    )


def test_summary_explains_blocking_findings_in_both_phases(tmp_path, diagnostic_report):
    """Preserve actionable file/term examples and phase-specific counts."""
    for phase in ("online", "offline"):
        diagnostic_report[phase] = {
            "blocking_label_mismatches": [
                {
                    "file": f"{phase}-gene.yaml",
                    "message": "NCBITaxon:9606 label changed",
                }
            ],
            "other_findings": [
                {
                    "file": f"{phase}-gene.yaml",
                    "severity": "ERROR",
                    "message": "TEST:1 not in dynamic enum",
                },
                {
                    "file": "warning.yaml",
                    "severity": "WARNING",
                    "message": "nonblocking warning",
                },
            ],
        }
    write_report(diagnostic_report, tmp_path)
    summary = (tmp_path / "summary.md").read_text(encoding="utf-8")
    for phase in ("online", "offline"):
        assert (
            f"{phase}: blocking label mismatches: **1**; validation errors: **1**"
            in summary
        )
        assert f"{phase}-gene.yaml" in summary
    assert "NCBITaxon:9606 label changed" in summary
    assert "TEST:1 not in dynamic enum" in summary


@pytest.mark.parametrize("online_started", [False, True])
def test_summary_marks_unstarted_phases_unmeasured(
    tmp_path, diagnostic_report, online_started
):
    """An absent phase is not a measured zero, including the advisory total."""
    if online_started:
        diagnostic_report["online"] = {
            "complete": False,
            "files_checked": 0,
            "blocking_label_mismatches": [],
            "other_findings": [],
        }
    write_report(diagnostic_report, tmp_path)
    summary = (tmp_path / "summary.md").read_text(encoding="utf-8")
    assert "offline: not run" in summary
    assert "offline: blocking label mismatches: **0**" not in summary
    if online_started:
        assert "online: incomplete; files checked: 0/200" in summary
        assert "Observed findings only" in summary
    else:
        assert "online: not run" in summary
        assert "Advisory label mismatches: not measured" in summary
        assert "Advisory label mismatches: **0**" not in summary


def test_summary_preserves_measured_zero_for_completed_phases(
    tmp_path, diagnostic_report
):
    """Completed checks must still show a genuine zero rather than 'not run'."""
    for phase in ("online", "offline"):
        diagnostic_report[phase] = {
            "complete": True,
            "files_checked": 200,
            "blocking_label_mismatches": [],
            "other_findings": [],
        }
    write_report(diagnostic_report, tmp_path)
    summary = (tmp_path / "summary.md").read_text(encoding="utf-8")
    assert "not run" not in summary
    for phase in ("online", "offline"):
        assert f"{phase}: complete; files checked: 200/200" in summary
        assert (
            f"{phase}: blocking label mismatches: **0**; validation errors: **0**"
            in summary
        )
