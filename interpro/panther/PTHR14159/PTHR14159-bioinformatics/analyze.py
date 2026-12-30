#!/usr/bin/env python3
"""Reproducible non-circular sequence, MSA, and motif survey of PANTHER:PTHR14159.

Reads full-length protein sequences from `.cache/uniprot_seq` and the PANTHER 19.0
tree/MSA from `.cache/panther_release/PANTHER19.0.sqlite` without consulting UniProt
FT or GO annotations. Quantifies across all 9 reviewed Swiss-Prot members (plus
tree-wide catalytic-triad completeness across all 101 PANTHER 19.0 leaves):
  1. Josephin papain-like catalytic triad (Q9 oxyanion hole, C14 nucleophile, H119
     general base, N134/D141 dyad-orienting residue in human ATXN3 P54252 numbering),
  2. Ubiquitin-recognition and evolutionary rate-restraint positions (S12/F12 lid,
     R59-T60 vs L59-A60 hairpin switch, I77 C-terminal cleft, W87 Ub site-2, K117
     monoubiquitination site),
  3. C-terminal ubiquitin-interacting motifs (UIMs; canonical [ED]-rich helix core
     [ALIVMF]..A...S),
  4. C-terminal VCP/p97-binding motif (VBM; aligned 4-residue basic block at P54252
     282..285 RKRR / C. elegans O17850 296..299 RRDR),
  5. Longest consecutive polyglutamine (polyQ) run, and
  6. Maximum 19-residue Kyte-Doolittle hydropathy window (transmembrane check).
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

KD_SCALE = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}


def load_cached_seq(repo_root: Path, acc: str) -> tuple[str, int]:
    seq_dir = repo_root / ".cache" / "uniprot_seq"
    seq = (seq_dir / f"{acc}.seq").read_text().strip()
    sv_path = seq_dir / f"{acc}.sv"
    ver = int(sv_path.read_text().strip()) if sv_path.exists() else 1
    return seq, ver


def max_kd_window(seq: str, window: int = 19) -> tuple[float, int, int]:
    if len(seq) < window:
        vals = [KD_SCALE.get(aa, 0.0) for aa in seq]
        return (sum(vals) / max(len(vals), 1), 1, len(seq))
    best_mean = -99.0
    best_start = 1
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        mean = sum(KD_SCALE.get(aa, 0.0) for aa in sub) / window
        if mean > best_mean:
            best_mean = mean
            best_start = i + 1
    return round(best_mean, 3), best_start, best_start + window - 1


def find_uims(seq: str, cterm_start: int = 215) -> list[str]:
    """Scan C-terminal region downstream of Josephin fold for Hofmann-Falquet UIM helices."""
    hits: list[str] = []
    # Hofmann & Falquet (2001) UIM core: di-acidic N-cap + [LIVMFY]xx[AT][LIVMFA]xxSxx
    pat = re.compile(r"[ED][A-Z]{0,2}[ED][A-Z]{0,3}[LIVMFY][A-Z]{2}[AT][LIVMFA][A-Z]{2}S[A-Z]{2}")
    pos = max(0, cterm_start - 1)
    while pos < len(seq):
        m = pat.search(seq, pos)
        if not m:
            break
        start_1 = m.start() + 1
        end_1 = m.end()
        hits.append(f"{start_1}..{end_1}:{m.group(0)}")
        pos = m.end() - 1
    return hits


def longest_polyq(seq: str) -> tuple[int, str]:
    runs = list(re.finditer(r"Q+", seq))
    if not runs:
        return 0, "none"
    best = max(runs, key=lambda m: len(m.group(0)))
    length = len(best.group(0))
    if length < 3:
        return length, f"max_{length}Q"
    return length, f"{best.start()+1}..{best.end()}:Q{length}"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    entries_csv = here.parent / "PTHR14159-entries.csv"
    out_tsv = here / "survey.tsv"

    rel = PantherRelease(repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    ft = rel.tree("PTHR14159")
    aln = rel.alignment("PTHR14159")

    p54252_seq, _ = load_cached_seq(repo_root, "P54252")
    h_an = [an for an, n in ft.nodes.items() if ft.is_leaf(an) and "P54252" in (n.long_id or "")][0]
    h_emb = embed_row(aln[h_an], p54252_seq)
    assert h_emb is not None
    pos_to_col = {pos: col for col, (pos, _) in enumerate(h_emb) if pos > 0}

    key_sites = {
        "gln9": pos_to_col[9],
        "lid12": pos_to_col[12],
        "cys14": pos_to_col[14],
        "ser29": pos_to_col[29],
        "arg59": pos_to_col[59],
        "thr60": pos_to_col[60],
        "ile77": pos_to_col[77],
        "trp87": pos_to_col[87],
        "lys117": pos_to_col[117],
        "his119": pos_to_col[119],
        "trp120": pos_to_col[120],
        "asn134": pos_to_col[134],
    }
    vbm_cols = [pos_to_col[p] for p in (282, 283, 284, 285)]

    rows_out: list[dict[str, str | int | float]] = []
    with entries_csv.open(newline="") as fh:
        reader = csv.DictReader(fh)
        entries = sorted(reader, key=lambda r: r["id"])

    for entry in entries:
        acc = entry["id"]
        seq, ver = load_cached_seq(repo_root, acc)
        leaf_ans = [an for an, n in ft.nodes.items() if ft.is_leaf(an) and acc in (n.long_id or "")]
        an = leaf_ans[0]
        ptn = ft.ptn_of.get(an, "")
        emb = embed_row(aln[an], seq)
        assert emb is not None

        def map_col(col: int) -> str:
            p = emb[col][0]
            return f"{seq[p - 1]}{p}" if p > 0 else f"-({aln[an][col]})"

        # Extract aligned VBM window (or immediate +/-2 aa shift if indel-offset)
        vbm_positions = [emb[c][0] for c in vbm_cols if emb[c][0] > 0]
        if len(vbm_positions) == 4 and vbm_positions[-1] - vbm_positions[0] == 3:
            s0, e0 = vbm_positions[0], vbm_positions[-1]
            vbm_sub = seq[s0 - 1 : e0]
            # Check +/-2 residue window for a shifted canonical RxxR / RRxR quartet
            win_s = max(1, s0 - 2)
            win_e = min(len(seq), e0 + 2)
            m_shift = re.search(r"R[RK][A-Z]R|RR[RK][RK]|[RK]RRR", seq[win_s - 1 : win_e])
            if m_shift and vbm_sub.count("R") < 3:
                s0 = win_s + m_shift.start()
                e0 = win_s + m_shift.end() - 1
                vbm_sub = m_shift.group(0)
            r_count = vbm_sub.count("R")
            basic_count = sum(1 for ch in vbm_sub if ch in ("R", "K"))
            vbm_str = f"{s0}..{e0}:{vbm_sub}(R={r_count},RK={basic_count})"
        else:
            m_vbm = re.search(r"R[RK][A-Z]R|[RK]RR[A-Z]|RRR[RK]", seq[240:])
            if m_vbm:
                s1 = 240 + m_vbm.start() + 1
                e1 = 240 + m_vbm.end()
                sub = m_vbm.group(0)
                vbm_str = f"{s1}..{e1}:{sub}(R={sub.count('R')},RK={sum(ch in 'RK' for ch in sub)})"
            else:
                aln_chars = "".join(aln[an][c] for c in vbm_cols)
                vbm_str = f"absent(aln={aln_chars})"

        uims = find_uims(seq, cterm_start=215)
        polyq_len, polyq_loc = longest_polyq(seq)
        kd_max, kd_s, kd_e = max_kd_window(seq, 19)

        row_dict: dict[str, str | int | float] = {
            "accession": acc,
            "gene": entry["gene"],
            "organism": entry["source_tax_name"],
            "subfamily": entry["subfamily"],
            "ptn": ptn,
            "length": len(seq),
            "seq_version": ver,
            "gln9": map_col(key_sites["gln9"]),
            "lid12": map_col(key_sites["lid12"]),
            "cys14": map_col(key_sites["cys14"]),
            "ser29": map_col(key_sites["ser29"]),
            "hairpin_59_60": f"{map_col(key_sites['arg59'])}/{map_col(key_sites['thr60'])}",
            "ile77": map_col(key_sites["ile77"]),
            "trp87": map_col(key_sites["trp87"]),
            "lys117": map_col(key_sites["lys117"]),
            "his119": map_col(key_sites["his119"]),
            "trp120": map_col(key_sites["trp120"]),
            "asn134": map_col(key_sites["asn134"]),
            "uim_count": len(uims),
            "uims": ";".join(uims) if uims else "none",
            "vbm_motif": vbm_str,
            "max_polyq": polyq_len,
            "polyq_span": polyq_loc,
            "max_kd19": kd_max,
            "max_kd19_span": f"{kd_s}..{kd_e}",
        }
        rows_out.append(row_dict)

    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Also summarize all 101 PANTHER tree leaves at C14, H119, and N134/D134
    c_col, h_col, n_col = key_sites["cys14"], key_sites["his119"], key_sites["asn134"]
    intact = 0
    degenerate: list[str] = []
    for an, row in sorted(aln.items()):
        c_aa, h_aa, n_aa = row[c_col], row[h_col], row[n_col]
        if c_aa == "C" and h_aa == "H" and n_aa in ("N", "D", "E"):
            intact += 1
        else:
            degenerate.append(
                f"{ft.ptn_of.get(an)}|{ft.subfamily_of.get(an)}|{ft.nodes[an].long_id}:{c_aa}/{h_aa}/{n_aa}"
            )

    print(f"Wrote {len(rows_out)} reviewed members to {out_tsv}")
    print(f"Tree catalytic-triad audit (101 leaves): {intact} intact (C/H/[NDE]), {len(degenerate)} degenerate/truncated:")
    for d in degenerate:
        print(f"  - {d}")


if __name__ == "__main__":
    main()
