#!/usr/bin/env python3
"""Non-circular sequence, topology, and MSA pocket conservation analysis of PANTHER:PTHR46376.

Reads ONLY the PANTHER 19.0 release tree, alignment, and full-length leaf sequences from
``.cache/panther_release/PANTHER19.0.sqlite`` (zero reads of GOA, PAINT, or UniProt
annotation/comment lines).

Quantifies across all 54 PTHR46376 reference-tree leaves:
1. Domain-chimerism split at pre-bilaterian duplication AN4 (PTN008707749):
   - Intracellular Kelch + BTB-BACK architecture in PTHR46376:SF1 (bilaterian tandem
     BTB1-BACK1-BTB2-BACK2 clade PTN000582095 vs pre-bilaterian single-BTB-BACK leaves)
   - Secreted/type-I transmembrane Attractin/Distracted clade (PTN008307710: SF2, SF3, SF4)
     with N-terminal signal-peptide hydropathy, disulfide-rich Cys-dense ectodomain,
     C-terminal single-pass TM helix hydropathy, and cytoplasmic MASRPF motif.
2. Complete absence (0/54 leaves) of canonical basic-region leucine-zipper (bZIP) DNA-binding
   motifs across the entire family, refuting the 1995 "leucine-zipper-like transcriptional
   regulator" name misnomer.
3. Exact MSA conservation of experimentally validated human LZTR1 (UniProtKB:Q8N653, sv=2)
   GDP-RAS/RIT1-binding Kelch-propeller pocket residues (Tyr119, Asn143, Asn230, Gly248,
   Arg283, Arg412), Kelch blade-fold Gly404 control, and BTB1/BACK2 CRL3-assembly residues
   (Arg466, Leu812).
"""

from __future__ import annotations

import csv
import re
import sqlite3
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY = "PTHR46376"
ANCHOR_AN = "AN52"  # HUMAN|HGNC=6742|UniProtKB=Q8N653

# Kyte-Doolittle hydropathy scale (pure sequence biophysics)
KD = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

# Canonical PROSITE PS00036 (BZIP_BASIC) / InterPro IPR004827 basic DNA-binding tract followed in-register
# by four heptad leucines (bZIP motif), positively validated on FOS/JUN/JUNB/CREB1/GCN4
BZIP_RE = re.compile(r"[KR].{1,3}[RKSAQ]N.{2}[SAQ]{2}.[RKTAENQ].R.[RK].{5,20}L.{6}L.{6}L.{6}L")
BZIP_POSITIVE_CONTROLS = ("P01100", "P05412", "P17275", "P16220", "P03069")

# Experimentally validated Q8N653 sites (PMID:30442766, PMID:30442762, PMID:30872527, PMID:40934300)
SITES = [
    ("Y119", 119, "Y"),
    ("N143", 143, "N"),
    ("N230", 230, "N"),
    ("G248", 248, "G"),
    ("R283", 283, "R"),
    ("G404", 404, "G"),
    ("R412", 412, "R"),
    ("R466", 466, "R"),
    ("L812", 812, "L"),
]
POCKET_LABELS = ("Y119", "N143", "N230", "G248", "R283", "R412")


def max_kd_window(seq: str, window: int = 19) -> tuple[float, int]:
    """Return (max mean Kyte-Doolittle hydropathy, 1-based start) across ``seq``."""
    if len(seq) < window:
        if not seq:
            return 0.0, 0
        mean_val = sum(KD.get(aa, 0.0) for aa in seq) / len(seq)
        return round(mean_val, 3), 1
    best_score = -99.0
    best_pos = 1
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, 0.0) for aa in sub) / window
        if score > best_score:
            best_score = score
            best_pos = i + 1
    return round(best_score, 3), best_pos


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    pr = PantherRelease(db_path)
    with sqlite3.connect(db_path) as con:
        for ctrl_acc in BZIP_POSITIVE_CONTROLS:
            row = con.execute(
                "SELECT family FROM leaf WHERE accession = ?", (ctrl_acc,)
            ).fetchone()
            assert row is not None, f"Positive-control bZIP accession {ctrl_acc} missing from {db_path}"
            ctrl_seqs = [
                s for lid, s in pr.sequences(row[0]).items() if f"UniProtKB={ctrl_acc}" in lid
            ]
            assert ctrl_seqs and BZIP_RE.search(ctrl_seqs[0]), (
                f"BZIP_RE failed positive control {ctrl_acc} ({row[0]})"
            )
    tree = pr.tree(FAMILY)
    assert tree is not None, f"{FAMILY} missing from {db_path}"
    msa = pr.alignment(FAMILY)
    seqs = pr.sequences(FAMILY)

    bilateria_sf1_leaves = set(tree.leaves_below("AN40"))  # PTN000582095
    attractin_clade_leaves = set(tree.leaves_below("AN5"))  # PTN008307710

    anchor_seq = seqs[tree.nodes[ANCHOR_AN].long_id]
    anchor_emb = embed_row(msa[ANCHOR_AN], anchor_seq)
    assert anchor_emb is not None

    site_cols: dict[str, int] = {}
    for label, pos, expected_aa in SITES:
        assert anchor_seq[pos - 1] == expected_aa, (
            f"Q8N653 position {pos} is {anchor_seq[pos - 1]}, expected {expected_aa}"
        )
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Q8N653 {label} not mapped to MSA column"
        site_cols[label] = col

    kelch_end_col = column_of_position(anchor_emb, 422)
    assert kelch_end_col is not None

    rows: list[dict[str, str | int | float]] = []
    for an in sorted(tree.leaves_below(tree.root), key=lambda x: int(x.removeprefix("AN"))):
        node = tree.nodes[an]
        leaf_id = parse_long_id(node.long_id)
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        seq = seqs.get(node.long_id, "")
        emb = embed_row(msa[an], seq) if seq and an in msa else None

        if an in bilateria_sf1_leaves:
            clade_group = "SF1_Bilateria"
        elif an in attractin_clade_leaves:
            clade_group = f"{sf.split(':')[-1]}_Attractin_clade"
        else:
            clade_group = "SF1_PreBilateria"

        # N-terminal signal-peptide h-region window (residues 1..90, 12-aa window;
        # mammalian ATRN carries an extended ~84-aa signal peptide with h-core at aa 62..78)
        nt_kd, nt_pos = max_kd_window(seq[:90], window=12)

        # Find end of aligned Kelch propeller in this protein to measure C-terminal region
        kelch_end_pos = 0
        if emb is not None:
            for c in range(kelch_end_col, -1, -1):
                if emb[c][0] > 0:
                    kelch_end_pos = emb[c][0]
                    break
        post_kelch_seq = seq[kelch_end_pos:] if kelch_end_pos > 0 else ""
        post_kelch_len = len(post_kelch_seq)

        # C-terminal single-pass TM window (last 200 aa of protein, 19-aa window)
        ct_tail_start = max(kelch_end_pos, len(seq) - 200)
        ct_kd, ct_rel_pos = max_kd_window(seq[ct_tail_start:], window=19)
        ct_pos = (ct_tail_start + ct_rel_pos) if ct_rel_pos > 0 else 0

        # Cysteine content across N-terminal/central region (up to C-terminal TM or full protein)
        ecto_end = ct_pos - 1 if (an in attractin_clade_leaves and ct_kd >= 2.0 and ct_pos > 100) else len(seq)
        ecto_region = seq[:ecto_end]
        cys_count = ecto_region.count("C")
        cys_pct = round(100.0 * cys_count / len(ecto_region), 2) if ecto_region else 0.0

        has_masrpf = "MASRPF" in seq[max(0, len(seq) - 250) :]
        has_bzip = bool(BZIP_RE.search(seq))

        site_cells: dict[str, str] = {}
        pocket_matches = 0
        for label, _, expected_aa in SITES:
            col = site_cols[label]
            aa = msa[an][col] if an in msa else "-"
            pos_in_leaf = emb[col][0] if (emb is not None and aa != "-") else 0
            site_cells[label] = f"{aa}{pos_in_leaf}" if pos_in_leaf > 0 else "-"
            if label in POCKET_LABELS and aa == expected_aa:
                pocket_matches += 1

        rows.append({
            "an_id": an,
            "ptn_id": ptn,
            "subfamily": sf,
            "clade_group": clade_group,
            "organism": leaf_id.organism,
            "gene_id": f"{leaf_id.db}:{leaf_id.gene_id}",
            "uniprot": leaf_id.accession,
            "seq_len": len(seq),
            "kelch_end_pos": kelch_end_pos,
            "post_kelch_len": post_kelch_len,
            "nt_sp_kd12": nt_kd,
            "nt_sp_start": nt_pos,
            "ct_tm_kd19": ct_kd,
            "ct_tm_start": ct_pos,
            "cys_count": cys_count,
            "cys_pct": cys_pct,
            "has_masrpf": int(has_masrpf),
            "has_bzip": int(has_bzip),
            "ras_pocket_6": pocket_matches,
            **site_cells,
        })

    out_tsv = here / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    # Print summary statistics for RESULTS.md verification
    by_group: dict[str, list[dict[str, str | int | float]]] = {}
    for r in rows:
        by_group.setdefault(str(r["clade_group"]), []).append(r)
    for grp, grp_rows in sorted(by_group.items()):
        lens = [int(r["seq_len"]) for r in grp_rows]
        sp_hits = sum(1 for r in grp_rows if float(r["nt_sp_kd12"]) >= 1.8)
        tm_hits = sum(1 for r in grp_rows if float(r["ct_tm_kd19"]) >= 2.0)
        masrpf_hits = sum(int(r["has_masrpf"]) for r in grp_rows)
        bzip_hits = sum(int(r["has_bzip"]) for r in grp_rows)
        mean_cys = sum(float(r["cys_pct"]) for r in grp_rows) / len(grp_rows)
        pockets = [int(r["ras_pocket_6"]) for r in grp_rows]
        print(
            f"{grp:22s}: n={len(grp_rows):2d}, len={min(lens)}-{max(lens)} aa, "
            f"SP(>=1.8)={sp_hits}/{len(grp_rows)}, C-TM(>=2.0)={tm_hits}/{len(grp_rows)}, "
            f"mean_Cys={mean_cys:.2f}%, MASRPF={masrpf_hits}/{len(grp_rows)}, "
            f"bZIP={bzip_hits}/{len(grp_rows)}, RAS_pocket={min(pockets)}-{max(pockets)}/6"
        )


if __name__ == "__main__":
    main()
