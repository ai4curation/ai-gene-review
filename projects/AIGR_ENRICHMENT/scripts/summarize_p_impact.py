"""Summarise per-gene-set p-value and rank changes of curated expected terms.

Reads ``p_impact.tsv`` (from ``p_impact.py``) and, for each variant and insight
label, takes each gene set's median change over its expected terms (nonspecific
and false-association terms excluded; terms untested in both variants skipped)
against a reference variant, then counts sets in five bins: much weaker (< -2),
weaker (-2 to -0.5), about the same, stronger (0.5 to 2), much stronger (> 2).
P-value change is in -log10 p; rank change is log2(rank before / rank after).

Usage::

    python summarize_p_impact.py EVAL_DIR/p_impact.tsv results/p_impact_summary.json
"""

import csv
import json
import math
import statistics
import sys
from collections import defaultdict

EDGES = (-2.0, -0.5, 0.5, 2.0)
MOA_NULLS = [f"pairnull_moa_{i:02d}" for i in range(5)]
VARIANTS = (["aigr_base", "aigr_drop_moa"] + MOA_NULLS + ["iba_iea", "iba", "iba_aigr"]
            + [f"rand_iba_{i:02d}" for i in range(3)])


def neglog10(p: float) -> float:
    """-log10 p, floored to avoid infinities.

    >>> neglog10(0.01)
    2.0
    """
    return -math.log10(max(p, 1e-300))


def bin_counts(values: list[float]) -> list[int]:
    """Count values into the five change bins.

    >>> bin_counts([-3.0, -1.0, 0.0, 1.0, 3.0, 0.2])
    [1, 1, 2, 1, 1]
    """
    counts = [0] * (len(EDGES) + 1)
    for v in values:
        counts[sum(v > e for e in EDGES)] += 1
    return counts


def main(tsv: str, out: str) -> None:
    """Write the per-insight summaries to ``out`` as JSON."""
    pv: dict[str, dict[tuple[str, str], tuple[float, int]]] = defaultdict(dict)
    meta: dict[tuple[str, str], tuple[str, str]] = {}
    with open(tsv) as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            key = (r["gene_set"], r["term_id"])
            pv[r["variant"]][key] = (float(r["p_value"]), int(r["rank"]))
            meta[key] = (r["category"], r["insight"])

    def summary(variant: str, insight: str, ref: str, stat: str) -> dict:
        by_set: dict[str, list[float]] = defaultdict(list)
        for key, (category, ins) in meta.items():
            if category in ("nonspecific", "false_association") or ins != insight:
                continue
            (p_ref, r_ref), (p_var, r_var) = pv[ref][key], pv[variant][key]
            if p_ref >= 1 and p_var >= 1:
                continue
            delta = neglog10(p_var) - neglog10(p_ref) if stat == "p" else math.log2(r_ref / r_var)
            by_set[key[0]].append(delta)
        medians = [statistics.median(d) for d in by_set.values()]
        return {"n": len(medians), "median": round(statistics.median(medians), 3), "bins": bin_counts(medians)}

    result = {"bins": ["much weaker", "weaker", "about the same", "stronger", "much stronger"], "edges": EDGES}
    for insight in ("mechanistic", "confirmatory"):
        result[insight] = {v: summary(v, insight, "all", "p") for v in VARIANTS}
        result[f"{insight}_rank"] = {v: summary(v, insight, "all", "rank") for v in VARIANTS}
        result[f"{insight}_vs_base"] = {v: summary(v, insight, "aigr_base", "p") for v in ["aigr_drop_moa"] + MOA_NULLS}
    with open(out, "w") as fh:
        json.dump(result, fh, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
