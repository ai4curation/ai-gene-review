#!/usr/bin/env python3
"""Deterministic non-circular sequence and motif survey of PANTHER family PTHR46102 (AXIN).

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (zero network calls, zero reads from
curated YAML reviews, panther.obo, or member index files). Maps the 5 conserved scaffold
modules of human AXIN1 (UniProtKB:O15169, 862 aa) onto all 59 leaves of the PTHR46102 tree
via exact alignment-row embedding into each leaf's full-length sequence, writes `survey.tsv`,
and prints subfamily summary statistics to stdout.
"""

from __future__ import annotations

import csv
import pathlib
import sqlite3
import zlib
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
SQLITE_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
OUT_TSV = HERE / "survey.tsv"

FAMILY_ID = "PTHR46102"
ANCHOR_ACC = "O15169"

# 1-based positions in human AXIN1 (UniProtKB:O15169, 862 aa, sequence version 2):
# 1. N-terminal Tankyrase-binding motif (22-RPPVPGE-28)
TBD_POSITIONS = (22, 23, 24, 25, 26, 27, 28)
# 2. RGS APC-binding domain core / groove (W85, F119, Y145, F182, D183)
RGS_POSITIONS = (85, 119, 145, 182, 183)
# 3. GSK3B-binding amphipathic alpha-helix (P385, F388, L392, I393, R395, L396, V399)
GSK3_POSITIONS = (385, 388, 392, 393, 395, 396, 399)
# 4. Beta-catenin-binding helix (I470, L471, D472, H474, V475, R477)
BCAT_POSITIONS = (470, 471, 472, 474, 475, 477)
# 5. C-terminal DIX head-to-tail polymerization interface (Y787, F789, Y822, F824, V835, E838, E839)
DIX_POSITIONS = (787, 789, 822, 824, 835, 838, 839)


def unpack_fasta(blob: bytes) -> dict[str, str]:
    text = zlib.decompress(blob).decode()
    records: dict[str, list[str]] = {}
    current: list[str] | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            current = records.setdefault(line[1:].strip(), [])
        elif current is not None:
            current.append(line)
    return {k: "".join(v) for k, v in records.items()}


def parse_tree_leaves(tree_text: str) -> list[tuple[str, str, str, str]]:
    """Return ordered `(an, organism, gene_db_id, accession)` from a PANTHER .tree string."""
    lines = tree_text.strip().splitlines()
    newick = lines[0]
    an_order: list[str] = []
    idx = 0
    n = len(newick)
    while idx < n:
        if newick[idx : idx + 2] == "AN" and (idx == 0 or newick[idx - 1] in "(,"):
            end = idx + 2
            while end < n and newick[end].isdigit():
                end += 1
            an_order.append(newick[idx:end])
            idx = end
        else:
            idx += 1

    long_map: dict[str, str] = {}
    for line in lines[1:]:
        an, _, rest = line.strip().rstrip(";").partition(":")
        if an and rest:
            long_map[an] = rest

    leaves: list[tuple[str, str, str, str]] = []
    for an in an_order:
        long_id = long_map.get(an, "")
        if not long_id:
            continue
        parts = long_id.split("|")
        org = parts[0]
        gene_db_id = ""
        acc = ""
        for p in parts[1:]:
            k, _, v = p.partition("=")
            if k == "UniProtKB":
                acc = v
            elif not gene_db_id:
                gene_db_id = f"{k}:{v}"
        leaves.append((an, org, gene_db_id, acc))
    return leaves


def embed_row(row: str, full: str) -> list[int]:
    """Map 0-based MSA column -> 1-based position in `full` (0 for gap)."""
    residues = [c for c in row if c != "-"]
    positions: list[int] = []
    cursor = 0
    for ch in residues:
        if ch == "X":
            nxt = cursor
        else:
            nxt = full.find(ch.upper(), cursor)
        if nxt < 0:
            raise ValueError("MSA row is not a subsequence of full sequence")
        cursor = nxt + 1
        positions.append(cursor)
    col_map: list[int] = []
    r_idx = 0
    for ch in row:
        if ch == "-":
            col_map.append(0)
        else:
            col_map.append(positions[r_idx])
            r_idx += 1
    return col_map


def format_site(full: str, col_map: list[int], cols: list[int]) -> tuple[str, str]:
    """Return `(compact_string, coord_tokens)` for mapped MSA columns."""
    chars: list[str] = []
    tokens: list[str] = []
    for col in cols:
        pos = col_map[col]
        if pos == 0:
            chars.append("-")
            tokens.append("-")
        else:
            aa = full[pos - 1]
            chars.append(aa)
            tokens.append(f"{aa}{pos}")
    return "".join(chars), ",".join(tokens)


def main() -> None:
    con = sqlite3.connect(f"file:{SQLITE_PATH}?mode=ro", uri=True)
    row = con.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?",
        (FAMILY_ID,),
    ).fetchone()
    if row is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {SQLITE_PATH}")
    tree_text = zlib.decompress(row[0]).decode()
    msa = unpack_fasta(row[1])
    seqs_by_long = unpack_fasta(row[2])
    node_meta = {
        an: (ptn, sf)
        for an, ptn, sf in con.execute(
            "SELECT an, ptn, subfamily FROM node WHERE family = ?",
            (FAMILY_ID,),
        )
    }
    con.close()

    seqs_by_acc: dict[str, str] = {}
    for long_id, seq in seqs_by_long.items():
        for part in long_id.split("|")[1:]:
            if part.startswith("UniProtKB="):
                seqs_by_acc[part.split("=", 1)[1]] = seq

    leaves = parse_tree_leaves(tree_text)
    anchor_an = next(an for an, _, _, acc in leaves if acc == ANCHOR_ACC)
    anchor_seq = seqs_by_acc[ANCHOR_ACC]
    anchor_map = embed_row(msa[anchor_an], anchor_seq)
    pos_to_col = {pos: col for col, pos in enumerate(anchor_map) if pos > 0}

    tbd_cols = [pos_to_col[p] for p in TBD_POSITIONS]
    rgs_cols = [pos_to_col[p] for p in RGS_POSITIONS]
    gsk3_cols = [pos_to_col[p] for p in GSK3_POSITIONS]
    bcat_cols = [pos_to_col[p] for p in BCAT_POSITIONS]
    dix_cols = [pos_to_col[p] for p in DIX_POSITIONS]

    anchor_aligned = sum(1 for c in msa[anchor_an] if c != "-")

    records: list[dict[str, str]] = []
    sf_counts: Counter[str] = Counter()
    tbd_intact_by_sf: Counter[str] = Counter()
    gsk3_l396_intact = 0
    rgs_f182_intact = 0
    bcat_core_intact = 0
    dix_f824_intact = 0

    for an, org, gene_db_id, acc in leaves:
        ptn, sf = node_meta.get(an, ("", ""))
        full = seqs_by_acc[acc]
        row_str = msa[an]
        col_map = embed_row(row_str, full)

        shared = sum(1 for a, b in zip(msa[anchor_an], row_str) if a != "-" and b != "-")
        ident = sum(1 for a, b in zip(msa[anchor_an], row_str) if a != "-" and a == b)
        pct_id = (100.0 * ident / shared) if shared else 0.0
        cov_anchor = (100.0 * shared / anchor_aligned) if anchor_aligned else 0.0

        tbd_str, tbd_coords = format_site(full, col_map, tbd_cols)
        rgs_str, rgs_coords = format_site(full, col_map, rgs_cols)
        gsk3_str, gsk3_coords = format_site(full, col_map, gsk3_cols)
        bcat_str, bcat_coords = format_site(full, col_map, bcat_cols)
        dix_str, dix_coords = format_site(full, col_map, dix_cols)

        # Canonical Tankyrase-binding motif check: R at pos1, P at pos2, P at pos5, G at pos6
        has_tbd = (
            len(tbd_str) == 7
            and tbd_str[0] == "R"
            and tbd_str[1] == "P"
            and tbd_str[4] in ("P", "L")
            and tbd_str[5] == "G"
        )
        has_rgs_f182 = rgs_str[3] == "F"
        has_gsk3_l396 = gsk3_str[5] == "L" and gsk3_str[2] in ("L", "I")
        has_bcat = bcat_str[1] in ("L", "M") and bcat_str[2] in ("D", "E") and bcat_str[3] in ("H", "Y")
        has_dix_f824 = dix_str[3] == "F" and dix_str[2] in ("Y", "F", "L")

        sf_counts[sf] += 1
        if has_tbd:
            tbd_intact_by_sf[sf] += 1
        if has_rgs_f182:
            rgs_f182_intact += 1
        if has_gsk3_l396:
            gsk3_l396_intact += 1
        if has_bcat:
            bcat_core_intact += 1
        if has_dix_f824:
            dix_f824_intact += 1

        records.append(
            {
                "an_id": an,
                "ptn_id": ptn,
                "subfamily": sf,
                "organism": org,
                "gene_id": gene_db_id,
                "uniprot": acc,
                "seq_len": str(len(full)),
                "starts_with_met": "yes" if full.startswith("M") else "no",
                "aligned_cols_vs_O15169": str(shared),
                "anchor_cov_pct": f"{cov_anchor:.1f}",
                "pct_id_vs_O15169": f"{pct_id:.1f}",
                "has_tbd_motif": "yes" if has_tbd else "no",
                "tbd_motif": tbd_str,
                "tbd_coords": tbd_coords,
                "rgs_core": rgs_str,
                "rgs_coords": rgs_coords,
                "gsk3_helix": gsk3_str,
                "gsk3_coords": gsk3_coords,
                "bcat_helix": bcat_str,
                "bcat_coords": bcat_coords,
                "dix_interface": dix_str,
                "dix_coords": dix_coords,
            }
        )

    fieldnames = list(records[0].keys())
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

    print(f"Total leaves surveyed: {len(records)}")
    for sf in sorted(sf_counts):
        print(f"  {sf}: {sf_counts[sf]} leaves (TBD motif intact: {tbd_intact_by_sf[sf]}/{sf_counts[sf]})")
    print(f"RGS F182 invariant: {rgs_f182_intact}/{len(records)}")
    print(f"GSK3 helix L392(L/I)+L396(L) intact: {gsk3_l396_intact}/{len(records)}")
    print(f"Beta-catenin helix [LM]-[DE]-[HY] intact: {bcat_core_intact}/{len(records)}")
    print(f"DIX M2 loop [YFL]-x-F824 intact: {dix_f824_intact}/{len(records)}")


if __name__ == "__main__":
    main()
