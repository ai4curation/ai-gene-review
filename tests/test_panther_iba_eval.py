"""Tests for the PAINT snapshot evaluation of reviewed IBA rows (panther_iba_eval)."""

from __future__ import annotations

import gzip
import os
import subprocess
from pathlib import Path

import pytest
import yaml
from typer.testing import CliRunner

from ai_gene_review.analysis.panther_iba_eval import (
    Snapshot,
    evaluate,
    load_feedback,
    load_leaf_state,
    load_reviewed_rows,
    review_first_dates,
)
from ai_gene_review.cli import app

OLD = Snapshot("19.0", "2025-10-01")
NEW = Snapshot("19.0", "2026-08-28")


def gaf_line(acc: str, term: str, ptn: str, qualifier: str = "enables") -> str:
    return "\t".join(
        [
            "UniProtKB",
            acc,
            acc,
            qualifier,
            term,
            "GO_REF:0000033",
            "IBA",
            f"PANTHER:{ptn}|UniProtKB:P00001",
            "F",
        ]
    )


def write_gaf(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as handle:
        handle.write("!gaf-version: 2.2\n" + "\n".join(lines) + "\n")


ROWS = [
    # (term, action, old ptn, new state)
    ("GO:0000001", "ACCEPT", "PTN000000001", "kept"),
    ("GO:0000002", "ACCEPT", "PTN000000001", "moved"),
    ("GO:0000003", "REMOVE", "PTN000000002", "removed"),
    ("GO:0000004", "MARK_AS_OVER_ANNOTATED", "PTN000000003", "negated"),
    ("GO:0000005", "REMOVE", "PTN000000004", "retired"),
    ("GO:0000006", "REMOVE", "PTN000000005", "removed"),
    ("GO:0000007", "REMOVE", "PTN000000006", "gone from PAINT, term live"),
]
# What GO says about the terms absent from the whole new GAF.
OBSOLETE = {"GO:0000005": True, "GO:0000007": False}.get


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A tiny repository: one gene review, one family review, one mirrored issue, two GAFs."""
    gene = tmp_path / "genes" / "human" / "GENE1"
    gene.mkdir(parents=True)
    anns = []
    for term, action, _, _ in ROWS:
        review: dict = {"action": action}
        if term == "GO:0000006":
            review["source_defects"] = [{"resource": "PANTHER"}]
        anns.append({"term": {"id": term}, "evidence_type": "IBA", "review": review})
    anns.append(
        {
            "term": {"id": "GO:0000009"},
            "evidence_type": "IDA",
            "review": {"action": "ACCEPT"},
        }
    )
    (gene / "GENE1-ai-review.yaml").write_text(
        yaml.safe_dump({"id": "Q00001", "existing_annotations": anns})
    )
    # The corpus GOA labels are the offline obsoletion signal the CLI reads.
    (gene / "GENE1-goa.tsv").write_text(
        "GENE PRODUCT ID\tGO TERM\tGO NAME\n"
        "Q00001\tGO:0000005\tobsolete old thing\n"
        "Q00001\tGO:0000007\tlive thing\n"
    )

    fam = tmp_path / "interpro" / "panther" / "PTHR1"
    fam.mkdir(parents=True)
    (fam / "PTHR1-review.yaml").write_text(
        yaml.safe_dump(
            {
                "node_assessments": [
                    {
                        "node_id": "PANTHER:PTN000000003",
                        "proposed_action": {"paint_action": "ADD_IRD"},
                    }
                ]
            }
        )
    )
    issue = tmp_path / "issues" / "go-annotation" / "6642"
    issue.mkdir(parents=True)
    (issue / "source.yaml").write_text(
        yaml.safe_dump(
            {
                "title": "PAINT issue: PTN000000002 is wrong",
                "author": "cmungall",
                "body": "",
            }
        )
    )
    other = tmp_path / "issues" / "go-annotation" / "6000"
    other.mkdir(parents=True)
    (other / "source.yaml").write_text(
        yaml.safe_dump(
            {
                "title": "PAINT issue: PTN000000001",
                "author": "someone",
                "body": "unrelated",
            }
        )
    )

    old_lines = [gaf_line("Q00001", term, ptn) for term, _, ptn, _ in ROWS]
    new_lines = [
        gaf_line("Q00001", "GO:0000001", "PTN000000001"),
        gaf_line("Q00001", "GO:0000002", "PTN000000099"),
        gaf_line("Q00001", "GO:0000004", "PTN000000003", "NOT|enables"),
        gaf_line(
            "Q99999", "GO:0000003", "PTN000000002"
        ),  # term still in PAINT, not for Q00001
        gaf_line("Q99999", "GO:0000006", "PTN000000005"),
    ]
    cache = tmp_path / ".cache" / "panther"
    write_gaf(OLD.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", old_lines)
    write_gaf(NEW.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", new_lines)

    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.org",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.org",
        "GIT_COMMITTER_DATE": "2026-01-02T00:00:00",
        "GIT_AUTHOR_DATE": "2026-01-02T00:00:00",
    }
    for cmd in (
        ["git", "init", "-q"],
        ["git", "add", "genes"],
        ["git", "commit", "-q", "-m", "x"],
    ):
        subprocess.run(cmd, cwd=tmp_path, check=True, env=env)
    return tmp_path


def run_eval(repo: Path) -> dict:
    rows = load_reviewed_rows(repo)
    accessions = {r.accession for r in rows}
    cache = repo / ".cache" / "panther"
    old = load_leaf_state(
        OLD.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", accessions
    )
    new = load_leaf_state(
        NEW.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", accessions
    )
    report = evaluate(
        rows,
        old,
        new,
        load_feedback(repo),
        review_first_dates(repo),
        NEW.date,
        OBSOLETE,
    )
    report["_rows"] = rows
    return report


def test_outcomes_and_dependence(repo: Path) -> None:
    report = run_eval(repo)
    by_term = {r.term: r for r in report["_rows"]}
    assert len(by_term) == 7  # the IDA row is not an IBA row
    assert {t: r.outcome for t, r in by_term.items()} == {
        "GO:0000001": "KEPT",
        "GO:0000002": "KEPT_MOVED",
        "GO:0000003": "REMOVED",
        "GO:0000004": "NEGATED",
        "GO:0000005": "TERM_OBSOLETE",
        "GO:0000006": "REMOVED",
        # Absent from the whole new GAF but live in GO: PAINT dropped it everywhere.
        "GO:0000007": "REMOVED",
    }
    assert by_term["GO:0000003"].dependent_reasons == ["issue:6642"]
    assert by_term["GO:0000004"].dependent_reasons == ["paint_action"]
    assert by_term["GO:0000006"].dependent_reasons == ["source_defect"]
    # An issue that neither cites this project nor was filed for it is not our feedback.
    assert by_term["GO:0000001"].dependent_reasons == []
    assert report["feedback"]["aigr_paint_issues"] == ["6642"]
    assert all(r.reviewed_on == "2026-01-02" for r in report["_rows"])


def test_strata(repo: Path) -> None:
    strata = run_eval(repo)["strata"]
    everything = strata["all"]["by_action"]
    assert everything["REMOVE"] == {
        "scored": 3,
        "dropped": 3,
        "drop_events": 3,
        "drop_rate": 1.0,
        "excluded": {"TERM_OBSOLETE": 1},
        "rate_difference_vs_accept": 1.0,
        "relative_risk_vs_accept": None,  # no ACCEPT row was dropped
    }
    assert everything["ACCEPT"]["scored"] == 2
    assert strata["all"]["recall"]["flagged"] == 4
    # Of the flagged rows only GO:0000007 (no feedback named it) is independent.
    assert strata["independent"]["by_action"]["REMOVE"]["scored"] == 1
    assert "MARK_AS_OVER_ANNOTATED" not in strata["independent"]["by_action"]
    assert strata["reviewed_before_new"] == strata["all"]


@pytest.mark.parametrize("new_date,expected", [("2026-08-28", 6), ("2026-01-02", 0)])
def test_timing_filter(repo: Path, new_date: str, expected: int) -> None:
    rows = load_reviewed_rows(repo)
    cache = repo / ".cache" / "panther"
    accessions = {r.accession for r in rows}
    old = load_leaf_state(
        OLD.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", accessions
    )
    new = load_leaf_state(
        NEW.cache_dir(cache) / "gene_association.paint_uniprot.gaf.gz", accessions
    )
    report = evaluate(
        rows,
        old,
        new,
        load_feedback(repo),
        review_first_dates(repo),
        new_date,
        OBSOLETE,
    )
    assert report["strata"]["reviewed_before_new"]["scored_rows"] == expected


def test_cli_writes_reports(repo: Path) -> None:
    result = CliRunner().invoke(
        app,
        [
            "panther-iba-eval",
            "19.0/2025-10-01",
            "19.0/2026-08-28",
            "--output-dir",
            str(repo),
            "--no-ontology",
        ],
    )
    assert result.exit_code == 0, result.output
    stem = repo / "reports" / "panther-iba-eval-19.0-2025-10-01-to-19.0-2026-08-28"
    report = yaml.safe_load(Path(f"{stem}.yaml").read_text())
    assert report["old"] == "19.0/2025-10-01"
    # Without the GO snapshot, GO:0000005 is obsolete by its GOA label, and GO:0000007
    # cannot be resolved, so it is excluded rather than scored as REMOVED.
    assert report["strata"]["all"]["by_action"]["REMOVE"]["excluded"] == {
        "TERM_OBSOLETE": 1,
        "TERM_GONE_UNRESOLVED": 1,
    }
    assert len(report["flagged_rows_dropped_by_paint"]) == 3
    assert report["notes"]
    md = Path(f"{stem}.md").read_text()
    assert "| REMOVE |" in md
    # No ACCEPT row was dropped, so the table falls back to the rate difference.
    assert "RR n/a, +100.00 pts vs ACCEPT" in md


@pytest.mark.parametrize(
    "old,new",
    [
        ("2025-10-01", "19.0/2026-08-28"),  # not RELEASE/DATE
        ("19.0/2026-08-28", "19.0/2025-10-01"),  # reversed
    ],
)
def test_cli_rejects_bad_snapshots(repo: Path, old: str, new: str) -> None:
    result = CliRunner().invoke(
        app, ["panther-iba-eval", old, new, "--output-dir", str(repo), "--no-ontology"]
    )
    assert result.exit_code != 0
    assert not (repo / "reports").exists()


def test_shallow_clone_refused(
    repo: Path, tmp_path_factory: pytest.TempPathFactory
) -> None:
    """A shallow clone would give every review the graft-boundary date."""
    clone = tmp_path_factory.mktemp("shallow") / "repo"
    subprocess.run(
        ["git", "clone", "-q", "--depth", "1", f"file://{repo}", str(clone)], check=True
    )
    with pytest.raises(RuntimeError, match="shallow clone"):
        review_first_dates(clone)
