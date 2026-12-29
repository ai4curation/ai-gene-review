#!/usr/bin/env python3
"""Deterministic, offline, non-circular sequence and alignment analysis for PANTHER:PTHR14526.

Inputs (strictly sequence/tree/alignment data; zero GOA, PAINT, or UniProt functional text):
  - .cache/panther_release/PANTHER19.0.sqlite
  - .cache/uniprot_seq/<ACC>.seq (optional local cache comparison when cached .seq file is present)

Outputs:
  - interpro/panther/PTHR14526/PTHR14526-bioinformatics/survey.tsv
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from ai_gene_review.etl.panther_release import PantherRelease, embed_row  # noqa: E402

KD_SCALE = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

NTERM_CAP_NLS_RE = re.compile(r"EACGVWLDAAALK[RK][RKQ][KR]")
FTQR_RE = re.compile(r"[FL]TQR")
CTERM_CTIP_RE = re.compile(r"SQLFTEDSQG..VIAH")
LFTQDS_RE = re.compile(r"LFTQDS[EQ]")


def max_kd_window(seq: str, window: int = 19) -> tuple[float, int, int]:
    if len(seq) < window:
        mean = sum(KD_SCALE.get(aa, 0.0) for aa in seq) / max(len(seq), 1)
        return round(mean, 3), 1, len(seq)
    best_val = -999.0
    best_start = 1
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        val = sum(KD_SCALE.get(aa, 0.0) for aa in sub) / window
        if val > best_val:
            best_val = val
            best_start = i + 1
    return round(best_val, 3), best_start, best_start + window - 1


def count_hydrophobic_tm_peaks(seq: str, window: int = 19, threshold: float = 1.6) -> int:
    """Greedy non-overlapping count of 19-aa windows with mean KD >= threshold."""
    candidates: list[tuple[float, int]] = []
    for i in range(max(0, len(seq) - window + 1)):
        sub = seq[i : i + window]
        val = sum(KD_SCALE.get(aa, 0.0) for aa in sub) / window
        if val >= threshold:
            candidates.append((val, i))
    candidates.sort(key=lambda x: (-x[0], x[1]))
    chosen: list[int] = []
    for _, start in candidates:
        if all(abs(start - c) >= window for c in chosen):
            chosen.append(start)
    return len(chosen)


def classify_cterm_tail(seq: str, lftqds_end_1: int | None) -> str:
    if lftqds_end_1 is None:
        return "missing"
    tail = seq[lftqds_end_1:]
    if re.match(r"GN[QR]VI[RK]H", tail):
        return "isoform1_GNxVIxH"
    if re.match(r"VQA[LP]A.*DCC", tail):
        return "isoform2_VQAxA_DCC"
    return f"alt_tail_{len(tail)}aa"


def main() -> int:
    bio_dir = Path(__file__).resolve().parent
    release_db = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    seq_cache_dir = REPO_ROOT / ".cache" / "uniprot_seq"

    rel = PantherRelease(release_db)
    tree = rel.tree("PTHR14526")
    msa = rel.alignment("PTHR14526")
    raw_seqs = rel.sequences("PTHR14526")

    leaves = sorted(
        [(an, n) for an, n in tree.nodes.items() if "UniProtKB=" in n.long_id],
        key=lambda pair: int(pair[0].removeprefix("AN")),
    )

    human_an, human_node = next((an, n) for an, n in leaves if n.long_id.endswith("UniProtKB=Q9H7T9"))
    q9h7t9_seq = raw_seqs[human_node.long_id]
    q9h7t9_row = msa[human_an]
    q9h7t9_emb = embed_row(q9h7t9_row, q9h7t9_seq)
    assert q9h7t9_emb is not None

    pos_to_col = {pos: col for col, (pos, _) in enumerate(q9h7t9_emb) if pos > 0 and q9h7t9_row[col] != "-"}

    # Functional module column sets anchored on Q9H7T9 (Lou et al. 2017, PMID:29042561):
    #   NLS: 21..24 (KRRK)
    #   Structure-specific DNA-binding region: 25..70 (essential in delta25-70; 1-70 sufficient in EMSA)
    #   Central polar/charged linker: 71..280
    #   Direct CtIP-binding region: 281..357 (1-280 loses CtIP binding; 281-357 sufficient in vitro)
    #   Pre-splice conserved CtIP core: 281..348 (prior to VSP_044288 alternative exon at 349..357)
    dna_bd_cols = [c for p, c in sorted(pos_to_col.items()) if 25 <= p <= 70]
    nterm_21_70_cols = [c for p, c in sorted(pos_to_col.items()) if 21 <= p <= 70]
    linker_cols = [c for p, c in sorted(pos_to_col.items()) if 71 <= p <= 280]
    ctip_all_cols = [c for p, c in sorted(pos_to_col.items()) if 281 <= p <= 357]
    ctip_core_cols = [c for p, c in sorted(pos_to_col.items()) if 281 <= p <= 348]

    col_w14 = pos_to_col[14]
    col_r53 = pos_to_col[53]
    col_f288 = pos_to_col[288]
    col_s292 = pos_to_col[292]

    out_rows: list[dict[str, object]] = []
    for an_id, node in leaves:
        org = node.long_id.split("|")[0]
        acc = node.long_id.split("UniProtKB=")[1]
        seq = raw_seqs[node.long_id]
        msa_row = msa[an_id]
        emb = embed_row(msa_row, seq)
        assert emb is not None

        seq_file = seq_cache_dir / f"{acc}.seq"
        if seq_file.exists():
            cached_seq = seq_file.read_text().strip()
            seq_cache_status = "identical" if cached_seq == seq else f"changed_{len(cached_seq)}aa"
        else:
            # Missing local cache file only indicates absence from .cache/uniprot_seq/,
            # not UniProtKB retirement vs. an unfetched accession.
            seq_cache_status = "not_in_seq_cache"

        msa_aligned_cols = sum(1 for c, (pos, _) in enumerate(emb) if pos > 0 and msa_row[c] != "-")

        full_matches = 0
        full_compared = 0
        for h_ch, t_ch in zip(q9h7t9_row, msa_row):
            if h_ch != "-" and t_ch != "-":
                full_compared += 1
                if h_ch.upper() == t_ch.upper():
                    full_matches += 1
        full_ident = round(full_matches / max(full_compared, 1), 3)

        dna_aligned = sum(1 for c in dna_bd_cols if emb[c][0] > 0 and msa_row[c] != "-")
        dna_ident_num = sum(
            1 for c in dna_bd_cols if msa_row[c] != "-" and msa_row[c].upper() == q9h7t9_row[c].upper()
        )
        dna_ident = round(dna_ident_num / len(dna_bd_cols), 3)

        nterm_positions = [emb[c][0] for c in nterm_21_70_cols if emb[c][0] > 0]
        if nterm_positions:
            n_start, n_end = min(nterm_positions), max(nterm_positions)
            n_sub = seq[n_start - 1 : n_end]
            nterm_kr_frac = round(sum(1 for a in n_sub if a in "KR") / len(n_sub), 3)
        else:
            n_start, n_end, nterm_kr_frac = 0, 0, 0.0

        linker_positions = [emb[c][0] for c in linker_cols if emb[c][0] > 0]
        if linker_positions:
            l_start, l_end = min(linker_positions), max(linker_positions)
            l_sub = seq[l_start - 1 : l_end]
            linker_len = len(l_sub)
            linker_fcr = round(sum(1 for a in l_sub if a in "DEKR") / max(linker_len, 1), 3)
        else:
            linker_len, linker_fcr = 0, 0.0

        ctip_aligned = sum(1 for c in ctip_all_cols if emb[c][0] > 0 and msa_row[c] != "-")
        ctip_core_ident_num = sum(
            1 for c in ctip_core_cols if msa_row[c] != "-" and msa_row[c].upper() == q9h7t9_row[c].upper()
        )
        ctip_core_ident = round(ctip_core_ident_num / len(ctip_core_cols), 3)

        def fmt_col(c: int) -> str:
            pos, _ = emb[c]
            ch = msa_row[c]
            return f"{ch.upper()}{pos}" if ch != "-" and pos > 0 else "-"

        cap_m = NTERM_CAP_NLS_RE.search(seq)
        if cap_m:
            trp14_motif = f"W{cap_m.start() + 6}"
            nls_hit = f"{cap_m.end() - 3}..{cap_m.end()}:{cap_m.group(0)[-4:]}"
            # Locate initiating Met of the AUNIP N-terminal module (up to 15 aa upstream of EACGVWLDAAALK)
            upstream_start = max(0, cap_m.start() - 15)
            m_offset = seq[upstream_start : cap_m.start()].find("M")
            aunip_module_start = (upstream_start + m_offset + 1) if m_offset >= 0 else (cap_m.start() + 1)
        else:
            trp14_motif = "NONE"
            nls_hit = "NONE"
            aunip_module_start = 1

        ftqr_search_start = max(0, (n_start - 5) if n_start else 0)
        ftqr_search_end = min(len(seq), (n_end + 10) if n_end else len(seq))
        ftqr_m = FTQR_RE.search(seq[ftqr_search_start:ftqr_search_end])
        if ftqr_m:
            fs = ftqr_search_start + ftqr_m.start() + 1
            fe = ftqr_search_start + ftqr_m.end()
            ftqr_hit = f"{fs}..{fe}:{ftqr_m.group(0)}"
        else:
            ftqr_hit = "NONE"

        ctip_m = CTERM_CTIP_RE.search(seq)
        ctip_motif_hit = f"{ctip_m.start() + 1}..{ctip_m.end()}:{ctip_m.group(0)}" if ctip_m else "NONE"

        lftqds_m = LFTQDS_RE.search(seq, pos=(ctip_m.start() if ctip_m else 0))
        if lftqds_m:
            lftqds_hit = f"{lftqds_m.start() + 1}..{lftqds_m.end()}:{lftqds_m.group(0)}"
            tail_class = classify_cterm_tail(seq, lftqds_m.end())
        else:
            lftqds_hit = "NONE"
            tail_class = "missing"

        kd_val, kd_s, kd_e = max_kd_window(seq, 19)
        tm_peaks = count_hydrophobic_tm_peaks(seq, 19, 1.6)
        module_kd_val, _, _ = max_kd_window(seq[aunip_module_start - 1 :], 19)

        out_rows.append(
            {
                "an_id": an_id,
                "organism": org,
                "uniprot_acc": acc,
                "seq_cache_status": seq_cache_status,
                "length_aa": len(seq),
                "aunip_module_start": aunip_module_start,
                "msa_aligned_cols": msa_aligned_cols,
                "full_ident_to_human": full_ident,
                "trp14_msa_col": fmt_col(col_w14),
                "trp14_motif": trp14_motif,
                "nls_motif": nls_hit,
                "dna_bd_aligned_cols": f"{dna_aligned}/{len(dna_bd_cols)}",
                "dna_bd_ident_to_human": dna_ident,
                "ftqr_motif": ftqr_hit,
                "arg53_equiv": fmt_col(col_r53),
                "nterm_21_70_kr_frac": nterm_kr_frac,
                "linker_len_aa": linker_len,
                "linker_fcr": linker_fcr,
                "ctip_aligned_cols": f"{ctip_aligned}/{len(ctip_all_cols)}",
                "ctip_core_281_348_ident": ctip_core_ident,
                "phe288_equiv": fmt_col(col_f288),
                "ser292_equiv": fmt_col(col_s292),
                "ctip_core_motif": ctip_motif_hit,
                "lftqds_motif": lftqds_hit,
                "cterm_tail_class": tail_class,
                "max_kd19": kd_val,
                "max_kd19_window": f"{kd_s}..{kd_e}",
                "tm_peaks_ge_1_6": tm_peaks,
                "aunip_module_max_kd19": module_kd_val,
            }
        )

    out_path = bio_dir / "survey.tsv"
    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Wrote {len(out_rows)} rows to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
