"""The RADICAL_SAM synthesis script, run on a small synthetic repository.

Whether the committed ``data/synthesis.yaml`` is current is checked with
``rsam_synthesis.py --check``, not here: it goes stale whenever a review improves.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "projects" / "RADICAL_SAM" / "rsam_synthesis.py"


def _load():
    spec = importlib.util.spec_from_file_location("rsam_synthesis", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(term: str, action: str, evidence: str = "IEA") -> dict:
    return {
        "term": {"id": term, "label": term},
        "evidence_type": evidence,
        "review": {"action": action},
    }


@pytest.fixture
def synthesis(tmp_path, monkeypatch) -> dict:
    """build() over one reviewed gene, one pending gene and one Phase 3 gene."""
    mod = _load()
    data = tmp_path / "projects" / "RADICAL_SAM" / "data"
    data.mkdir(parents=True)
    page = tmp_path / "projects" / "RADICAL_SAM.md"
    page.write_text("---\ngenes: [done, todo, absent]\nspecies: [ORG]\n---\n")
    exception = {"term": "GO:0046872", "actions": ["ACCEPT"], "reason": "Zn"}
    (data / "phase3_scope.yaml").write_text("genes: [ORG/older]\n")
    (data / "rule_exceptions.yaml").write_text(
        yaml.safe_dump({"exceptions": [{**exception, "gene": f"ORG/{g}"} for g in ("done", "unused")]})
    )
    reviews = {
        "done": [
            _row("GO:1904047", "NEW"),
            _row("GO:0046872", "ACCEPT"),
            _row("GO:0051536", "ACCEPT"),
            _row("GO:0005515", "REMOVE", "IPI"),
            _row("GO:0000001", "REMOVE"),
        ],
        "todo": [_row("GO:0003824", "PENDING")],
        "older": [_row("GO:0003824", "KEEP_AS_NON_CORE")],
    }
    for gene, rows in reviews.items():
        folder = tmp_path / "genes" / "ORG" / gene
        folder.mkdir(parents=True)
        (folder / f"{gene}-ai-review.yaml").write_text(
            yaml.safe_dump({"id": gene, "status": "COMPLETE", "existing_annotations": rows})
        )
    for name, path in {
        "ROOT": tmp_path,
        "PAGE": page,
        "PHASE3_SCOPE": data / "phase3_scope.yaml",
        "RULE_EXCEPTIONS": data / "rule_exceptions.yaml",
    }.items():
        monkeypatch.setattr(mod, name, path)
    return mod.build()


def test_totals_cover_reviewed_genes_only(synthesis):
    totals = synthesis["totals"]
    assert (totals["reviewed"], totals["missing_folder"]) == (1, ["absent"])
    assert list(totals["not_reviewed"]) == ["todo"]
    assert totals["annotation_rows_in_reviewed_genes"] == 5
    assert synthesis["actions_in_reviewed_genes"] == {"ACCEPT": 2, "NEW": 1, "REMOVE": 2}
    assert synthesis["remove_breakdown"] == {
        "uninformative_protein_binding": 1,
        "propagated_mapping_or_inference": 1,
    }
    sam = synthesis["sam_binding"]
    assert sam["new_rows_absent_from_goa"] == ["done"]
    assert sam["not_reviewed_so_not_classified"] == ["todo"]


def test_rule_is_applied_to_both_scopes_with_documented_exceptions(synthesis):
    assert [d["term"] for d in synthesis["treatment_rule_deviations"]] == ["GO:0051536"]
    phase3 = synthesis["phase3_rule_conformance"]
    assert (phase3["genes_checked"], phase3["deviations"]) == (1, [])
    # catalysis is not established for the Phase 3 gene, so keeping the row is allowed
    assert [b["gene"] for b in phase3["branch_uses"]] == ["older"]
    exceptions = synthesis["documented_rule_exceptions"]
    assert [u["gene"] for u in exceptions["used"]] == ["done"]
    assert exceptions["stale"] == ["ORG/unused:GO:0046872"]


def test_rule_exception_suppresses_a_deviation():
    """The escape hatch works, checked on synthetic rows rather than on the corpus.

    Drive rule_check() directly: the same row is a deviation without an exception and a
    documented exception with one.
    """
    mod = _load()

    rows = [{
        "term": {"id": "GO:0046872", "label": "metal ion binding"},
        "evidence_type": "IDA",
        "review": {"action": "ACCEPT"},
    }]

    _, deviations, _, used = mod.rule_check("someGene", "SOMEORG", rows, True)
    assert len(deviations) == 1 and not used
    assert deviations[0]["term"] == "GO:0046872"

    exceptions = {("SOMEORG", "someGene", "GO:0046872"):
                  {"actions": {"ACCEPT"}, "reason": "binds a separate Zn site"}}
    _, deviations, _, used = mod.rule_check("someGene", "SOMEORG", rows, True,
                                           exceptions)
    assert deviations == []
    assert len(used) == 1
    assert used[0]["documented_exception"] == "binds a separate Zn site"
