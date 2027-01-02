#!/usr/bin/env python3
"""Deterministic, non-circular sequence and phylogenetic survey of PANTHER:PTHR14432.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (zero GOA, zero PAINT,
zero UniProt flat files, and never reads `PTHR14432-review.yaml`).

Analyzes all 38 PANTHER 19.0 tree leaves across both vertebrate subfamilies:
- `PANTHER:PTHR14432:SF6` (`PTN002683569` / `AN1`, AZI2 / NAP1 clade, 20 leaves)
- `PANTHER:PTHR14432:SF2` (`PTN002683575` / `AN40`, TBKBP1 / SINTBAD clade, 18 leaves)

Quantifies:
1. MSA-column and full-sequence conservation of the N-terminal FIP200-interacting
   region (FIR) di-aliphatic motif (`I11`, `L12` in human `TBKBP1` `A7MCY6` and
   human `AZI2` `Q9H6S1`; MSA columns 10 and 11; 0-based).
2. MSA-column and full-sequence conservation of the central amphipathic
   TBK1/IKKepsilon-binding domain (`TBD`) four-helix-bundle interface residues
   anchored on human `TBKBP1` (`A7MCY6`: `Y298`, `L301`, `L308`, `Q315`, `L319`)
   and human `AZI2` (`Q9H6S1`: `Y223`, `L226`, `L233`, `Q240`, `L244`), corresponding
   to 0-based MSA columns 290, 293, 300, 307, and 311.
3. Central/C-terminal proline composition and C-terminal C2H2 UBZ1 ubiquitin-binding
   zinc finger (`C586`, `C589`, `H605`, `H609` in human `TBKBP1` `A7MCY6`; 0-based
   MSA columns 513, 516, 532, and 536; plus full-length sequence scan for
   `C-x(2)-C-x(15)-H-x(3)-H`), demonstrating clean subfamily-level presence in
   `PTHR14432:SF2` (`TBKBP1`/`SINTBAD`) vs complete absence in `PTHR14432:SF6` (`AZI2`/`NAP1`).

Writes `survey.tsv` in the same directory.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]

FAMILY_ID = "PTHR14432"
ANCHOR_TBKBP1_AN = "AN49"  # HUMAN|HGNC=30140|UniProtKB=A7MCY6
ANCHOR_AZI2_AN = "AN11"  # HUMAN|HGNC=24002|UniProtKB=Q9H6S1

TBKBP1_ANCHOR_POS = {
    "fir_1": 11,    # I11 (col 10)
    "fir_2": 12,    # L12 (col 11)
    "tbd_y": 298,   # Y298 (col 290; AZI2 Y223 / mouse Azi2 Y236)
    "tbd_l1": 301,  # L301 (col 293; AZI2 L226)
    "tbd_l2": 308,  # L308 (col 300; AZI2 L233)
    "tbd_q": 315,   # Q315 (col 307; AZI2 Q240 / mouse Azi2 Q253)
    "tbd_l3": 319,  # L319 (col 311; AZI2 L244 / mouse Azi2 L257)
    "ubz_c1": 586,  # C586 (col 513)
    "ubz_c2": 589,  # C589 (col 516)
    "ubz_h1": 605,  # H605 (col 532)
    "ubz_h2": 609,  # H609 (col 536)
}

UBZ_REGEX = re.compile(r"C..C.{15}H...H")
KINASE_CAT_REGEX = re.compile(r"[HY]RD[LI]K..N")


def parse_long_id(long_id: str) -> tuple[str, str, str]:
    """Extract (organism, gene_db_id, uniprot_acc) from PANTHER leaf long_id."""
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    gene_db = parts[1] if len(parts) > 1 else ""
    m = re.search(r"UniProtKB=(\S+)", long_id)
    acc = m.group(1) if m else ""
    return org, gene_db, acc


def descendants_leaves(tree, root_an: str) -> list[str]:
    """Return leaf AN IDs under root_an in deterministic tree preorder."""
    leaves: list[str] = []
    stack = [root_an]
    while stack:
        cur = stack.pop()
        if tree.is_leaf(cur):
            leaves.append(cur)
        else:
            for ch in reversed(tree.nodes[cur].children):
                stack.append(ch)
    return leaves


def format_site(msa_row: str, embedded: list[tuple[int, bool]] | None, col: int) -> str:
    """Format residue and 1-based full-sequence coordinate at 0-based MSA column."""
    aa = msa_row[col]
    if aa == "-" or embedded is None:
        return "-"
    pos, _ = embedded[col]
    if pos == 0:
        return "-"
    return f"{aa}{pos}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--sqlite",
        type=Path,
        default=Path(
            os.environ.get(
                "PANTHER_SQLITE",
                str(REPO_ROOT / ".cache/panther_release/PANTHER19.0.sqlite"),
            )
        ),
        help="Path to PANTHER19.0.sqlite.",
    )
    args = parser.parse_args()

    rel = PantherRelease(args.sqlite)
    tree = rel.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY_ID} not found in {args.sqlite}")
    msa = rel.alignment(FAMILY_ID)
    seqs = rel.sequences(FAMILY_ID)

    # Derive MSA columns strictly from the human TBKBP1 (AN49) anchor sequence in SQLite
    anchor_long = tree.nodes[ANCHOR_TBKBP1_AN].long_id
    anchor_emb = embed_row(msa[ANCHOR_TBKBP1_AN], seqs[anchor_long])
    cols: dict[str, int] = {}
    for key, pos in TBKBP1_ANCHOR_POS.items():
        c = column_of_position(anchor_emb, pos)
        if c is None:
            raise RuntimeError(f"Anchor position {key}={pos} unaligned in {ANCHOR_TBKBP1_AN}")
        cols[key] = c

    # Verify col alignment against human AZI2 (AN11) for shared FIR + TBD columns
    azi2_long = tree.nodes[ANCHOR_AZI2_AN].long_id
    azi2_emb = embed_row(msa[ANCHOR_AZI2_AN], seqs[azi2_long])
    assert column_of_position(azi2_emb, 11) == cols["fir_1"]
    assert column_of_position(azi2_emb, 12) == cols["fir_2"]
    assert column_of_position(azi2_emb, 223) == cols["tbd_y"]
    assert column_of_position(azi2_emb, 226) == cols["tbd_l1"]
    assert column_of_position(azi2_emb, 233) == cols["tbd_l2"]
    assert column_of_position(azi2_emb, 240) == cols["tbd_q"]
    assert column_of_position(azi2_emb, 244) == cols["tbd_l3"]

    rows: list[dict[str, str | int | float]] = []
    for an in descendants_leaves(tree, tree.root):
        node = tree.nodes[an]
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        org, gene_db, acc = parse_long_id(node.long_id)
        full_seq = seqs.get(node.long_id, "")
        msa_row = msa[an]
        emb = embed_row(msa_row, full_seq)

        # C-terminal half proline fraction (beyond TBD helix col 311 -> C-terminus)
        tbd_end_pos = emb[cols["tbd_l3"]][0] if emb is not None else 0
        cterm_tail = full_seq[tbd_end_pos:] if tbd_end_pos > 0 else ""
        cterm_len = len(cterm_tail)
        cterm_pro_frac = (
            round(cterm_tail.count("P") / cterm_len, 4) if cterm_len > 0 else 0.0
        )

        # Full-sequence UBZ C2H2 motif scan and canonical kinase catalytic-loop scan
        ubz_m = UBZ_REGEX.search(full_seq)
        ubz_full_hit = f"{ubz_m.start() + 1}-{ubz_m.end()}:{ubz_m.group(0)}" if ubz_m else "NONE"
        has_kinase_loop = "YES" if KINASE_CAT_REGEX.search(full_seq) else "NO"

        fir_intact = (
            msa_row[cols["fir_1"]] in "ILVM" and msa_row[cols["fir_2"]] in "ILVMF"
        )
        tbd_core_intact = (
            msa_row[cols["tbd_y"]] in "YF"
            and msa_row[cols["tbd_l1"]] in "LIVM"
            and msa_row[cols["tbd_l2"]] in "LIVMF"
            and msa_row[cols["tbd_q"]] in "QKRH"
            and msa_row[cols["tbd_l3"]] in "LIVMF"
        )
        ubz_msa_intact = (
            msa_row[cols["ubz_c1"]] == "C"
            and msa_row[cols["ubz_c2"]] == "C"
            and msa_row[cols["ubz_h1"]] == "H"
            and msa_row[cols["ubz_h2"]] == "H"
        )

        rows.append(
            {
                "an": an,
                "ptn": ptn,
                "subfamily": sf,
                "organism": org,
                "uniprot_acc": acc,
                "gene_db": gene_db,
                "seq_len": len(full_seq),
                "aligned_cols": len(msa_row.replace("-", "")),
                "fir_1_col10": format_site(msa_row, emb, cols["fir_1"]),
                "fir_2_col11": format_site(msa_row, emb, cols["fir_2"]),
                "fir_intact": "YES" if fir_intact else "NO",
                "tbd_y_col290": format_site(msa_row, emb, cols["tbd_y"]),
                "tbd_l1_col293": format_site(msa_row, emb, cols["tbd_l1"]),
                "tbd_l2_col300": format_site(msa_row, emb, cols["tbd_l2"]),
                "tbd_q_col307": format_site(msa_row, emb, cols["tbd_q"]),
                "tbd_l3_col311": format_site(msa_row, emb, cols["tbd_l3"]),
                "tbd_intact": "YES" if tbd_core_intact else "NO",
                "cterm_post_tbd_len": cterm_len,
                "cterm_pro_frac": f"{cterm_pro_frac:.4f}",
                "ubz_c1_col513": format_site(msa_row, emb, cols["ubz_c1"]),
                "ubz_c2_col516": format_site(msa_row, emb, cols["ubz_c2"]),
                "ubz_h1_col532": format_site(msa_row, emb, cols["ubz_h1"]),
                "ubz_h2_col536": format_site(msa_row, emb, cols["ubz_h2"]),
                "ubz_c2h2_intact": "YES" if ubz_msa_intact else "NO",
                "ubz_fullseq_motif": ubz_full_hit,
                "kinase_hrdlk_motif": has_kinase_loop,
            }
        )

    out_tsv = HERE / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    # Print summary counts to stdout for verification
    by_sf: dict[str, Counter[str]] = {}
    for r in rows:
        sf = str(r["subfamily"])
        c = by_sf.setdefault(sf, Counter())
        c["total"] += 1
        if r["fir_intact"] == "YES":
            c["fir_intact"] += 1
        if r["tbd_intact"] == "YES":
            c["tbd_intact"] += 1
        if r["ubz_c2h2_intact"] == "YES":
            c["ubz_msa_intact"] += 1
        if r["ubz_fullseq_motif"] != "NONE":
            c["ubz_regex"] += 1
    for sf, c in sorted(by_sf.items()):
        print(f"{sf}: {dict(c)}")


if __name__ == "__main__":
    main()
