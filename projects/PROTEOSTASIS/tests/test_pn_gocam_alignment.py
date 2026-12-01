"""CLI tests for the PN versus GO-CAM alignment script."""

import importlib.util
from pathlib import Path

from typer.testing import CliRunner

SCRIPT = Path("projects/PROTEOSTASIS/scripts/pn_gocam_alignment.py")
spec = importlib.util.spec_from_file_location("pn_gocam_alignment", SCRIPT)
assert spec is not None and spec.loader is not None
alignment = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alignment)

runner = CliRunner()


def test_model_shows_causal_edges_beside_pn_placements() -> None:
    """The mTORC1-to-ULK1 model crosses from PN pre-initiation into initiation."""
    result = runner.invoke(alignment.app, ["model", "646ff70100002557"])
    assert result.exit_code == 0, result.output
    assert (
        "Pre-initiation autophagy signaling > mTORC1 pathway, direct" in result.output
    )
    assert (
        "Autophagophore initiation and elongation > ULK1 pathway, direct"
        in result.output
    )
    assert "--directly negatively regulates--> ULK1" in result.output


def test_gaps_reports_covered_and_uncovered_machinery() -> None:
    """RQC is fully modelled in human GO-CAMs; SRP targeting is not."""
    result = runner.invoke(alignment.app, ["gaps"])
    assert result.exit_code == 0, result.output
    assert "Ribosome-associated quality control: 13/13" in result.output
    assert "SRP targeting and SEC61 translocation: 0/17" in result.output
