"""Rank reviewed GO-CAM models from worst to best by their activity verdicts.

The score is computed from ``gocams/<id>/<id>-review.yaml`` on demand and never
stored: it is the mean over a model's activities of OK = 1, UNCERTAIN = 0.5 and
WRONG = 0. Activities without a verdict do not count. Models without a review,
or whose review has no verdicts yet, have no score and are not ranked.
"""

from __future__ import annotations

import csv
from dataclasses import astuple, dataclass, fields
from pathlib import Path
from typing import Any, Iterable, Optional, TextIO

import yaml

from ai_gene_review.render_gocams import VERDICTS, iter_review_files, verdict_counts

VERDICT_WEIGHTS = {"OK": 1.0, "UNCERTAIN": 0.5, "WRONG": 0.0}
if set(VERDICT_WEIGHTS) != set(VERDICTS):
    raise ValueError(f"VERDICT_WEIGHTS must weight exactly {VERDICTS}")

# The C loader is several times faster; PyYAML may be built without it.
_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


@dataclass(frozen=True)
class RankedModel:
    """One reviewed model's score and the counts behind it (one TSV row).

    ``assessed`` and ``unassessed`` count the review's activities with and
    without a verdict; the score covers only the assessed ones. A seeded review
    gives every activity an UNCERTAIN verdict, so ``status``, not ``unassessed``,
    tells an unfinished review from a finished one.
    """

    score: float
    model_id: str
    assessed: int
    unassessed: int
    ok: int
    uncertain: int
    wrong: int
    conflicts: int
    qc_flags: int
    status: str
    taxon: str
    title: str

    @property
    def sort_key(self) -> tuple[float, int, int, int, str]:
        """Worst first; ties go to more WRONG, then conflicts, then QC flags."""
        return (self.score, -self.wrong, -self.conflicts, -self.qc_flags, self.model_id)


def verdict_score(counts: dict[str, int]) -> Optional[float]:
    """Return the mean verdict weight, or None when no activity has a verdict.

    >>> verdict_score({"OK": 1, "UNCERTAIN": 1, "WRONG": 0})
    0.75
    >>> verdict_score({"OK": 0, "UNCERTAIN": 0, "WRONG": 2, "NONE": 5})
    0.0
    >>> verdict_score({"NONE": 3}) is None
    True
    """
    assessed = sum(counts.get(verdict, 0) for verdict in VERDICT_WEIGHTS)
    if not assessed:
        return None
    total = sum(weight * counts.get(v, 0) for v, weight in VERDICT_WEIGHTS.items())
    return total / assessed


def score_review(model_id: str, review: dict[str, Any]) -> Optional[RankedModel]:
    """Score one review, or return None when it has no verdicts yet.

    >>> row = score_review("m1", {"title": "A\\n  model", "activity_reviews": [
    ...     {"verdict": "OK"},
    ...     {"verdict": "WRONG", "consistency": "CONFLICT", "qc_flags": ["GENERIC_MF"]},
    ...     {"activity_id": "not yet assessed"}]})
    >>> (row.score, row.assessed, row.unassessed, row.wrong, row.conflicts, row.qc_flags, row.title)
    (0.5, 2, 1, 1, 1, 1, 'A model')
    """
    counts = verdict_counts(review)
    score = verdict_score(counts)
    if score is None:
        return None
    activities = review["activity_reviews"]
    assessed = sum(counts[verdict] for verdict in VERDICT_WEIGHTS)
    return RankedModel(
        score=score,
        model_id=model_id,
        assessed=assessed,
        unassessed=len(activities) - assessed,
        ok=counts["OK"],
        uncertain=counts["UNCERTAIN"],
        wrong=counts["WRONG"],
        conflicts=sum(a.get("consistency") == "CONFLICT" for a in activities),
        qc_flags=sum(len(a.get("qc_flags") or []) for a in activities),
        status=review.get("status") or "",
        taxon=review.get("taxon") or "",
        title=" ".join((review.get("title") or "").split()),
    )


def rank_gocams(gocams_dir: Path, min_activities: int = 1) -> list[RankedModel]:
    """Return the scored models under ``gocams_dir``, worst first.

    ``min_activities`` drops models with fewer assessed activities, whose score
    rests on one or two verdicts.
    """
    rows = []
    for path in iter_review_files(gocams_dir):
        # Parse from the handle, not a string, so a YAML error names the file.
        with path.open(encoding="utf-8") as handle:
            review = yaml.load(handle, Loader=_LOADER) or {}
        row = score_review(path.parent.name, review)
        if row is not None and row.assessed >= min_activities:
            rows.append(row)
    return sorted(rows, key=lambda row: row.sort_key)


def write_ranking_tsv(rows: Iterable[RankedModel], handle: TextIO) -> None:
    """Write ranked models as a TSV with a header row."""
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(field.name for field in fields(RankedModel))
    for row in rows:
        writer.writerow([f"{row.score:.3f}", *astuple(row)[1:]])
