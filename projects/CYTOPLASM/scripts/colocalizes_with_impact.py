"""Measure what making every CC qualifier entail ``colocalizes_with`` changed.

PR #7817 changed ``action_consistency._QUALIFIER_ENTAILS`` so that ``located_in``,
``is_active_in`` and ``part_of`` each entail ``colocalizes_with`` (the schema calls
it "Weaker than located_in or part_of"). The table is shared by every action-
consistency check, for every GO term, not only cytoplasm. This script runs
``check_action_consistency`` twice on every review that has a ``colocalizes_with``
row, once with the table before that change and once with the current table, and
reports the issues that appear or disappear. Reviews without such a row cannot be
affected, because only an entailment into ``colocalizes_with`` changed.

Run from the repository root:
    uv run python projects/CYTOPLASM/scripts/colocalizes_with_impact.py
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Any, Dict, FrozenSet, Set, Tuple

from ai_gene_review.validation import action_consistency as ac
from ai_gene_review.validation.cytoplasm_policy import _load_yaml
from ai_gene_review.validation.validation_report import ValidationReport

#: The CC entries of the table before PR #7817; every other entry is unchanged.
BEFORE_CC: Dict[str, FrozenSet[str]] = {
    "is_active_in": frozenset({"located_in"}),
    "part_of": frozenset({"located_in"}),
}

Issue = Tuple[str, str, str, str]


def _issues(data: Dict[str, Any], path: Path, before: bool, ancestors) -> Set[Issue]:
    """``(severity, check_type, path, message)`` for every action-consistency issue."""
    saved = dict(ac._QUALIFIER_ENTAILS)
    if before:
        ac._QUALIFIER_ENTAILS.pop("located_in", None)
        ac._QUALIFIER_ENTAILS.update(BEFORE_CC)
    try:
        report = ValidationReport(file_path=path, is_valid=True)
        ac.check_action_consistency(data, report, ancestors=ancestors)
    finally:
        ac._QUALIFIER_ENTAILS.clear()
        ac._QUALIFIER_ENTAILS.update(saved)
    return {
        (
            str(getattr(i.severity, "value", i.severity)),
            str(i.check_type),
            str(i.path),
            str(i.message),
        )
        for i in report.issues
    }


def main() -> None:
    """Print the issues the change added and removed, with counts by severity."""
    ancestors = ac.go_ancestors().load()
    scanned = 0
    added: Counter = Counter()
    removed: Counter = Counter()
    examples: list[tuple[str, str, Issue]] = []
    for path in sorted(Path("genes").glob("*/*/*-ai-review.yaml")):
        if "colocalizes_with" not in path.read_text(errors="replace"):
            continue
        scanned += 1
        data = _load_yaml(path)
        old = _issues(data, path, True, ancestors)
        new = _issues(data, path, False, ancestors)
        for issue in sorted(new - old):
            added[issue[0]] += 1
            examples.append(("added", str(path), issue))
        for issue in sorted(old - new):
            removed[issue[0]] += 1
            examples.append(("removed", str(path), issue))
    print(f"reviews with a colocalizes_with row: {scanned}")
    print(f"issues added by the change, by severity: {dict(added)}")
    print(f"issues removed by the change, by severity: {dict(removed)}")
    for change, path, (severity, check, where, message) in examples:
        print(f"  {change}\t{severity}\t{check}\t{path}\t{where}\t{message[:160]}")


if __name__ == "__main__":
    main()
