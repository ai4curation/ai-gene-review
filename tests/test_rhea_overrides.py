"""Tests for the Rhea override classifier in projects/RHEA/rhea_overrides.py."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "rhea_overrides", ROOT / "projects" / "RHEA" / "rhea_overrides.py"
)
assert _spec is not None and _spec.loader is not None
rhea_overrides = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rhea_overrides)

TERM = "GO:0016887"


def _ann(qualifier: str, action: str = "ACCEPT") -> dict:
    return {"term": {"id": TERM}, "qualifier": qualifier, "review": {"action": action}}


def _no_closure(term: str) -> set[str]:
    return {term}


@pytest.mark.parametrize("action", ["ACCEPT", "KEEP_AS_NON_CORE"])
def test_kept_enables_beside_a_contributes_to_row_is_both_relations(action):
    contrib = {TERM: {"GOA"}}
    cls, _, _ = rhea_overrides.classify(_ann("enables", action), contrib, _no_closure)
    assert cls == "BOTH_RELATIONS"


def test_kept_contributes_to_row_agrees():
    """The NEUCR/NCU02539 case: GOA's Rhea row already says contributes_to.

    The row is the only contributes_to row for its term, so it was counted as
    its own "other" row and reported as BOTH_RELATIONS.
    """
    contrib = {TERM: {"GOA"}}
    cls, _, _ = rhea_overrides.classify(_ann("contributes_to"), contrib, _no_closure)
    assert cls == "AGREE"


def test_kept_enables_without_a_contributes_to_row_agrees():
    cls, _, _ = rhea_overrides.classify(_ann("enables"), {}, _no_closure)
    assert cls == "AGREE"
