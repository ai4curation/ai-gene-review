#!/usr/bin/env python3
"""Non-circular phylogenetic and motif survey of PANTHER family PTHR24241.

Reads ONLY the local PANTHER 19.0 release database
(`.cache/panther_release/PANTHER19.0.sqlite`: family Newick tree, persistent PTN
node table, Tree_MSF multiple sequence alignment, and full-length leaf sequences)
and writes `survey.tsv` in the same directory.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    FamilyTree,
    PantherRelease,
    embed_row,
)

FAMILY_ID = "PTHR24241"

# 0-based MSA column indices in PTHR24241.AN.fasta (308 columns total)
MOTIF_COLUMNS = {
    "tm1_150": 29,        # Class A GPCR TM1 N1.50
    "tm2_250": 56,        # Class A GPCR TM2 D2.50 allosteric Na+ pocket
    "tm3_cys325": 83,     # Extracellular disulfide Cys3.25
    "tm3_349": 107,       # DRY motif position 3.49 (D/E)
    "tm3_arg350": 108,    # DRY motif position 3.50 (R)
    "tm3_351": 109,       # DRY motif position 3.51 (Y/W/C/S/H/F)
    "ecl2_cys4550": 151,  # Extracellular disulfide Cys45.50
    "tm6_647": 225,       # CWxP motif position 6.47
    "tm6_648": 226,       # CWxP motif position 6.48 (W/Y toggle)
    "tm6_pro650": 228,    # CWxP motif position 6.50 (P kink)
    "tm7_749": 262,       # NPxxY motif position 7.49 (N/D/S/H)
    "tm7_750": 263,       # NPxxY motif position 7.50 (P/T)
    "tm7_tyr753": 266,    # NPxxY motif position 7.53 (Y/F)
}

MODEL_ORGS = ("HUMAN", "MOUSE", "RAT", "DANRE", "DROME", "CAEEL", "OCTVU")


def subfamily_roots(tree: FamilyTree, subfamily: str) -> list[str]:
    """Return highest AN node(s) assigned to `subfamily` in `tree`."""
    roots: list[str] = []
    for an, sf in tree.subfamily_of.items():
        if sf != subfamily:
            continue
        parent = tree.nodes[an].parent
        if parent is None or tree.subfamily_of.get(parent) != subfamily:
            roots.append(an)
    return sorted(roots, key=lambda a: (tree.depth(a), a))


def format_distribution(counts: Counter[str]) -> str:
    """Summarize residue distribution as `AA:count` tokens."""
    if not counts:
        return "-"
    return ",".join(f"{aa}:{n}" for aa, n in counts.most_common(4))


def main() -> int:
    repo_root = Path(__file__).resolve().parents[4]
    db_path = repo_root / DEFAULT_DB
    rel = PantherRelease(db_path)

    tree = rel.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {db_path}")
    msa = rel.alignment(FAMILY_ID)
    full_seqs = rel.sequences(FAMILY_ID)

    sf_leaves: dict[str, list[str]] = defaultdict(list)
    for an in tree.leaves_below(tree.root):
        sf_leaves[tree.subfamily_of.get(an, "")].append(an)

    out_path = Path(__file__).resolve().parent / "survey.tsv"
    fieldnames = [
        "subfamily_id",
        "leaf_count",
        "clade_root_ptns",
        "monophyletic",
        "human_members",
        "model_members",
        "tm1_150_dist",
        "tm2_250_dist",
        "disulfide_c325_c4550_intact",
        "tm3_dry_triads",
        "tm6_648_dist",
        "tm6_pro650_dist",
        "tm7_npxxy_patterns",
        "representative_positions",
    ]

    rows: list[dict[str, str]] = []
    for sf, ans in sorted(sf_leaves.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        roots = subfamily_roots(tree, sf)
        root_ptns = [f"PANTHER:{tree.ptn_of[r]}" for r in roots if r in tree.ptn_of]
        # Monophyletic when a single clade root's descendant leaves equal the subfamily's leaves
        mono = (
            len(roots) == 1
            and set(tree.leaves_below(roots[0])) == set(ans)
        )

        humans: list[str] = []
        models: list[str] = []
        rep_an: str | None = None
        for an in ans:
            lid = tree.leaf(an)
            if lid.organism == "HUMAN":
                humans.append(f"UniProtKB:{lid.accession}")
                if rep_an is None:
                    rep_an = an
            elif lid.organism in MODEL_ORGS:
                models.append(f"{lid.organism}:{lid.accession}")
                if rep_an is None:
                    rep_an = an
        if rep_an is None:
            rep_an = ans[0]

        c_tm1: Counter[str] = Counter()
        c_tm2: Counter[str] = Counter()
        disulfide_ok = 0
        triads: Counter[str] = Counter()
        c_648: Counter[str] = Counter()
        c_650: Counter[str] = Counter()
        npxxy: Counter[str] = Counter()

        for an in ans:
            aln = msa.get(an, "")
            if not aln:
                continue
            r150 = aln[MOTIF_COLUMNS["tm1_150"]]
            r250 = aln[MOTIF_COLUMNS["tm2_250"]]
            c1 = aln[MOTIF_COLUMNS["tm3_cys325"]]
            c2 = aln[MOTIF_COLUMNS["ecl2_cys4550"]]
            d349 = aln[MOTIF_COLUMNS["tm3_349"]]
            r350 = aln[MOTIF_COLUMNS["tm3_arg350"]]
            y351 = aln[MOTIF_COLUMNS["tm3_351"]]
            w648 = aln[MOTIF_COLUMNS["tm6_648"]]
            p650 = aln[MOTIF_COLUMNS["tm6_pro650"]]
            n749 = aln[MOTIF_COLUMNS["tm7_749"]]
            p750 = aln[MOTIF_COLUMNS["tm7_750"]]
            y753 = aln[MOTIF_COLUMNS["tm7_tyr753"]]

            if r150 != "-":
                c_tm1[r150] += 1
            if r250 != "-":
                c_tm2[r250] += 1
            if c1 == "C" and c2 == "C":
                disulfide_ok += 1
            if "-" not in (d349, r350, y351):
                triads[f"{d349}{r350}{y351}"] += 1
            if w648 != "-":
                c_648[w648] += 1
            if p650 != "-":
                c_650[p650] += 1
            if "-" not in (n749, p750, y753):
                npxxy[f"{n749}{p750}xx{y753}"] += 1

        rep_coords = "-"
        rep_long = tree.nodes[rep_an].long_id
        rep_lid = tree.leaf(rep_an)
        if rep_an in msa and rep_long in full_seqs:
            emb = embed_row(msa[rep_an], full_seqs[rep_long])
            if emb is not None:
                parts = []
                for label, col in (
                    ("2.50", MOTIF_COLUMNS["tm2_250"]),
                    ("3.25", MOTIF_COLUMNS["tm3_cys325"]),
                    ("3.50", MOTIF_COLUMNS["tm3_arg350"]),
                    ("45.50", MOTIF_COLUMNS["ecl2_cys4550"]),
                    ("6.48", MOTIF_COLUMNS["tm6_648"]),
                    ("6.50", MOTIF_COLUMNS["tm6_pro650"]),
                    ("7.49", MOTIF_COLUMNS["tm7_749"]),
                    ("7.53", MOTIF_COLUMNS["tm7_tyr753"]),
                ):
                    pos, _ = emb[col]
                    aa = full_seqs[rep_long][pos - 1] if pos > 0 else "-"
                    parts.append(f"{label}={aa}{pos}")
                rep_coords = f"{rep_lid.organism}:{rep_lid.accession}(" + ",".join(parts) + ")"

        rows.append(
            {
                "subfamily_id": f"PANTHER:{sf}",
                "leaf_count": str(len(ans)),
                "clade_root_ptns": ";".join(root_ptns),
                "monophyletic": "true" if mono else "false",
                "human_members": ";".join(humans) if humans else "-",
                "model_members": ";".join(models[:6]) if models else "-",
                "tm1_150_dist": format_distribution(c_tm1),
                "tm2_250_dist": format_distribution(c_tm2),
                "disulfide_c325_c4550_intact": f"{disulfide_ok}/{len(ans)}",
                "tm3_dry_triads": format_distribution(triads),
                "tm6_648_dist": format_distribution(c_648),
                "tm6_pro650_dist": format_distribution(c_650),
                "tm7_npxxy_patterns": format_distribution(npxxy),
                "representative_positions": rep_coords,
            }
        )

    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} subfamilies ({len(msa)} leaves) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
