#!/usr/bin/env python3
"""Deterministic, offline, non-circular sequence and alignment analysis for PANTHER:PTHR12854.

Inputs (strictly sequence/tree/alignment data; no GOA or UniProt functional text):
  - interpro/panther/PTHR12854/PTHR12854-entries.csv
  - .cache/uniprot_seq/<ACC>.seq and <ACC>.sv
  - .cache/panther_release/PANTHER19.0.sqlite

Outputs:
  - interpro/panther/PTHR12854/PTHR12854-bioinformatics/survey.tsv
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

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

PAM2_REGEX = re.compile(r"[LVIMF].{3}A.{2}[FYW].P")
POLYQ_REGEX = re.compile(r"Q+")
LC_SET = frozenset("QNPGMSY")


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


def mean_kd(sub: str) -> float:
    return round(sum(KD_SCALE.get(aa, 0.0) for aa in sub) / max(len(sub), 1), 3)


def max_polyq(seq: str) -> tuple[int, str]:
    matches = list(POLYQ_REGEX.finditer(seq))
    if not matches:
        return 0, "-"
    best = max(matches, key=lambda m: (len(m.group(0)), -m.start()))
    length = len(best.group(0))
    if length < 4:
        return length, "-"
    return length, f"{best.start() + 1}..{best.end()}"


def make_aligner() -> PairwiseAligner:
    aligner = PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5
    return aligner


def map_query_slice(
    aligner: PairwiseAligner, query_full: str, q_start_1: int, q_end_1: int, target_seq: str
) -> tuple[float, dict[int, int]]:
    q_slice = query_full[q_start_1 - 1 : q_end_1]
    aln = aligner.align(q_slice, target_seq)[0]
    q_to_t: dict[int, int] = {}
    for (qs, qe), (ts, te) in zip(*aln.aligned):
        for offset in range(qe - qs):
            q_to_t[q_start_1 + qs + offset] = 1 + ts + offset
    return float(aln.score), q_to_t


def main() -> int:
    bio_dir = Path(__file__).resolve().parent
    fam_dir = bio_dir.parent
    entries_csv = fam_dir / "PTHR12854-entries.csv"
    seq_cache = REPO_ROOT / ".cache" / "uniprot_seq"
    release_db = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"

    entries = list(csv.DictReader(entries_csv.open()))
    entries.sort(key=lambda r: (r["subfamily"], r["id"]))

    rel = PantherRelease(release_db)
    msa = rel.alignment("PTHR12854")
    tree = rel.tree("PTHR12854")
    acc_to_an: dict[str, str] = {}
    for an, node in tree.nodes.items():
        if "UniProtKB=" in node.long_id:
            acc = node.long_id.split("UniProtKB=")[1]
            acc_to_an[acc] = an

    q99700_seq = (seq_cache / "Q99700.seq").read_text().strip()
    q99700_row = msa[acc_to_an["Q99700"]]
    q99700_emb = embed_row(q99700_row, q99700_seq)
    assert q99700_emb is not None

    # Q99700 domain boundaries: LSm = 267..344, LSmAD = 353..425, PAM2 = 914..923
    lsm_cols = [i for i, (p, _) in enumerate(q99700_emb) if 267 <= p <= 344]
    lsmad_cols = [i for i, (p, _) in enumerate(q99700_emb) if 353 <= p <= 425]
    lsm_col_range = range(min(lsm_cols), max(lsm_cols) + 1)
    lsmad_col_range = range(min(lsmad_cols), max(lsmad_cols) + 1)

    # Exact column indices (0-based) for key conserved positions on Q99700
    pos_to_col = {p: i for i, (p, _) in enumerate(q99700_emb) if p > 0}
    col_g277 = pos_to_col[277]
    col_y290 = pos_to_col[290]
    col_g292 = pos_to_col[292]
    col_w374 = pos_to_col[374]
    col_f402 = pos_to_col[402]
    col_n405 = pos_to_col[405]
    col_pam2_l914 = pos_to_col[914]
    col_pam2_f921 = pos_to_col[921]
    col_pam2_f926 = pos_to_col[926]

    aligner = make_aligner()

    out_rows: list[dict[str, str]] = []
    for row in entries:
        acc = row["id"]
        seq = (seq_cache / f"{acc}.seq").read_text().strip()
        sv = (seq_cache / f"{acc}.sv").read_text().strip()
        an = acc_to_an.get(acc, "HMM_ONLY")

        if an != "HMM_ONLY":
            msa_row = msa[an]
            emb = embed_row(msa_row, seq)
            assert emb is not None
            total_aln = len(msa_row) - msa_row.count("-")
            lsm_aln = sum(1 for c in lsm_col_range if msa_row[c] != "-")
            lsmad_aln = sum(1 for c in lsmad_col_range if msa_row[c] != "-")

            def fmt_col(c: int) -> str:
                ch = msa_row[c]
                pos, _ = emb[c]
                return f"{ch}{pos}" if ch != "-" and pos > 0 else "-"

            g277_eq = fmt_col(col_g277)
            y290_eq = fmt_col(col_y290)
            g292_eq = fmt_col(col_g292)
            w374_eq = fmt_col(col_w374)
            f402_eq = fmt_col(col_f402)
            n405_eq = fmt_col(col_n405)
            msa_pam2 = f"c484={fmt_col(col_pam2_l914)};c493={fmt_col(col_pam2_f921)};c500={fmt_col(col_pam2_f926)}"
            lsmad_end = max((emb[c][0] for c in lsmad_col_range if emb[c][0] > 0), default=0)
        else:
            total_aln = -1
            lsm_aln = -1
            lsmad_aln = -1
            _, q2t_core = map_query_slice(aligner, q99700_seq, 261, 435, seq)

            def fmt_pw(qpos: int) -> str:
                tpos = q2t_core.get(qpos)
                return f"{seq[tpos - 1]}{tpos}" if tpos else "-"

            # Check whether N-terminal region upstream of LSmAD actually contains LSm
            t_lsmad_start = q2t_core.get(354, 100)
            if t_lsmad_start <= 85:
                # Too short or low-complexity N-terminus to hold the ~78-aa LSm beta-barrel;
                # verify score against Q99700 LSm (267..344) strictly upstream of LSmAD
                n_prefix = seq[: max(t_lsmad_start - 1, 1)]
                lsm_score = float(aligner.align(q99700_seq[266:344], n_prefix)[0].score) if n_prefix else 0.0
            else:
                n_prefix = seq[: t_lsmad_start - 1]
                lsm_score = float(aligner.align(q99700_seq[266:344], n_prefix)[0].score)

            if lsm_score < 40.0:
                g277_eq = "-"
                y290_eq = "-"
                g292_eq = "-"
            else:
                g277_eq = fmt_pw(277)
                y290_eq = fmt_pw(290)
                g292_eq = fmt_pw(292)
            w374_eq = fmt_pw(374)
            f402_eq = fmt_pw(402)
            n405_eq = fmt_pw(405)
            msa_pam2 = "NA_HMM_ONLY"
            lsmad_end = max((q2t_core.get(qp, 0) for qp in range(353, 426)), default=0)

        # Evaluate LSm presence cleanly across all 15 members
        has_lsm = "YES" if (lsm_aln >= 50 or (an == "HMM_ONLY" and g277_eq != "-")) else "NO"

        # Canonical PAM2 motif scan in C-terminal region downstream of LSmAD
        c_tail = seq[lsmad_end:]
        pam2_hits = list(PAM2_REGEX.finditer(c_tail))
        if pam2_hits:
            m = pam2_hits[0]
            p_start = lsmad_end + m.start() + 1
            p_end = lsmad_end + m.end()
            p_seq = m.group(0)
            arom_pos = p_start + 7
            pam2_status = f"YES({p_start}..{p_end}:{p_seq};{p_seq[7]}{arom_pos})"
        else:
            pam2_status = "NO"

        polyq_len, polyq_coord = max_polyq(seq)
        c_idr_len = len(seq) - lsmad_end
        c_idr_lc_frac = round(sum(1 for aa in c_tail if aa in LC_SET) / max(c_idr_len, 1), 3)
        kd_max, kd_s, kd_e = max_kd_window(seq, 19)

        out_rows.append(
            {
                "uniprot_acc": acc,
                "gene_symbol": row["gene"],
                "organism": row["source_tax_name"],
                "subfamily": row["subfamily"],
                "seq_version": sv,
                "length_aa": str(len(seq)),
                "panther_leaf": an,
                "msa_aligned_cols": str(total_aln) if total_aln >= 0 else "NA",
                "lsm_aligned_84": f"{lsm_aln}/84" if lsm_aln >= 0 else "PW",
                "lsm_present": has_lsm,
                "lsm_G277_Y290_G292": f"{g277_eq}/{y290_eq}/{g292_eq}",
                "lsmad_aligned_80": f"{lsmad_aln}/80" if lsmad_aln >= 0 else "PW",
                "lsmad_W374_F402_N405": f"{w374_eq}/{f402_eq}/{n405_eq}",
                "pam2_motif": pam2_status,
                "panther_msa_pam2_cols": msa_pam2,
                "max_polyQ": f"{polyq_len}({polyq_coord})",
                "post_lsmad_len_aa": str(c_idr_len),
                "post_lsmad_QNPGMSY_frac": f"{c_idr_lc_frac:.3f}",
                "max_kd19": f"{kd_max:.3f}({kd_s}..{kd_e})",
            }
        )

    survey_path = bio_dir / "survey.tsv"
    fieldnames = list(out_rows[0].keys())
    with survey_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(out_rows)

    # Check G2X1C7 748..763 (SPAQVPYSQPMMQPYG) claimed TM segment from PMID:38399669
    g2x_seq = (seq_cache / "G2X1C7.seq").read_text().strip()
    g2x_seg = g2x_seq[747:763]
    print(f"Wrote {len(out_rows)} rows to {survey_path}")
    print(f"G2X1C7 748..763 ({g2x_seg}) mean KD = {mean_kd(g2x_seg)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
