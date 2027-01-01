"""The TreeGrafter re-review checker compares batch records with the reviews.

`projects/TREEGRAFTER/rereview-2026-09-24/check_outcomes.py` is run by hand; these
tests cover its rules on small records, not the state of the real batches.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
import yaml

CHECKER = (
    Path(__file__).resolve().parents[1]
    / "projects"
    / "TREEGRAFTER"
    / "rereview-2026-09-24"
    / "check_outcomes.py"
)


def _load():
    spec = importlib.util.spec_from_file_location("tg_check_outcomes", CHECKER)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ROW = {"term_id": "GO:0000001", "previous_action": "ACCEPT", "action": "REMOVE", "outcome": "changed"}
FILE = "genes/PSEPK/x/x-ai-review.yaml"


@pytest.mark.parametrize(
    "gene,live_action,expected",
    [
        ({"gene_file": FILE}, "REMOVE", "0 violation(s)"),
        ({"gene_file": FILE}, "ACCEPT", "live action 'ACCEPT' != recorded 'REMOVE'"),
        ({"gene_file": FILE, "outcome": "confirmed"}, "REMOVE", "gene outcome 'confirmed', expected 'changed'"),
        # a merged folder is checked against the surviving twin and reported
        ({"gene_file": "genes/PSEPK/old/old-ai-review.yaml", "merged_into": FILE}, "REMOVE", "merged entry:"),
        ({"gene_file": "genes/PSEPK/old/old-ai-review.yaml"}, "REMOVE", "does not exist"),
    ],
)
def test_checker_compares_records_with_reviews(tmp_path, monkeypatch, capsys, gene, live_action, expected):
    module = _load()
    monkeypatch.setattr(module, "HERE", str(tmp_path))
    monkeypatch.setattr(module, "ROOT", str(tmp_path))
    record = {"gene": "x", "outcome": "changed", "annotations": [ROW], **gene}
    (tmp_path / "batch-1.yaml").write_text(yaml.safe_dump({"genes": [record]}))
    review = tmp_path / FILE
    review.parent.mkdir(parents=True)
    review.write_text(yaml.safe_dump({"existing_annotations": [{
        "term": {"id": "GO:0000001"},
        "original_reference_id": module.TREEGRAFTER_REF,
        "review": {"action": live_action},
    }]}))
    failed = module.main()
    out = capsys.readouterr().out
    assert expected in out
    assert failed == ("0 violation(s)" not in out)
