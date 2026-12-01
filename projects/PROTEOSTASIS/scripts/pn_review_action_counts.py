"""Count review actions on existing GO annotations for the PN-reviewed genes.

Reads the gene reviews listed in ``review_batches.tsv`` and tallies the action
on every annotation, keeping generic protein binding (GO:0005515) separate.
These are the figures quoted in section 4.3 of ``projects/PROTEOSTASIS.md``.
Run from the repository root::

    uv run python projects/PROTEOSTASIS/scripts/pn_review_action_counts.py
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

import typer
import yaml

REVIEW_BATCHES = Path("projects/PROTEOSTASIS/review_batches.tsv")
PROTEIN_BINDING = "GO:0005515"
CONFIRMED = ("ACCEPT", "KEEP_AS_NON_CORE")
CHANGED = ("MARK_AS_OVER_ANNOTATED", "MODIFY", "REMOVE")
# Actions printed individually; anything else (a missing action, PENDING, a
# new enum value) lands in the *_other_actions remainder, so each list closes.
LISTED = CONFIRMED + CHANGED + ("UNDECIDED", "TOO_GENERAL")

app = typer.Typer(help=__doc__)


def review_paths(review_batches: Path) -> list[Path]:
    """Return the distinct review YAML paths listed in the batch sidecar."""
    with review_batches.open(encoding="utf-8") as handle:
        paths = {
            row["review_yaml_path"] for row in csv.DictReader(handle, delimiter="\t")
        }
    return [Path(p) for p in sorted(paths)]


def tally(paths: list[Path]) -> Counter[tuple[str, bool]]:
    """Count (action, is_protein_binding) over every annotation in the reviews."""
    counts: Counter[tuple[str, bool]] = Counter()
    for path in paths:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        for annotation in doc.get("existing_annotations") or []:
            action = (annotation.get("review") or {}).get("action") or "NONE"
            counts[(action, annotation["term"]["id"] == PROTEIN_BINDING)] += 1
    return counts


def summarize(counts: Counter[tuple[str, bool]]) -> dict[str, int]:
    """Derive the section 4.3 figures from a tally.

    NEW rows are proposals, not existing annotations, so they are reported
    separately and left out of the existing-annotation totals.

    >>> c = Counter({("ACCEPT", False): 8, ("MODIFY", False): 1, ("REMOVE", True): 3,
    ...              ("KEEP_AS_NON_CORE", True): 1, ("NEW", False): 2})
    >>> summarize(c)["existing"], summarize(c)["other_changed"], summarize(c)["new"]
    (13, 1, 2)
    """

    def total(binding: bool, actions: tuple[str, ...] | None = None) -> int:
        return sum(
            n
            for (action, is_binding), n in counts.items()
            if is_binding == binding
            and action != "NEW"
            and (actions is None or action in actions)
        )

    return {
        "existing": total(True) + total(False),
        "binding": total(True),
        "binding_removed": counts[("REMOVE", True)],
        "binding_over_annotated": counts[("MARK_AS_OVER_ANNOTATED", True)],
        "binding_kept_non_core": counts[("KEEP_AS_NON_CORE", True)],
        "binding_modified": counts[("MODIFY", True)],
        "binding_undecided": counts[("UNDECIDED", True)],
        "binding_accepted": counts[("ACCEPT", True)],
        "binding_too_general": counts[("TOO_GENERAL", True)],
        "binding_other_actions": total(True) - total(True, LISTED),
        "other": total(False),
        "other_confirmed": total(False, CONFIRMED),
        "other_core": counts[("ACCEPT", False)],
        "other_non_core": counts[("KEEP_AS_NON_CORE", False)],
        "other_changed": total(False, CHANGED),
        "other_over_annotated": counts[("MARK_AS_OVER_ANNOTATED", False)],
        "other_modified": counts[("MODIFY", False)],
        "other_removed": counts[("REMOVE", False)],
        "other_undecided": counts[("UNDECIDED", False)],
        "other_too_general": counts[("TOO_GENERAL", False)],
        "other_other_actions": total(False) - total(False, LISTED),
        "new": counts[("NEW", False)] + counts[("NEW", True)],
    }


@app.command()
def main(
    review_batches: Path = typer.Option(REVIEW_BATCHES, help="Batch sidecar TSV."),
) -> None:
    """Print the section 4.3 figures, one per line."""
    paths = review_paths(review_batches)
    print(f"genes\t{len(paths)}")
    for key, value in summarize(tally(paths)).items():
        print(f"{key}\t{value}")


if __name__ == "__main__":
    app()
