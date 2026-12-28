#!/usr/bin/env python3
"""Reproducible sequence and alignment analysis of PANTHER family PTHR12471.

Reads full-length leaf sequences and the PANTHER 19.0 multiple sequence alignment
from `.cache/panther/PANTHER19.0.sqlite` plus the human Q52LC2 sequence from
`genes/human/ATP6AP1L/ATP6AP1L-uniprot.txt` (SQ block only; no UniProt feature
annotations, GO annotations, or subfamily labels are used to compute sequence
properties).

Outputs `survey.tsv` and prints summary statistics for `RESULTS.md`.
"""

from __future__ import annotations

import csv
import re
import sqlite3
import zlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
DB_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
Q52LC2_UNIPROT = REPO_ROOT / "genes" / "human" / "ATP6AP1L" / "ATP6AP1L-uniprot.txt"
OUT_TSV = Path(__file__).resolve().parent / "survey.tsv"

KD = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5, "M": 1.9, "A": 1.8,
    "G": -0.4, "T": -0.7, "S": -0.8, "W": -0.9, "Y": -1.3, "P": -1.6,
    "H": -3.2, "E": -3.5, "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}


def unpack_fasta(blob: bytes) -> dict[str, str]:
    text = zlib.decompress(blob).decode("utf-8")
    rows: dict[str, list[str]] = {}
    cur: list[str] | None = None
    for line in text.splitlines():
        if line.startswith(">"):
            cur = rows.setdefault(line[1:].strip(), [])
        elif cur is not None:
            cur.append(line.strip())
    return {k: "".join(v) for k, v in rows.items()}


def read_sq_only(uniprot_txt: Path) -> str:
    in_sq = False
    chunks: list[str] = []
    for line in uniprot_txt.read_text().splitlines():
        if line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            chunks.append(re.sub(r"[^A-Z]", "", line))
    return "".join(chunks)


def embed_row(msa_row: str, full_seq: str) -> list[int]:
    """Map each MSA column to 1-based residue index in full_seq (0 for gap)."""
    clean_row = msa_row.replace("-", "")
    # Find sequential positions of clean_row residues in full_seq
    positions: list[int] = []
    cursor = 0
    for ch in clean_row:
        idx = full_seq.find(ch, cursor)
        if idx == -1:
            raise ValueError(f"Residue {ch} not found from {cursor}")
        positions.append(idx + 1)
        cursor = idx + 1
    out: list[int] = []
    it = iter(positions)
    for ch in msa_row:
        out.append(0 if ch == "-" else next(it))
    return out


def max_kd_window(seq: str, window: int) -> tuple[float, int, int]:
    if len(seq) < window:
        return (-9.9, 0, 0)
    best = -9.9
    best_start = 0
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, 0.0) for aa in sub) / window
        if score > best:
            best = score
            best_start = i + 1
    return (round(best, 2), best_start, best_start + window - 1)


def find_furin_motif(seq: str, cys1_pos: int) -> str:
    """Search junction region upstream of luminal beta-prism Cys1 for R-X-[KR]-R or R-V-A-R."""
    if cys1_pos <= 130:
        return "NONE"
    lo = max(110, cys1_pos - 190)
    hi = min(len(seq), cys1_pos - 90)
    region = seq[lo - 1 : hi]
    matches: list[str] = []
    for m in re.finditer(r"R.[KR]R|RVAR|RLAR|RTAR|RAAR", region):
        pos1 = lo + m.start()
        pos4 = pos1 + 3
        matches.append(f"{m.group(0)}({pos1}-{pos4})")
    return ";".join(matches) if matches else "NONE"


def map_q52lc2_to_anchor(q52_seq: str, d3z_seq: str, d3z_col_pos: dict[int, int]) -> dict[int, tuple[str, int]]:
    """Ungapped local alignment of Q52LC2 onto mouse D3Z5W0 around conserved C-terminal core."""
    # Q52LC2 YRCQR (Cys92) aligns to D3Z5W0 YRCQR (Cys203); QDCAS (Cys141) to RDCSS (Cys253)
    out: dict[int, tuple[str, int]] = {}
    # Build residue-by-residue mapping via Needleman-Wunsch with simple affine-free scoring
    n, m = len(d3z_seq), len(q52_seq)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = -2 * i
    for j in range(1, m + 1):
        dp[0][j] = -2 * j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sc = 3 if d3z_seq[i - 1] == q52_seq[j - 1] else -1
            dp[i][j] = max(dp[i - 1][j - 1] + sc, dp[i - 1][j] - 2, dp[i][j - 1] - 2)
    i, j = n, m
    d3z_to_q52: dict[int, int] = {}
    while i > 0 and j > 0:
        sc = 3 if d3z_seq[i - 1] == q52_seq[j - 1] else -1
        if dp[i][j] == dp[i - 1][j - 1] + sc:
            d3z_to_q52[i] = j
            i -= 1
            j -= 1
        elif dp[i][j] == dp[i - 1][j] - 2:
            i -= 1
        else:
            j -= 1
    for col, dpos in d3z_col_pos.items():
        if dpos > 0 and dpos in d3z_to_q52:
            qpos = d3z_to_q52[dpos]
            out[col] = (q52_seq[qpos - 1], qpos)
        else:
            out[col] = ("-", 0)
    return out


def main() -> None:
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    msa_blob, seq_blob, tree_blob = con.execute(
        "SELECT msa, sequences, tree FROM family WHERE family = 'PTHR12471'"
    ).fetchone()
    msa = unpack_fasta(msa_blob)
    seqs = unpack_fasta(seq_blob)
    tree_txt = zlib.decompress(tree_blob).decode("utf-8")

    # Map AN -> long_id from tree leaf labels
    an_to_long: dict[str, str] = {}
    for m in re.finditer(r"(AN\d+):[^,\)\(;]*\[&&NHX:[^\]]*S=([^:\]]+)", tree_txt):
        pass
    for long_id in seqs:
        # Match AN from tree string `<AN>:<len>[...]:` or `<long_id>`
        idx = tree_txt.find(long_id)
        if idx != -1:
            sub = tree_txt[max(0, idx - 40) : idx]
            m = re.search(r"(AN\d+):", sub)
            if m:
                an_to_long[m.group(1)] = long_id

    node_info = {
        an: (ptn, sf)
        for an, ptn, sf in con.execute(
            "SELECT an, ptn, subfamily FROM node WHERE family = 'PTHR12471'"
        )
    }

    # Anchor Q15904 (AN59) column lookup
    q15_an = "AN59"
    q15_seq = seqs[an_to_long[q15_an]]
    q15_emb = embed_row(msa[q15_an], q15_seq)
    pos_to_col = {pos: col for col, pos in enumerate(q15_emb) if pos > 0}

    key_sites = {
        "R231": pos_to_col[231],
        "Y313": pos_to_col[313],
        "E346": pos_to_col[346],
        "C371": pos_to_col[371],
        "C418": pos_to_col[418],
        "M428": pos_to_col[428],
        "G429": pos_to_col[429],
    }

    rows_out: list[dict[str, str | int | float]] = []

    for an in sorted(an_to_long, key=lambda x: int(x[2:])):
        long_id = an_to_long[an]
        seq = seqs[long_id]
        ptn, sf = node_info[an]
        org = long_id.split("|")[0]
        acc = long_id.split("UniProtKB=")[-1]
        emb = embed_row(msa[an], seq)

        sp_kd, sp_s, sp_e = max_kd_window(seq[:48], 15)
        has_sp = "YES" if sp_kd >= 1.6 else "NO"

        site_vals: dict[str, str] = {}
        c371_pos = 0
        c418_pos = 0
        for sname, col in key_sites.items():
            p = emb[col]
            aa = msa[an][col]
            site_vals[sname] = f"{aa}{p}" if p > 0 else "-"
            if sname == "C371":
                c371_pos = p
            elif sname == "C418":
                c418_pos = p

        # C-terminal / post-beta-prism TM helix search (19-aa KD window)
        tm_search_lo = c418_pos if c418_pos > 0 else max(0, len(seq) - 110)
        tm_search_hi = min(len(seq), tm_search_lo + 110)
        tm_kd, tm_s, tm_e = max_kd_window(seq[tm_search_lo:tm_search_hi], 19)
        if tm_s > 0:
            tm_s += tm_search_lo
            tm_e += tm_search_lo
        has_tm = "YES" if tm_kd >= 1.6 else "NO"
        ctail_len = len(seq) - tm_e if has_tm == "YES" else 0

        furin = find_furin_motif(seq, c371_pos if c371_pos > 0 else len(seq))
        pro_approx = max(0, c371_pos - 140) if c371_pos > 0 else 0

        rows_out.append({
            "an_id": an,
            "ptn_id": ptn,
            "subfamily": sf,
            "organism": org,
            "uniprot": acc,
            "aa_len": len(seq),
            "sp_kd15": sp_kd,
            "has_signal_peptide": has_sp,
            "upstream_n_len": pro_approx,
            "furin_motif": furin,
            "R231_equiv": site_vals["R231"],
            "Y313_equiv": site_vals["Y313"],
            "E346_equiv": site_vals["E346"],
            "C371_equiv": site_vals["C371"],
            "C418_equiv": site_vals["C418"],
            "M428_equiv": site_vals["M428"],
            "G429_equiv": site_vals["G429"],
            "tm_kd19": tm_kd,
            "tm_span": f"{tm_s}-{tm_e}" if has_tm == "YES" else "NONE",
            "ctail_len": ctail_len,
            "ctail_seq": seq[-12:],
        })

    # Also analyze human Q52LC2 (not in PANTHER 19.0 65-leaf tree; assigned PTHR12471:SF3 by HMM)
    q52_seq = read_sq_only(Q52LC2_UNIPROT)
    d3z_seq = seqs[an_to_long["AN14"]]
    d3z_emb = embed_row(msa["AN14"], d3z_seq)
    d3z_col_pos = {col: d3z_emb[col] for col in key_sites.values()}
    q52_mapped = map_q52lc2_to_anchor(q52_seq, d3z_seq, d3z_col_pos)

    sp_kd, _, _ = max_kd_window(q52_seq[:48], 15)
    tail_offset = max(0, len(q52_seq) - 110)
    tm_kd, tm_s, tm_e = max_kd_window(q52_seq[tail_offset:], 19)
    tm_s += tail_offset
    tm_e += tail_offset
    c371_aa, c371_pos = q52_mapped[key_sites["C371"]]

    rows_out.append({
        "an_id": "HMM_ONLY",
        "ptn_id": "NONE_IN_TREE",
        "subfamily": "PTHR12471:SF3",
        "organism": "HUMAN",
        "uniprot": "Q52LC2",
        "aa_len": len(q52_seq),
        "sp_kd15": sp_kd,
        "has_signal_peptide": "YES" if sp_kd >= 1.6 else "NO",
        "upstream_n_len": max(0, c371_pos - 140),
        "furin_motif": find_furin_motif(q52_seq, c371_pos),
        "R231_equiv": f"{q52_mapped[key_sites['R231']][0]}{q52_mapped[key_sites['R231']][1]}" if q52_mapped[key_sites["R231"]][1] > 0 else "-",
        "Y313_equiv": f"{q52_mapped[key_sites['Y313']][0]}{q52_mapped[key_sites['Y313']][1]}" if q52_mapped[key_sites["Y313"]][1] > 0 else "-",
        "E346_equiv": f"{q52_mapped[key_sites['E346']][0]}{q52_mapped[key_sites['E346']][1]}" if q52_mapped[key_sites["E346"]][1] > 0 else "-",
        "C371_equiv": f"{c371_aa}{c371_pos}" if c371_pos > 0 else "-",
        "C418_equiv": f"{q52_mapped[key_sites['C418']][0]}{q52_mapped[key_sites['C418']][1]}" if q52_mapped[key_sites["C418"]][1] > 0 else "-",
        "M428_equiv": f"{q52_mapped[key_sites['M428']][0]}{q52_mapped[key_sites['M428']][1]}" if q52_mapped[key_sites["M428"]][1] > 0 else "-",
        "G429_equiv": f"{q52_mapped[key_sites['G429']][0]}{q52_mapped[key_sites['G429']][1]}" if q52_mapped[key_sites["G429"]][1] > 0 else "-",
        "tm_kd19": tm_kd,
        "tm_span": f"{tm_s}-{tm_e}",
        "ctail_len": len(q52_seq) - tm_e,
        "ctail_seq": q52_seq[-12:],
    })

    fieldnames = list(rows_out[0].keys())
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows to {OUT_TSV}")
    by_sf: dict[str, list[dict]] = {}
    for r in rows_out:
        by_sf.setdefault(str(r["subfamily"]), []).append(r)
    for sf, grp in sorted(by_sf.items()):
        lens = [int(r["aa_len"]) for r in grp]
        sps = sum(1 for r in grp if r["has_signal_peptide"] == "YES")
        furs = sum(1 for r in grp if r["furin_motif"] != "NONE")
        c371 = sum(1 for r in grp if str(r["C371_equiv"]).startswith("C"))
        c418 = sum(1 for r in grp if str(r["C418_equiv"]).startswith("C"))
        g429 = sum(1 for r in grp if str(r["G429_equiv"]).startswith("G"))
        tms = sum(1 for r in grp if r["tm_span"] != "NONE")
        print(
            f"{sf}: n={len(grp)} len={min(lens)}-{max(lens)} sp={sps}/{len(grp)} "
            f"furin={furs}/{len(grp)} C371={c371}/{len(grp)} C418={c418}/{len(grp)} "
            f"G429={g429}/{len(grp)} TM={tms}/{len(grp)}"
        )


if __name__ == "__main__":
    main()
