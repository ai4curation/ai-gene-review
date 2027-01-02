"""Set two organisms' results side by side, to see what one check adds to the other."""

from __future__ import annotations

from collections import Counter
from typing import Any


def absent_steps(record: dict[str, Any]) -> list[str]:
    """Steps of a failed module that found nothing, without module prefixes.

    >>> absent_steps({"verdict": "UNSATISFIED", "gaps": [
    ...     {"absent": [{"step": "m#b", "tier": "ABSENT"}, {"step": "a", "tier": "ABSENT"},
    ...                 {"step": "c", "tier": "UNEVALUABLE"}]}]})
    ['a', 'b']
    >>> absent_steps({"verdict": "SATISFIED"})
    []
    """
    if record["verdict"] != "UNSATISFIED":
        return []
    return sorted({s["step"].split("#")[-1] for g in record.get("gaps", []) for s in g["absent"] if s["tier"] == "ABSENT"})


def searched(steps: list[str], absence: dict[str, Any]) -> dict[str, str]:
    """What the sequence search found for each absent step.

    >>> searched(["a", "b"], {"steps": [{"step": "m#a", "call": "RECIPROCAL", "best_hit": {"accession": "Q1", "gene": "LHY1"}}]})
    {'a': 'RECIPROCAL LHY1 [Q1]', 'b': 'NOT_SEARCHED'}
    """
    calls = {}
    for row in absence.get("steps", []):
        hit = row.get("best_hit")
        calls[row["step"].split("#")[-1]] = row["call"] + (f" {hit['gene']} [{hit['accession']}]" if hit else "")
    return {s: calls.get(s, "NOT_SEARCHED") for s in steps}


def compare(first: dict[str, Any], second: dict[str, Any], first_absence: dict[str, Any],
            second_absence: dict[str, Any]) -> dict[str, Any]:
    """Modules that the two organisms do not read the same way.

    ``verdict_differs`` holds every module with another verdict. ``same_verdict_other_gap`` holds
    modules that fail in both, but at different steps. ``same_gap`` holds those that fail in both
    at the same steps, with the cause read for the first organism, which then needs no new reading.
    """
    a, b = (r["proteome"]["code"] for r in (first, second))
    left, right = ({m["module"]: m for m in r["modules"]} for r in (first, second))
    shared = sorted(left.keys() & right.keys())
    closed = {a: first_absence, b: second_absence}
    closed = {k: {c["module"]: c["verdict_then"] for c in v.get("closed_by_reciprocal_hits", [])}
              for k, v in closed.items()}
    differs, gaps, same = [], [], []
    for stem in shared:
        x, y = left[stem], right[stem]
        missing = {a: searched(absent_steps(x), first_absence), b: searched(absent_steps(y), second_absence)}
        if x["verdict"] != y["verdict"]:
            differs.append({"module": stem, a: x["verdict"], b: y["verdict"],
                            **{f"{k}_absent": v for k, v in missing.items() if v},
                            **{f"{k}_verdict_with_reciprocal_hits": v[stem] for k, v in closed.items() if stem in v}})
        elif missing[a].keys() != missing[b].keys():
            gaps.append({"module": stem, **{f"{k}_absent": v for k, v in missing.items()}})
        elif missing[a]:
            same.append({"module": stem, **({"cause": x["cause"]} if "cause" in x else {})})
    return {
        "organisms": [a, b],
        "summary": {"shared_modules": len(shared), "verdict_differs": len(differs),
                    "same_verdict_other_gap": len(gaps), "same_gap": len(same),
                    "transitions": dict(Counter(f"{d[a]} -> {d[b]}" for d in differs))},
        "only_in": {a: sorted(left.keys() - right.keys()), b: sorted(right.keys() - left.keys())},
        "verdict_differs": differs,
        "same_verdict_other_gap": gaps,
        "same_gap": same,
    }
