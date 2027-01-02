"""IBDs whose seed's own annotation this corpus does not accept.

Reach (``ibd_reach.py``) asks how far a term travelled. This asks whether the evidence it
travelled from still stands. For each gain IBD, the PAINT slice names the seeds in its
WITH/FROM column; where a seed is a UniProtKB accession we have reviewed, this script reads
back **our own verdict on that same term, on the seed itself**. When no reviewed seed row for
the term is ACCEPT, MODIFY or NEW, every protein below the node inherits a claim we declined
to affirm at its source.

The tiers matter more than the total, because the actions mean different things:

* ``1_REFUTED_ON_SEED`` — a seed row is REMOVE. The claim is wrong where it was measured.
* ``2_OVERSTATED_ON_SEED`` — MARK_AS_OVER_ANNOTATED: real observation, overstated as function.
* ``3_UNVERIFIED_ON_SEED`` — UNDECIDED: we could not check the supporting evidence.
* ``4_DISPUTED_IN_REASON`` — kept as non-core, but the reviewer's own prose calls the
  underlying observation contested, disputed, controversial or conflicting.
* ``5_NON_CORE_NO_DISPUTE_LANG`` — kept as non-core with no such language. Usually a sound
  claim that is simply peripheral, so this tier is weak evidence of anything.

``TOO_GENERAL`` alone is **excluded, not ranked low**. Per CLAUDE.md it "judges the term, not
this row's evidence; never means the claim is false", so a TOO_GENERAL seed is not a contested
seed and counting it would manufacture a finding. That exclusion is the difference between
1,526 rows and a 311-row worklist worth reading.

Like reach, this is a pointer and not a verdict. A seed row we marked non-core can still be
the right basis for an ancestral assertion, and our own verdict can be the thing that is
wrong. Usage::

    python projects/IBA_REVIEW/seed_contested.py                  # tier counts
    python projects/IBA_REVIEW/seed_contested.py --tier 1         # list one tier
    python projects/IBA_REVIEW/seed_contested.py --candidates     # write the YAML list

Runtime is a few minutes: it parses every review that appears as an IBD seed (~5,100 files).
"""

from __future__ import annotations

import argparse
import collections
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CANDIDATES_PATH = Path(__file__).resolve().parent / "seed-contested-candidates.yaml"

#: Actions that keep the claim on the seed. MODIFY refines the term but still affirms it.
AFFIRMING = {"ACCEPT", "MODIFY", "NEW"}

#: Judges the term's granularity, never the truth of the row. Excluded entirely.
GRANULARITY_ONLY = {"TOO_GENERAL"}

#: Reviewer prose that marks the seed's own observation as contested.
DISPUTE_LANGUAGE = re.compile(
    r"\b(contested|disputed|disput\w*|controvers\w*|conflicting|not reproduc\w*|"
    r"questioned|equivocal)",
    re.I,
)

TIER_ORDER = [
    "1_REFUTED_ON_SEED",
    "2_OVERSTATED_ON_SEED",
    "3_UNVERIFIED_ON_SEED",
    "4_DISPUTED_IN_REASON",
    "5_NON_CORE_NO_DISPUTE_LANG",
]


def index_reviews_by_accession(root: Path = PROJECT_ROOT) -> Dict[str, Path]:
    """Map UniProt accession -> review path, reading only each file's ``id:`` line."""
    out: Dict[str, Path] = {}
    for path in root.glob("genes/*/*/*-ai-review.yaml"):
        try:
            with path.open() as fh:
                for _ in range(6):
                    line = fh.readline()
                    if not line:
                        break
                    if line.startswith("id: "):
                        out[line[4:].strip().strip("\"'")] = path
                        break
        except OSError:
            continue
    return out


def iter_gain_ibds(root: Path = PROJECT_ROOT) -> Iterable[Tuple[str, str, str, str, List[str]]]:
    """Yield (family, node, term, aspect, seeds) for every non-negated IBD in the PAINT slices."""
    for path in sorted(root.glob("interpro/panther/*/*-paint.tsv")):
        with path.open() as fh:
            next(fh, None)
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) < 7 or f[4] != "IBD" or f[5] != "false":
                    continue
                yield f[0], f[1], f[2], f[3], [s for s in f[6].split("|") if s]


def seed_verdicts(
    accessions: Iterable[str], acc2path: Dict[str, Path]
) -> Dict[str, Dict[str, List[Tuple[str, bool]]]]:
    """For each accession, map term -> [(action, reason_mentions_dispute), ...]."""
    out: Dict[str, Dict[str, List[Tuple[str, bool]]]] = {}
    for acc in sorted(set(accessions)):
        path = acc2path.get(acc)
        if not path:
            continue
        try:
            doc = yaml.safe_load(path.read_text())
        except Exception:
            continue
        if not doc:
            continue
        terms: Dict[str, List[Tuple[str, bool]]] = collections.defaultdict(list)
        for a in doc.get("existing_annotations") or []:
            term = (a.get("term") or {}).get("id")
            review = a.get("review") or {}
            action = review.get("action")
            if term and action:
                disputed = bool(DISPUTE_LANGUAGE.search(review.get("reason") or ""))
                terms[term].append((action, disputed))
        out[acc] = dict(terms)
    return out


def classify(root: Path = PROJECT_ROOT) -> Dict[str, List[Dict[str, Any]]]:
    """Group every joinable gain IBD into the tiers above."""
    acc2path = index_reviews_by_accession(root)
    rows = list(iter_gain_ibds(root))
    wanted = [
        s.split(":", 1)[1]
        for _, _, _, _, seeds in rows
        for s in seeds
        if s.startswith("UniProtKB:")
    ]
    verdicts = seed_verdicts((a for a in wanted if a in acc2path), acc2path)

    tiers: Dict[str, List[Dict[str, Any]]] = collections.defaultdict(list)
    for family, node, term, aspect, seeds in rows:
        accs = [s.split(":", 1)[1] for s in seeds if s.startswith("UniProtKB:")]
        evidence = [e for a in accs for e in verdicts.get(a, {}).get(term, [])]
        if not evidence:
            continue
        actions = {a for a, _ in evidence}
        if actions & AFFIRMING:
            continue
        if actions <= GRANULARITY_ONLY:
            tiers["X_TERM_GRANULARITY_ONLY"].append({})
            continue
        rec = {
            "family": family,
            "node": node,
            "term": term,
            "aspect": aspect,
            "seed_count": len(seeds),
            "reviewed_seeds": [a for a in accs if a in verdicts and term in verdicts[a]],
            "seed_actions": sorted(actions),
        }
        if "REMOVE" in actions:
            tiers["1_REFUTED_ON_SEED"].append(rec)
        elif "MARK_AS_OVER_ANNOTATED" in actions:
            tiers["2_OVERSTATED_ON_SEED"].append(rec)
        elif "UNDECIDED" in actions:
            tiers["3_UNVERIFIED_ON_SEED"].append(rec)
        elif any(d for _, d in evidence):
            tiers["4_DISPUTED_IN_REASON"].append(rec)
        else:
            tiers["5_NON_CORE_NO_DISPUTE_LANG"].append(rec)
    return tiers


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tier", choices=["1", "2", "3", "4", "5"], help="list one tier")
    parser.add_argument("--candidates", action="store_true", help="write the YAML list")
    args = parser.parse_args(argv)

    tiers = classify()
    print("Gain IBDs whose every reviewed seed row for that term is weaker than ACCEPT:\n")
    for key in TIER_ORDER:
        print(f"  {key:<30} {len(tiers.get(key, [])):>5}")
    excluded = len(tiers.get("X_TERM_GRANULARITY_ONLY", []))
    print(
        f"  {'X_TERM_GRANULARITY_ONLY':<30} {excluded:>5}  (excluded: TOO_GENERAL judges the "
        "term, never says the claim is false)"
    )
    worklist = sum(len(tiers.get(k, [])) for k in TIER_ORDER[:4])
    print(f"\n  tiers 1-4, the worklist worth reading: {worklist}")

    if args.tier:
        key = TIER_ORDER[int(args.tier) - 1]
        print(f"\n{key} ({len(tiers.get(key, []))}):\n")
        for r in tiers.get(key, []):
            print(
                f"  {r['family']:<12} {r['node']:<15} {r['term']:<12} {r['aspect']}  "
                f"seeds={','.join(r['reviewed_seeds'])}  {'/'.join(r['seed_actions'])}"
            )

    if args.candidates:
        doc = {
            "generated_by": "projects/IBA_REVIEW/seed_contested.py --candidates",
            "meaning": (
                "Gain IBDs for which every reviewed seed row on the same term is weaker than "
                "ACCEPT, so the clade below the node inherits a claim this corpus declined to "
                "affirm where it was measured. TOO_GENERAL-only seeds are excluded: that action "
                "judges the term, not the row's evidence. A pointer, not a verdict -- our own "
                "verdict on the seed may be the thing that is wrong."
            ),
            "tiers": {
                k: [r for r in tiers.get(k, [])] for k in TIER_ORDER if tiers.get(k)
            },
        }
        CANDIDATES_PATH.write_text(yaml.safe_dump(doc, sort_keys=False, width=100))
        print(f"\nwrote {CANDIDATES_PATH.relative_to(PROJECT_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
