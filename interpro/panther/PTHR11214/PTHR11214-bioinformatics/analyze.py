#!/usr/bin/env python3
"""Non-circular sequence and clade architecture survey of PANTHER family PTHR11214.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (tree, MSA, full-length
sequences, and node/subfamily assignments) using the Python standard library.
Does not read GO annotations, PAINT files, UniProt flatfiles, or review YAMLs.
"""

from __future__ import annotations

import collections
import csv
import pathlib
import sqlite3
import zlib

FAMILY = "PTHR11214"
DB_REL = pathlib.Path(".cache/panther_release/PANTHER19.0.sqlite")
OUT_DIR = pathlib.Path("interpro/panther/PTHR11214/PTHR11214-bioinformatics")

# Kyte-Doolittle hydropathy scale for N-terminal signal-anchor scanning (residues 1..60)
KD = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5, "M": 1.9, "A": 1.8,
    "G": -0.4, "T": -0.7, "S": -0.8, "W": -0.9, "Y": -1.3, "P": -1.6,
    "H": -3.2, "E": -3.5, "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}

# Conserved MSA columns in PTHR11214 (1-based across the 229-column HMM alignment):
#   cols 119..121 = GT-A metal-coordinating DxD motif (B3GALT6 Q96L58 156-DDD-158; B3GALNT2 Q8NCR0 356-DDD-358)
#   col  160      = Dimerization-loop Cys position in vertebrate SF3 B3GALT6 (Q96L58 C206)
#   cols 197..199 = Inverting catalytic-base motif xED/xDD (Q96L58 241-EDV-243; B3GNT5 Q9BYG0 282-DDV-284)
COL_DXD_1 = 119
COL_DXD_2 = 120
COL_DXD_3 = 121
COL_DIMER = 160
COL_CAT_PRE = 197
COL_CAT_BASE = 198
COL_CAT_POST = 199


def parse_fasta(text: str) -> dict[str, str]:
    rows: dict[str, list[str]] = {}
    cur: list[str] | None = None
    for line in text.splitlines():
        if line.startswith(">"):
            cur = rows.setdefault(line[1:].strip(), [])
        elif cur is not None:
            cur.append(line.strip())
    return {k: "".join(v) for k, v in rows.items()}


def parse_leaf_long_ids(tree_text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in tree_text.strip().splitlines()[1:]:
        line = line.strip().rstrip(";")
        if line:
            an, _, lid = line.partition(":")
            out[an] = lid
    return out


def embed_row(row: str, full: str) -> list[tuple[int, bool]] | None:
    residues = [c for c in row if c != "-"]
    left: list[int] = []
    cur = 0
    for r in residues:
        if r != "X":
            cur = full.find(r, cur)
        if cur < 0 or cur >= len(full):
            return None
        cur += 1
        left.append(cur)
    right: list[int] = []
    cur = len(full)
    for r in reversed(residues):
        cur = cur - 1 if r == "X" else full.rfind(r, 0, cur)
        right.append(cur + 1)
    right.reverse()
    out: list[tuple[int, bool]] = []
    idx = 0
    for ch in row:
        if ch == "-":
            out.append((0, True))
        else:
            out.append((left[idx], left[idx] == right[idx]))
            idx += 1
    return out


def max_nt_hydropathy(seq: str, limit: int = 60, window: int = 19) -> tuple[float, int]:
    nt = seq[:limit]
    if len(nt) < window:
        if not nt:
            return (-9.9, 0)
        vals = [KD.get(c, 0.0) for c in nt]
        return (round(sum(vals) / len(vals), 3), 1)
    best_score = -9.9
    best_pos = 0
    for i in range(len(nt) - window + 1):
        sub = nt[i : i + window]
        score = sum(KD.get(c, 0.0) for c in sub) / window
        if score > best_score:
            best_score = score
            best_pos = i + 1
    return (round(best_score, 3), best_pos)


def split_long_id(long_id: str) -> tuple[str, str, str]:
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    gene_id = ""
    acc = ""
    for p in parts[1:]:
        if p.startswith("UniProtKB="):
            acc = p.split("=", 1)[1]
        elif not gene_id:
            gene_id = p
    return org, gene_id, acc


def main() -> None:
    repo_root = pathlib.Path(__file__).resolve().parents[4]
    db_path = repo_root / DB_REL
    out_dir = repo_root / OUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    row = conn.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?", (FAMILY,)
    ).fetchone()
    if row is None:
        raise SystemExit(f"{FAMILY} not found in {db_path}")
    tree_txt = zlib.decompress(row[0]).decode()
    msa = parse_fasta(zlib.decompress(row[1]).decode())
    seqs = parse_fasta(zlib.decompress(row[2]).decode())
    leaf_lids = parse_leaf_long_ids(tree_txt)

    node_info: dict[str, tuple[str, str]] = {}
    for ptn, an, sf in conn.execute(
        "SELECT ptn, an, subfamily FROM node WHERE family = ?", (FAMILY,)
    ).fetchall():
        node_info[an] = (ptn, sf or "")
    conn.close()

    records: list[dict[str, object]] = []
    for an in sorted(leaf_lids, key=lambda x: int(x[2:])):
        lid = leaf_lids[an]
        org, gene_id, acc = split_long_id(lid)
        ptn, sf = node_info.get(an, ("", ""))
        aln = msa.get(an, "")
        seq = seqs.get(lid, "")
        emb = embed_row(aln, seq) if aln and seq else None
        aligned_res = sum(1 for c in aln if c != "-")

        def col_info(col_1based: int) -> tuple[int, str, bool]:
            if emb is None or col_1based > len(emb):
                return (0, "-", False)
            pos, cert = emb[col_1based - 1]
            if pos <= 0:
                return (0, "-", True)
            return (pos, seq[pos - 1], cert)

        p_d1, aa_d1, c_d1 = col_info(COL_DXD_1)
        p_d2, aa_d2, _ = col_info(COL_DXD_2)
        p_d3, aa_d3, c_d3 = col_info(COL_DXD_3)
        p_dim, aa_dim, _ = col_info(COL_DIMER)
        p_cp, aa_cp, _ = col_info(COL_CAT_PRE)
        p_cb, aa_cb, c_cb = col_info(COL_CAT_BASE)
        p_cx, aa_cx, _ = col_info(COL_CAT_POST)

        dxd_triad = f"{aa_d1}{aa_d2}{aa_d3}"
        cat_triad = f"{aa_cp}{aa_cb}{aa_cx}"
        dxd_canonical = aa_d1 == "D" and aa_d3 == "D"
        cat_base_conserved = aa_cb == "D"
        kd_max, kd_pos = max_nt_hydropathy(seq)
        has_nt_tm = kd_max >= 1.6
        pre_dxd_len = (p_d1 - 1) if p_d1 > 0 else -1
        cterm4 = seq[-4:] if len(seq) >= 4 else seq
        has_er_kdel = len(cterm4) == 4 and cterm4[0] in "KHRED" and cterm4[1:] == "DEL"

        records.append({
            "an_id": an,
            "ptn_id": ptn,
            "subfamily": sf,
            "organism": org,
            "gene_id": gene_id,
            "uniprot_acc": acc,
            "length": len(seq),
            "aligned_residues": aligned_res,
            "nt_tm_max_kd": kd_max,
            "nt_tm_start": kd_pos,
            "has_nt_signal_anchor": int(has_nt_tm),
            "pre_dxd_len": pre_dxd_len,
            "dxd_pos1": p_d1,
            "dxd_pos3": p_d3,
            "dxd_triad": dxd_triad,
            "dxd_canonical": int(dxd_canonical),
            "dxd_certain": int(c_d1 and c_d3),
            "dimer_col160_pos": p_dim,
            "dimer_col160_aa": aa_dim,
            "cat_pre_pos": p_cp,
            "cat_pre_aa": aa_cp,
            "cat_base_pos": p_cb,
            "cat_base_aa": aa_cb,
            "cat_triad": cat_triad,
            "cat_base_conserved": int(cat_base_conserved),
            "cat_base_certain": int(c_cb),
            "cterm4": cterm4,
            "has_cterm_del_motif": int(has_er_kdel),
        })

    tsv_path = out_dir / "survey.tsv"
    with tsv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    n_total = len(records)
    n_dxd = sum(int(r["dxd_canonical"]) for r in records)
    n_cat = sum(int(r["cat_base_conserved"]) for r in records)
    n_both = sum(1 for r in records if r["dxd_canonical"] and r["cat_base_conserved"])
    n_tm = sum(int(r["has_nt_signal_anchor"]) for r in records)
    n_kdel = sum(int(r["has_cterm_del_motif"]) for r in records)
    dxd_counts = collections.Counter(str(r["dxd_triad"]) for r in records)
    cat_pre_counts = collections.Counter(str(r["cat_pre_aa"]) for r in records)
    cat_triad_counts = collections.Counter(str(r["cat_triad"]) for r in records)

    print(f"Total leaves: {n_total}")
    print(f"Canonical DxD (D at cols 119 & 121): {n_dxd}/{n_total} ({100*n_dxd/n_total:.1f}%)")
    print(f"Conserved catalytic base D (col 198): {n_cat}/{n_total} ({100*n_cat/n_total:.1f}%)")
    print(f"Both DxD + catalytic D intact: {n_both}/{n_total} ({100*n_both/n_total:.1f}%)")
    print(f"N-terminal TM signal-anchor (KD>=1.6 in 1..60): {n_tm}/{n_total} ({100*n_tm/n_total:.1f}%)")
    print(f"C-terminal [KHRED]DEL motif: {n_kdel}/{n_total}")
    print("Top 12 DxD triads:", dxd_counts.most_common(12))
    print("Col 197 pre-catalytic residue counts:", cat_pre_counts.most_common(10))
    print("Top 12 catalytic triads (cols 197..199):", cat_triad_counts.most_common(12))

    # Subfamily summary for key clades
    by_sf: dict[str, list[dict[str, object]]] = collections.defaultdict(list)
    for r in records:
        by_sf[str(r["subfamily"])].append(r)

    focus_sfs = [
        "PTHR11214:SF3", "PTHR11214:SF19", "PTHR11214:SF20", "PTHR11214:SF265",
        "PTHR11214:SF153", "PTHR11214:SF219", "PTHR11214:SF378",
        "PTHR11214:SF21", "PTHR11214:SF349", "PTHR11214:SF25", "PTHR11214:SF23",
        "PTHR11214:SF368", "PTHR11214:SF382", "PTHR11214:SF93", "PTHR11214:SF87",
        "PTHR11214:SF91", "PTHR11214:SF29",
        "PTHR11214:SF226", "PTHR11214:SF286", "PTHR11214:SF129", "PTHR11214:SF124",
        "PTHR11214:SF5", "PTHR11214:SF351",
    ]
    print("\n--- Focus Subfamilies ---")
    for sf in focus_sfs:
        rows_sf = by_sf.get(sf, [])
        if not rows_sf:
            continue
        lens = sorted(int(r["length"]) for r in rows_sf)
        pres = sorted(int(r["pre_dxd_len"]) for r in rows_sf if int(r["pre_dxd_len"]) >= 0)
        med_len = lens[len(lens) // 2]
        med_pre = pres[len(pres) // 2] if pres else -1
        dxd_ok = sum(int(r["dxd_canonical"]) for r in rows_sf)
        cat_ok = sum(int(r["cat_base_conserved"]) for r in rows_sf)
        tm_ok = sum(int(r["has_nt_signal_anchor"]) for r in rows_sf)
        top_dxd = collections.Counter(str(r["dxd_triad"]) for r in rows_sf).most_common(2)
        top_cat = collections.Counter(str(r["cat_triad"]) for r in rows_sf).most_common(2)
        c160 = sum(1 for r in rows_sf if r["dimer_col160_aa"] == "C")
        print(
            f"{sf:16s} n={len(rows_sf):3d} med_len={med_len:3d} med_preDxD={med_pre:3d} "
            f"TM={tm_ok:3d}/{len(rows_sf):3d} DxD={dxd_ok:3d}/{len(rows_sf):3d} "
            f"CatD={cat_ok:3d}/{len(rows_sf):3d} C160={c160:2d} dxd={top_dxd} cat={top_cat}"
        )


if __name__ == "__main__":
    main()
