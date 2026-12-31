#!/usr/bin/env python3
"""Non-circular sequence, catalytic-triad, and S1-pocket survey of PANTHER family PTHR24271.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (tree topology, node PTN/subfamily
assignments, family multiple-sequence alignment, and full-length leaf sequences). Does NOT
read any UniProt feature table, GOA file, PAINT TSV, or curated YAML review.

Outputs:
  - interpro/panther/PTHR24271/PTHR24271-bioinformatics/survey.tsv
  - stdout summary of catalytic triad conservation, pseudoprotease clades/leaves, and
    S1 specificity-pocket classes across all 519 leaves and 45 subfamilies.
"""

from __future__ import annotations

import csv
import sqlite3
import zlib
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_fasta,
    parse_long_id,
)

DB_PATH = Path(".cache/panther_release/PANTHER19.0.sqlite")
OUT_DIR = Path("interpro/panther/PTHR24271/PTHR24271-bioinformatics")
FAMILY = "PTHR24271"

# Anchor sequence: human CFD (P00746) in PANTHER19.0.sqlite full-length sequences.
# Canonical S1A catalytic triad in P00746 precursor numbering (verified purely by sequence motif):
#   His66  (in ...AAHCL... motif, chymotrypsinogen His57)
#   Asp114 (in ...YDVAL... motif, chymotrypsinogen Asp102)
#   Asp202 (S1 specificity pocket bottom, 6 residues before catalytic Ser208; chymotrypsinogen Asp189)
#   Gly206 (oxyanion hole, 2 residues before catalytic Ser208; chymotrypsinogen Gly193)
#   Ser208 (in ...GDSGGPL... motif, chymotrypsinogen Ser195)
ANCHOR_ACC = "P00746"
ANCHOR_SITES = {
    "his57": 66,
    "asp102": 114,
    "s1_189": 202,
    "gly193": 206,
    "ser195": 208,
}


def classify_s1(s1_aa: str, motif_around_s1: str) -> str:
    if s1_aa == "-":
        return "GAP"
    if s1_aa == "D":
        return "TRYPTASE_D189"
    if s1_aa == "E":
        return "ACIDIC_E189"
    if s1_aa in ("S", "G", "A", "T", "N"):
        return f"HYDROPHOBIC_OR_ASP_POCKET_{s1_aa}189"
    return f"OTHER_{s1_aa}189"


def main() -> None:
    rel = PantherRelease(DB_PATH)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"{FAMILY} not found in {DB_PATH}"
    msa = rel.alignment(FAMILY)
    seqs = rel.sequences(FAMILY)

    # Locate anchor leaf P00746
    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None, f"Anchor {ANCHOR_ACC} not found in {FAMILY}"
    anchor_long = tree.nodes[anchor_an].long_id
    anchor_seq = seqs[anchor_long]
    anchor_row = msa[anchor_an]
    anchor_emb = embed_row(anchor_row, anchor_seq)
    assert anchor_emb is not None, "Failed to embed anchor row onto full sequence"

    # Verify anchor residues directly against full sequence in SQLite
    expected_anchor_aa = {
        "his57": "H",
        "asp102": "D",
        "s1_189": "D",
        "gly193": "G",
        "ser195": "S",
    }
    cols: dict[str, int] = {}
    for name, pos in ANCHOR_SITES.items():
        actual_aa = anchor_seq[pos - 1]
        assert actual_aa == expected_anchor_aa[name], (
            f"Anchor {ANCHOR_ACC}:{pos} expected {expected_anchor_aa[name]}, got {actual_aa}"
        )
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Anchor {ANCHOR_ACC}:{pos} not aligned in MSA"
        cols[name] = col

    print(f"Anchor {ANCHOR_ACC} ({anchor_an}, len={len(anchor_seq)}) MSA columns (0-based):")
    for name, pos in ANCHOR_SITES.items():
        col = cols[name]
        print(f"  {name}: {ANCHOR_ACC}:{pos} ({anchor_seq[pos - 1]}) -> MSA col {col} (1-based col {col + 1})")

    leaves = tree.leaves_below(tree.root)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    survey_path = OUT_DIR / "survey.tsv"

    fieldnames = [
        "an",
        "ptn",
        "subfamily",
        "organism",
        "gene_id",
        "accession",
        "seq_len",
        "aligned_aa",
        "his57_aa",
        "his57_pos",
        "asp102_aa",
        "asp102_pos",
        "ser195_aa",
        "ser195_pos",
        "triad",
        "triad_status",
        "s1_189_aa",
        "s1_189_pos",
        "gly193_aa",
        "gly193_pos",
        "ser195_window",
    ]

    rows_out: list[dict[str, str | int]] = []
    sf_counts: dict[str, Counter] = defaultdict(Counter)
    sf_triads: dict[str, Counter] = defaultdict(Counter)
    sf_s1: dict[str, Counter] = defaultdict(Counter)
    leaf_status_by_an: dict[str, str] = {}

    for an in leaves:
        node = tree.nodes[an]
        lid = parse_long_id(node.long_id)
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        row = msa.get(an, "")
        full = seqs.get(node.long_id, "")
        emb = embed_row(row, full) if (row and full) else None
        aligned_aa = len(row) - row.count("-") if row else 0

        site_aa: dict[str, str] = {}
        site_pos: dict[str, int | str] = {}
        for name, col in cols.items():
            aa = row[col] if row and col < len(row) else "-"
            site_aa[name] = aa
            if emb is not None and aa != "-":
                pos, _ = emb[col]
                site_pos[name] = pos if pos > 0 else ""
            else:
                site_pos[name] = ""

        triad = f"{site_aa['his57']}-{site_aa['asp102']}-{site_aa['ser195']}"
        if triad == "H-D-S":
            status = "INTACT_HDS"
        elif "-" in (site_aa["his57"], site_aa["asp102"], site_aa["ser195"]):
            if len(full) < 200 or aligned_aa < 170:
                status = "TRUNCATED_OR_GAP"
            else:
                status = "GAP_AT_TRIAD_FULL_LEN"
        else:
            status = "SUBSTITUTED_PSEUDOPROTEASE"

        leaf_status_by_an[an] = status
        sf_counts[sf][status] += 1
        sf_triads[sf][triad] += 1
        sf_s1[sf][site_aa["s1_189"]] += 1

        s_pos = site_pos["ser195"]
        if isinstance(s_pos, int) and full:
            w_start = max(0, s_pos - 4)
            w_end = min(len(full), s_pos + 4)
            window = full[w_start:w_end]
        else:
            window = ""

        rows_out.append(
            {
                "an": an,
                "ptn": ptn,
                "subfamily": sf,
                "organism": lid.organism,
                "gene_id": lid.gene_id,
                "accession": lid.accession,
                "seq_len": len(full),
                "aligned_aa": aligned_aa,
                "his57_aa": site_aa["his57"],
                "his57_pos": site_pos["his57"],
                "asp102_aa": site_aa["asp102"],
                "asp102_pos": site_pos["asp102"],
                "ser195_aa": site_aa["ser195"],
                "ser195_pos": site_pos["ser195"],
                "triad": triad,
                "triad_status": status,
                "s1_189_aa": site_aa["s1_189"],
                "s1_189_pos": site_pos["s1_189"],
                "gly193_aa": site_aa["gly193"],
                "gly193_pos": site_pos["gly193"],
                "ser195_window": window,
            }
        )

    with survey_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows_out)

    total_status = Counter(r["triad_status"] for r in rows_out)
    print(f"\nWrote {len(rows_out)} leaves to {survey_path}")
    print("Overall triad status counts:", dict(total_status))

    print("\n--- ALL NON-INTACT LEAVES ---")
    for r in rows_out:
        if r["triad_status"] != "INTACT_HDS":
            print(
                f"  {r['subfamily']:16s} {r['an']:6s} {r['ptn']:13s} {r['organism']:6s} "
                f"{r['accession']:10s} len={r['seq_len']:3d} aln={r['aligned_aa']:3d} "
                f"triad={r['triad']} ({r['his57_pos']}/{r['asp102_pos']}/{r['ser195_pos']}) "
                f"S1={r['s1_189_aa']}{r['s1_189_pos']} status={r['triad_status']} win={r['ser195_window']}"
            )

    print("\n--- HUMAN, MOUSE, AND RAT LEAVES IN PTHR24271 ---")
    for r in rows_out:
        if r["organism"] in ("HUMAN", "MOUSE", "RAT"):
            print(
                f"  {r['organism']:5s} {r['accession']:10s} {r['gene_id']:14s} {r['subfamily']:16s} "
                f"{r['ptn']:13s} len={r['seq_len']:3d} "
                f"H={r['his57_aa']}{r['his57_pos']} D={r['asp102_aa']}{r['asp102_pos']} "
                f"S={r['ser195_aa']}{r['ser195_pos']} ({r['triad']}) S1={r['s1_189_aa']}{r['s1_189_pos']}"
            )

    print("\n--- SUBFAMILY SUMMARY (45 subfamilies) ---")
    for sf in sorted(sf_counts.keys(), key=lambda s: int(s.split(":SF")[1]) if ":SF" in s else 0):
        c = sf_counts[sf]
        tot = sum(c.values())
        # Find subfamily clade root PTN(s)
        roots = [
            an
            for an, n in tree.nodes.items()
            if tree.subfamily_of.get(an) == sf
            and (n.parent is None or tree.subfamily_of.get(n.parent) != sf)
        ]
        root_ptns = [tree.ptn_of.get(r, r) for r in roots]
        print(
            f"  {sf:16s} leaves={tot:3d} roots={','.join(root_ptns):28s} "
            f"triads={dict(sf_triads[sf])} S1={dict(sf_s1[sf])}"
        )

    # Identify maximal clades where ALL leaves lack INTACT_HDS
    print("\n--- MAXIMAL NON-HDS CLADES IN TREE ---")
    for an, node in tree.nodes.items():
        sub_leaves = tree.leaves_below(an)
        if all(leaf_status_by_an[lf] != "INTACT_HDS" for lf in sub_leaves):
            parent = node.parent
            if parent is None or not all(
                leaf_status_by_an[lf] != "INTACT_HDS" for lf in tree.leaves_below(parent)
            ):
                ptn = tree.ptn_of.get(an, an)
                sf = tree.subfamily_of.get(an, "")
                post, pre = tree.taxon_bounds(an)
                accs = [parse_long_id(tree.nodes[lf].long_id).accession for lf in sub_leaves]
                orgs = [parse_long_id(tree.nodes[lf].long_id).organism for lf in sub_leaves]
                triads = [
                    next(r["triad"] for r in rows_out if r["an"] == lf)
                    for lf in sub_leaves
                ]
                print(
                    f"  {ptn} ({an}, sf={sf}, event={node.event}, taxon={node.taxon or f'{post}->{pre}'}, "
                    f"leaves={len(sub_leaves)}): orgs={orgs} accs={accs} triads={Counter(triads)}"
                )


if __name__ == "__main__":
    main()
