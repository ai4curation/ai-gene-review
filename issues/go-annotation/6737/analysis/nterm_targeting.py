"""N-terminal presequence survey of PANTHER family PTHR21052 (ALKBH7-like).

go-annotation 6737 asks whether GO:0005759 (mitochondrial matrix) belongs on PAINT
node PTN000471721, the Eukaryota node of PTHR21052. The mitochondrial claim rests on
human ALKBH7 (Q9BT30), whose UniProt record carries a predicted N-terminal
mitochondrial transit peptide (FT TRANSIT 1..20), and on mouse Alkbh7. Fission yeast
ofd2 (Q9UT12) has no transit peptide and is experimentally nuclear/cytoplasmic.

A matrix protein made in the cytosol needs a cleavable presequence: an amphipathic
helix that is positively charged and essentially free of acidic residues. This script
measures, for every leaf of the family tree, the charge composition of the N-terminal
window, and groups the leaves by the clade they sit in. It makes no claim beyond the
composition it measures: a basic N-terminus is consistent with, not proof of, matrix
targeting, and a predictor such as TargetP or MitoFates would be the next step.

Inputs are local: the pinned PANTHER 19.0 release database (family tree + sequences),
downloaded by `just fetch-panther-release`.

Run:
    uv run python issues/go-annotation/6737/analysis/nterm_targeting.py
"""

from __future__ import annotations

import json
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR21052"
RELEASE_DB = Path(".cache/panther_release/PANTHER19.0.sqlite")
OUT = Path(__file__).with_name("nterm_targeting.json")

WINDOW = 30
# Clades of PTHR21052 to group the leaves by, as PTN ids, outermost last. A leaf is
# assigned to the first clade in this list that contains it.
CLADES = [
    ("Mammalia", "PTN008368303"),
    ("Metazoa-Choanoflagellida (non-mammal)", "PTN001078030"),
    ("Fungi", "PTN001078047"),
    ("Bikonts", "PTN007684737"),
    ("Eukaryota (other)", "PTN000471721"),
]

BASIC = set("RK")
ACIDIC = set("DE")
HYDROXYL = set("ST")


def profile(seq: str) -> dict:
    """Charge and hydroxyl composition of the N-terminal window of ``seq``."""
    head = seq[:WINDOW]
    basic = sum(1 for a in head if a in BASIC)
    acidic = sum(1 for a in head if a in ACIDIC)
    first_acidic = next(
        (i + 1 for i, a in enumerate(seq[:WINDOW]) if a in ACIDIC), None
    )
    return {
        "length": len(seq),
        "nterm": head,
        "basic": basic,
        "acidic": acidic,
        "net_charge": basic - acidic,
        "hydroxyl": sum(1 for a in head if a in HYDROXYL),
        "first_acidic_position": first_acidic,
        # A presequence-like N-terminus: net positive and no acidic residue in the
        # first 15 residues, the part that is read by the TOM/TIM receptors.
        "presequence_like": (basic - acidic) >= 2
        and (first_acidic is None or first_acidic > 15),
    }


def main() -> None:
    release = PantherRelease(RELEASE_DB)
    tree = release.tree(FAMILY)
    seqs = release.sequences(FAMILY)
    an_of = tree.an_of

    clade_members: dict[str, set[str]] = {}
    for label, ptn in CLADES:
        an = an_of.get(ptn)
        clade_members[label] = set(tree.leaves_below(an)) if an else set()

    rows = []
    for an, node in sorted(tree.nodes.items()):
        if node.event != "LEAF":
            continue
        long_id = node.long_id
        seq = seqs.get(long_id)
        if not seq:
            continue
        clade = next(
            (label for label, _ in CLADES if an in clade_members[label]), "unplaced"
        )
        organism = long_id.split("|", 1)[0]
        accession = long_id.rsplit("UniProtKB=", 1)[-1] if "UniProtKB=" in long_id else ""
        rows.append(
            {"an": an, "ptn": tree.ptn_of.get(an, ""), "organism": organism,
             "accession": accession, "clade": clade, **profile(seq)}
        )

    by_clade: dict[str, dict] = {}
    for label, _ in CLADES:
        members = [r for r in rows if r["clade"] == label]
        if not members:
            continue
        like = [r for r in members if r["presequence_like"]]
        by_clade[label] = {
            "n": len(members),
            "presequence_like": len(like),
            "fraction": round(len(like) / len(members), 3),
            "median_net_charge": sorted(r["net_charge"] for r in members)[
                len(members) // 2
            ],
        }

    report = {
        "family": FAMILY,
        "panther_release": release.manifest().get("release", ""),
        "window": WINDOW,
        "leaves_scored": len(rows),
        "by_clade": by_clade,
        "leaves": sorted(rows, key=lambda r: (r["clade"], r["organism"])),
    }
    OUT.write_text(json.dumps(report, indent=1) + "\n")

    print(f"{FAMILY}: scored {len(rows)} leaves (N-terminal {WINDOW} residues)")
    for label, stats in by_clade.items():
        print(
            f"  {label:38s} {stats['presequence_like']:2d}/{stats['n']:2d} "
            f"presequence-like, median net charge {stats['median_net_charge']:+d}"
        )
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
