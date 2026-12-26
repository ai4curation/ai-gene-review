#!/usr/bin/env python3
"""Export reviewed annotations as a typed belief/provenance layer for RLVR priors.

A plain GOA gives an AIVC only POSITIVE assertions under a closed-world assumption, so a
naive verifiable-reward oracle built on it penalizes any prediction it does not contain -
including correct novel ones (see projects/VIRTUAL_YEAST RESULTS Sec. 6). The curated
reviews in this repo carry what a GAF cannot: a reviewer ACTION per annotation, which sorts
each assertion into a belief tier with a polarity and provenance. This exporter materializes
that layer.

Tiers (from review.action + negation):
  TRUSTED_CORE   ACCEPT, not negated        polarity +  (reward a prediction matching it)
  NON_CORE       KEEP_AS_NON_CORE           polarity +  (true, peripheral)
  MODIFIED       MODIFY                     polarity ~  (original down-weighted; replacement is +)
  NEW            NEW (reviewer-proposed)    polarity +
  OVER_ANNOTATED MARK_AS_OVER_ANNOTATED     polarity -  (curated true-negative-ish)
  REJECTED       REMOVE                     polarity -  (curated negative)
  NEGATIVE       negated: true (NOT)        polarity -  (explicit negative)
  UNDECIDED      UNDECIDED                  polarity 0  (abstain / mask from reward)

Each row keeps the GO evidence code, the original reference, the reviewer's reason, and the
first supporting_text quote - the provenance an evidence-weighted reward needs. The novel
asset is the NEGATIVE set (OVER_ANNOTATED + REJECTED + NEGATIVE): curated things a protein
does NOT do, which a GAF never gives you. Nothing is hardcoded.

Run: python3 export_belief_tiers.py --genes-dir genes/yeast --genes-dir genes/SCHPO
"""
from __future__ import annotations

import argparse
import csv
import glob
import os
import sys
from collections import Counter

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required")

TIER = {  # action -> (tier, polarity)
    "ACCEPT": ("TRUSTED_CORE", "+"),
    "KEEP_AS_NON_CORE": ("NON_CORE", "+"),
    "MODIFY": ("MODIFIED", "~"),
    "NEW": ("NEW", "+"),
    "MARK_AS_OVER_ANNOTATED": ("OVER_ANNOTATED", "-"),
    "REMOVE": ("REJECTED", "-"),
    "UNDECIDED": ("UNDECIDED", "0"),
}
NEGATIVE_TIERS = {"OVER_ANNOTATED", "REJECTED", "NEGATIVE"}
POSITIVE_TIERS = {"TRUSTED_CORE", "NON_CORE", "NEW"}


def tier_of(action: str, negated: bool):
    if negated:
        return "NEGATIVE", "-"
    return TIER.get(action, (action or "UNREVIEWED", "0"))


def first(xs, key):
    for x in xs or []:
        v = x.get(key)
        if v:
            return v
    return ""


def iter_rows(genes_dir: str):
    org = os.path.basename(genes_dir.rstrip("/"))
    for rev in sorted(glob.glob(os.path.join(genes_dir, "*", "*-ai-review.yaml"))):
        try:
            doc = yaml.safe_load(open(rev)) or {}
        except yaml.YAMLError:
            continue
        gene = doc.get("gene_symbol") or os.path.basename(os.path.dirname(rev))
        uni = doc.get("id", "")
        for ann in doc.get("existing_annotations") or []:
            review = ann.get("review") or {}
            action = (review.get("action") or "").upper().strip()
            if not action or action == "PENDING":
                continue
            negated = bool(ann.get("negated"))
            tier, pol = tier_of(action, negated)
            term = ann.get("term") or {}
            repl = ";".join(
                f"{t.get('id')}" for t in (review.get("proposed_replacement_terms") or [])
            )
            sup = review.get("supported_by") or []
            reason = " ".join((review.get("reason") or "").split())
            yield {
                "organism": org, "gene": gene, "uniprot": uni,
                "term_id": term.get("id", ""), "term_label": term.get("label", ""),
                "evidence_code": ann.get("evidence_type", ""),
                "original_reference": ann.get("original_reference_id", ""),
                "tier": tier, "polarity": pol,
                "replacement_terms": repl,
                "supporting_ref": first(sup, "reference_id"),
                "supporting_text": (first(sup, "supporting_text") or "")[:300],
                "reason": reason[:300],
            }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--genes-dir", action="append", required=True)
    ap.add_argument("--out-tsv", default="projects/VIRTUAL_YEAST/belief_tiers.tsv")
    args = ap.parse_args()

    rows = [r for gd in args.genes_dir for r in iter_rows(gd)]
    if not rows:
        print("No reviewed annotations (inconclusive).")
        return

    tiers = Counter(r["tier"] for r in rows)
    with_prov = sum(1 for r in rows if r["supporting_ref"])
    neg = sum(tiers[t] for t in NEGATIVE_TIERS)
    pos = sum(tiers[t] for t in POSITIVE_TIERS)

    print(f"# Belief/provenance layer over {len(rows)} reviewed assertions")
    print(f"# genes: {len({(r['organism'], r['gene']) for r in rows})}")
    print(f"# POSITIVE (reward target): {pos}   NEGATIVE (curated true-negatives): {neg}"
          f"   MODIFIED: {tiers['MODIFIED']}   UNDECIDED: {tiers['UNDECIDED']}")
    print(f"# assertions carrying a supporting_text/reference: {with_prov} "
          f"({100*with_prov/len(rows):.0f}%)\n")
    print("tier\tpolarity\tn")
    order = ["TRUSTED_CORE", "NON_CORE", "MODIFIED", "NEW",
             "OVER_ANNOTATED", "REJECTED", "NEGATIVE", "UNDECIDED"]
    for t in order:
        if tiers.get(t):
            pol = "-" if t in NEGATIVE_TIERS else "~" if t == "MODIFIED" else \
                  "0" if t == "UNDECIDED" else "+"
            print(f"{t}\t{pol}\t{tiers[t]}")

    print("\n# The NEGATIVE set a plain GOA cannot provide (sample)")
    shown = 0
    for r in rows:
        if r["tier"] in NEGATIVE_TIERS and shown < 8:
            print(f"  {r['organism']}/{r['gene']}\t{r['tier']}\t{r['term_id']} "
                  f"{r['term_label']}")
            shown += 1

    os.makedirs(os.path.dirname(args.out_tsv), exist_ok=True)
    cols = ["organism", "gene", "uniprot", "term_id", "term_label", "evidence_code",
            "original_reference", "tier", "polarity", "replacement_terms",
            "supporting_ref", "supporting_text", "reason"]
    with open(args.out_tsv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"\n# wrote {len(rows)} assertions -> {args.out_tsv}", file=sys.stderr)


if __name__ == "__main__":
    main()
