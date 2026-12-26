"""Tests for the projection-versus-review check, on synthetic reviews."""

from __future__ import annotations

import doctest
import importlib.util
from pathlib import Path
from types import ModuleType

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "pn_projection_review_check.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location(SCRIPT.stem, SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _touch(root: Path, folder: str, entry: str) -> Path:
    path = root / folder / f"{folder}-ai-review.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(f"id: {entry}\n", encoding="utf-8")
    return path


def test_verdict_examples() -> None:
    """The documented verdicts hold."""
    results = doctest.testmod(_load())
    assert results.attempted > 0
    assert results.failed == 0


def test_canonical_accession_folder_wins(tmp_path: Path) -> None:
    """A suffixed folder replaces only a plain folder on an unreviewed entry."""
    module = _load()
    _touch(tmp_path, "GENEA", "F8WDQ9")
    canonical = _touch(tmp_path, "GENEA__Q969M7", "Q969M7")
    host = _touch(tmp_path, "GENEB", "P35638")
    _touch(tmp_path, "GENEB__P0DPQ6", "P0DPQ6")
    unreviewed = _touch(tmp_path, "GENEC", "A0A090N7X1")
    assert module.review_path(tmp_path, "GENEA") == canonical
    assert module.review_path(tmp_path, "GENEB") == host
    assert module.review_path(tmp_path, "GENEC") == unreviewed
    assert module.review_path(tmp_path, "GENED") is None
