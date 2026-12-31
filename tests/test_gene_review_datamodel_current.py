"""The committed gene-review pydantic datamodel matches its LinkML schema.

`gen-pydantic` emits each class description and each permissible value's
description as a docstring, so editing `gene_review.yaml` without re-running
`just pydantic` leaves the generated model asserting something the schema no
longer says. Nothing else catches that: `just check` excludes
`src/ai_gene_review/datamodel/` from mypy. `packages/aigr-benchmark` has the
equivalent guard for `benchmark.yaml` (`tests/test_benchmark.py`).
"""

import shutil
import subprocess
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = PROJECT_ROOT / "src" / "ai_gene_review" / "schema" / "gene_review.yaml"
COMMITTED = PROJECT_ROOT / "src" / "ai_gene_review" / "datamodel" / "gene_review_model.py"


def test_generated_gene_review_model_is_current() -> None:
    """Regenerate with `just pydantic` after editing schema/gene_review.yaml."""
    pytest.importorskip("linkml", reason="LinkML is a dev dependency")
    exe = shutil.which("gen-pydantic")
    assert exe, "gen-pydantic not installed"
    out = subprocess.run(
        [exe, str(SCHEMA.relative_to(PROJECT_ROOT))],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    assert out == COMMITTED.read_text(), (
        "src/ai_gene_review/datamodel/gene_review_model.py is stale with respect to "
        "src/ai_gene_review/schema/gene_review.yaml; run `just pydantic`"
    )
