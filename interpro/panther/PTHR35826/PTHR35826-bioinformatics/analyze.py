#!/usr/bin/env python3
"""Intrinsic sequence, alignment, and phylogenetic analysis of PANTHER:PTHR35826.

Computes strictly intrinsic sequence, multiple-sequence-alignment (MSA), and
phylogenetic properties from the PANTHER 19.0 release database
(.cache/panther_release/PANTHER19.0.sqlite), the PANTHER member index
(.cache/panther/panther-members-19.0.tsv), and cached UniProtKB sequences
(.cache/uniprot_seq) across all 34 leaves (31 active UniProtKB sequences and
3 deleted Ensembl-derived entries) in subfamilies SF2, SF5, and SF1.
"""

from __future__ import annotations

import csv
import re
import sqlite3
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

REPO_ROOT = Path(__file__).resolve().parents[4]
RELEASE_DB = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"
MEMBER_INDEX = REPO_ROOT / ".cache" / "panther" / "panther-members-19.0.tsv"
OUT_TSV = Path(__file__).resolve().parent / "survey.tsv"

PKA_POS = {"K": 10.5, "R": 12.5, "H": 6.0}
PKA_NEG = {"D": 3.9, "E": 4.1, "C": 8.3, "Y": 10.1}
PKA_NTERM = 8.0
PKA_CTERM = 3.1

INACTIVE_LEAVES = {
    "A0A8I5ZJQ2": "DELETED_FROM_ENSEMBL",
    "M3XCI3": "DELETED_FROM_ENSEMBL",
    "A0A5F5Y342": "DELETED_FROM_ENSEMBL",
}


def net_charge(seq: str, ph: float = 7.4) -> float:
    """Compute theoretical net charge of an amino acid sequence at a given pH."""
    pos = 1.0 / (1.0 + 10.0 ** (ph - PKA_NTERM))
    for aa, pka in PKA_POS.items():
        pos += seq.count(aa) / (1.0 + 10.0 ** (ph - pka))
    neg = 1.0 / (1.0 + 10.0 ** (PKA_CTERM - ph))
    for aa, pka in PKA_NEG.items():
        neg += seq.count(aa) / (1.0 + 10.0 ** (pka - ph))
    return pos - neg


def theoretical_pi(seq: str) -> float:
    """Compute theoretical isoelectric point (pI) by bisection."""
    lo, hi = 0.0, 14.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if net_charge(seq, mid) > 0.0:
            lo = mid
        else:
            hi = mid
    return round(0.5 * (lo + hi), 2)


def msa_col_of_residue(aligned_seq: str, target_pos_1based: int) -> int:
    """Map 1-based residue index in the unaligned MSA sequence to 0-based MSA column."""
    res_idx = 0
    for col, ch in enumerate(aligned_seq):
        if ch != "-":
            res_idx += 1
            if res_idx == target_pos_1based:
                return col
    raise ValueError(f"Position {target_pos_1based} out of range")


def nterm_start_in_uniprot(msa_ungapped: str, full_seq: str) -> int:
    """Return 0-based start index of the PANTHER-aligned N-terminal segment in full_seq."""
    for k in (12, 10, 8):
        probe = msa_ungapped[:k]
        if probe and probe in full_seq:
            return full_seq.index(probe)
        # PANTHER sometimes retains M1 while an extended model has a non-M residue or vice versa
        probe_no_m = msa_ungapped[1 : k + 1]
        if probe_no_m and probe_no_m in full_seq:
            return max(full_seq.index(probe_no_m) - 1, 0)
    return 0


def pairwise_identity(aln_a: str, aln_b: str) -> tuple[float, int]:
    """Compute percent identity over shared non-gap alignment columns."""
    matches = 0
    shared = 0
    for a, b in zip(aln_a, aln_b):
        if a != "-" and b != "-":
            shared += 1
            if a == b:
                matches += 1
    pct = round(100.0 * matches / shared, 1) if shared else 0.0
    return pct, shared


def main() -> None:
    rel = PantherRelease(RELEASE_DB)
    tree = rel.tree("PTHR35826")
    aln_map = rel.alignment("PTHR35826")
    assert tree is not None

    db = sqlite3.connect(RELEASE_DB)
    leaf_acc = dict(
        db.execute("SELECT an, accession FROM leaf WHERE family='PTHR35826'").fetchall()
    )

    indexed_members: set[str] = set()
    if MEMBER_INDEX.exists():
        for line in MEMBER_INDEX.read_text().splitlines():
            if "\tPTHR35826" in line:
                indexed_members.add(line.split("\t", 1)[0])

    aln_mouse = aln_map["AN20"]
    aln_human = aln_map["AN15"]

    # MSA columns anchored on mouse Spmip1 (UniProtKB:B9EJX3, 177 aa, sv=1; MSA has 1..176)
    col_q12 = msa_col_of_residue(aln_mouse, 12)
    col_f14 = msa_col_of_residue(aln_mouse, 14)
    col_w15 = msa_col_of_residue(aln_mouse, 15)
    col_w29 = msa_col_of_residue(aln_mouse, 29)
    col_t133 = msa_col_of_residue(aln_mouse, 133)
    col_n134 = msa_col_of_residue(aln_mouse, 134)
    col_f135 = msa_col_of_residue(aln_mouse, 135)
    col_y137 = msa_col_of_residue(aln_mouse, 137)
    col_g138 = msa_col_of_residue(aln_mouse, 138)
    col_w139 = msa_col_of_residue(aln_mouse, 139)
    col_f161 = msa_col_of_residue(aln_mouse, 161)
    col_r162 = msa_col_of_residue(aln_mouse, 162)
    col_g165 = msa_col_of_residue(aln_mouse, 165)

    leaves = sorted(tree.leaves_below(tree.root), key=lambda x: int(x[2:]))
    rows_out: list[dict[str, object]] = []

    for an in leaves:
        node = tree.nodes[an]
        sf = tree.subfamily_of.get(an, "")
        acc = leaf_acc[an]
        org = (node.long_id or "").split("|")[0]
        gene_tok = (node.long_id or "").split("|")[1] if "|" in (node.long_id or "") else ""
        aln_seq = aln_map.get(an, "")
        msa_ungapped = aln_seq.replace("-", "")
        in_go_index = "yes" if acc in indexed_members else "no"

        id_human, _ = pairwise_identity(aln_seq, aln_human)
        id_mouse, _ = pairwise_identity(aln_seq, aln_mouse)

        nterm_sig = f"{aln_seq[col_q12]}{aln_seq[col_f14]}{aln_seq[col_w15]}_{aln_seq[col_w29]}"
        has_nterm_aromatics = (
            "yes"
            if aln_seq[col_f14] in "FWYLVC" and aln_seq[col_w15] in "WFYL" and aln_seq[col_w29] == "W"
            else "no"
        )
        snyg_sig = (
            f"{aln_seq[col_t133]}{aln_seq[col_n134]}{aln_seq[col_f135]}"
            f"x{aln_seq[col_y137]}{aln_seq[col_g138]}{aln_seq[col_w139]}"
        )
        cterm_sig = f"{aln_seq[col_f161]}{aln_seq[col_r162]}_{aln_seq[col_g165]}"
        has_cterm_tail = "yes" if aln_seq[col_f161] in "FY" else "no"

        seq_file = SEQ_CACHE / f"{acc}.seq"
        sv_file = SEQ_CACHE / f"{acc}.sv"
        if acc in INACTIVE_LEAVES or not seq_file.exists():
            rows_out.append(
                {
                    "an": an,
                    "subfamily": sf,
                    "organism": org,
                    "gene_id": gene_tok,
                    "uniprot": acc,
                    "in_go_member_index": in_go_index,
                    "uniprot_status": INACTIVE_LEAVES.get(acc, "MISSING"),
                    "seq_version": "-",
                    "panther_msa_len": len(msa_ungapped),
                    "uniprot_len": "-",
                    "nterm_offset_aa": "-",
                    "theoretical_pI": "-",
                    "net_charge_pH7_4": "-",
                    "pro_pct_full": "-",
                    "nterm_helix_Q12_F14_W15_W29": nterm_sig,
                    "nterm_helix_conserved": has_nterm_aromatics,
                    "snyg_motif_133_139": snyg_sig,
                    "ygw_pos_uniprot": "-",
                    "cterm_motif_F161_R162_G165": cterm_sig,
                    "cterm_tail_present": has_cterm_tail,
                    "pct_id_vs_human_SPMIP1": id_human,
                    "pct_id_vs_mouse_Spmip1": id_mouse,
                }
            )
            continue

        seq = seq_file.read_text().strip()
        sv = sv_file.read_text().strip() if sv_file.exists() else "1"
        nterm_off = nterm_start_in_uniprot(msa_ungapped, seq)
        m_ygw = re.search(r"YGW", seq)
        ygw_pos = f"{m_ygw.start() + 1}-{m_ygw.end()}" if m_ygw else "none"

        rows_out.append(
            {
                "an": an,
                "subfamily": sf,
                "organism": org,
                "gene_id": gene_tok,
                "uniprot": acc,
                "in_go_member_index": in_go_index,
                "uniprot_status": "ACTIVE",
                "seq_version": sv,
                "panther_msa_len": len(msa_ungapped),
                "uniprot_len": len(seq),
                "nterm_offset_aa": nterm_off,
                "theoretical_pI": f"{theoretical_pi(seq):.2f}",
                "net_charge_pH7_4": f"{net_charge(seq, 7.4):+.1f}",
                "pro_pct_full": f"{100.0 * seq.count('P') / len(seq):.1f}",
                "nterm_helix_Q12_F14_W15_W29": nterm_sig,
                "nterm_helix_conserved": has_nterm_aromatics,
                "snyg_motif_133_139": snyg_sig,
                "ygw_pos_uniprot": ygw_pos,
                "cterm_motif_F161_R162_G165": cterm_sig,
                "cterm_tail_present": has_cterm_tail,
                "pct_id_vs_human_SPMIP1": id_human,
                "pct_id_vs_mouse_Spmip1": id_mouse,
            }
        )

    fieldnames = list(rows_out[0].keys())
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    active = [r for r in rows_out if r["uniprot_status"] == "ACTIVE"]
    print(f"Wrote {len(rows_out)} rows to {OUT_TSV} ({len(active)} active, {len(rows_out) - len(active)} inactive).")
    for sf in ["PTHR35826:SF2", "PTHR35826:SF5", "PTHR35826:SF1"]:
        sub_all = [r for r in rows_out if r["subfamily"] == sf]
        sub_act = [r for r in active if r["subfamily"] == sf]
        nterm_y = sum(1 for r in sub_act if r["nterm_helix_conserved"] == "yes")
        ygw_y = sum(1 for r in sub_act if r["ygw_pos_uniprot"] != "none")
        cterm_y = sum(1 for r in sub_act if r["cterm_tail_present"] == "yes")
        ext = [(r["organism"], r["uniprot"], r["nterm_offset_aa"], r["uniprot_len"]) for r in sub_act if int(r["nterm_offset_aa"]) >= 10]
        print(
            f"{sf}: total={len(sub_all)}, active={len(sub_act)}, "
            f"nterm_conserved={nterm_y}/{len(sub_act)}, YGW={ygw_y}/{len(sub_act)}, "
            f"cterm_tail={cterm_y}/{len(sub_act)}, nterm_ext>=10={ext}"
        )


if __name__ == "__main__":
    main()
