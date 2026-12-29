#!/usr/bin/env python3
"""Reproducible, strictly non-circular sequence, topology, and motif survey of PANTHER:PTHR13610.

Input (exclusively):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 family tree, MSA, and native sequences)

Never reads GOA annotations, PAINT node/leaf assertions, UniProt comment/GO lines,
or curated review files. Every motif window and 1-based Met1-inclusive residue
coordinate is extracted and verified directly against ungapped native leaf sequences.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
FAMILY_ID = "PTHR13610"
PANTHER_DB = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
SURVEY_TSV = HERE / "survey.tsv"

# Reference anchor: human ATPSCKMT (UniProtKB:Q6P4H8, 233 aa, AN66 in PANTHER 19.0)
ANCHOR_AN = "AN66"
ANCHOR_ACC = "Q6P4H8"

ANCHOR_SITES = {
    "premt_pro": 61,         # N-cap proline of preMT cassette (61-PALRKVCLPFVPATT-75)
    "premt_arom": 70,        # Conserved aromatic (Phe70 in ATPSCKMT; Tyr57 in ANTKMT)
    "premt_cap": 74,         # N-cap polar Thr74/Ser61 upstream of helix alpha-Z
    "motif_i_asp": 94,       # Motif I SAM loop Asp94 (93-VDIGSGDGRIVI-104; D94A dead)
    "motif_i_gly1": 96,      # Motif I first glycine Gly96 (G36 in aKMT)
    "motif_i_pos4": 97,      # Motif I position 4: Ser97 in mitochondrial clade vs Cys in aKMT/SF11/SF20
    "motif_i_gly2": 98,      # Motif I second glycine Gly98
    "motif_i_asp2": 99,      # Motif I central aspartate Asp99
    "motif_i_gly3": 100,     # Motif I third glycine Gly100
    "post_i_acidic": 117,    # Motif Post-I SAM-ribose diol carboxylate Glu117 (E117A/E105A/E59A dead)
    "adenine_acidic": 145,   # SAM-adenine loop Asp145 / Asn87
    "adenine_arom": 147,     # SAM-adenine loop Trp147 / Phe89
    "beta4_start": 157,      # Beta-4 substrate-pocket motif start Val157 (157-VVIFGVP-163)
    "beta4_arom": 160,       # Beta-4 aromatic Phe160 (F148 in ANTKMT)
    "beta4_mid": 161,        # Beta-4 Gly161 (ATPSCKMT/SF9) vs Leu149 (ANTKMT/SF18)
    "cterm_trp": 207,        # Beta-7 lysine-channel aromatic 1 Trp207 (W195 in ANTKMT; Y153 in aKMT)
    "cterm_tyr": 209,        # Beta-7 lysine-channel aromatic 2 Tyr209 (Y197 in ANTKMT; Y155 in aKMT)
}

KD_HYDROPATHY = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5, "M": 1.9, "A": 1.8,
    "G": -0.4, "T": -0.7, "S": -0.8, "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2,
    "E": -3.5, "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}


def native_window(seq: str, pos_1based: int, left: int, right: int) -> str:
    """Slice an ungapped native window around 1-based pos_1based and assert zero gaps."""
    if pos_1based <= 0 or pos_1based > len(seq):
        return "MISSING"
    start = max(0, pos_1based - 1 - left)
    end = min(len(seq), pos_1based + right)
    sub = seq[start:end]
    assert "-" not in sub and "." not in sub, f"Gap in native slice: {sub}"
    return f"{start + 1}-{sub}-{end}"


def max_nt_tm_kd(seq: str, motif_i_pos: int, window: int = 19) -> tuple[float | None, str]:
    """Compute maximum 19-aa Kyte-Doolittle hydropathy in the N-terminal segment before Motif I."""
    cutoff = motif_i_pos - 1 if motif_i_pos > 0 else min(len(seq), 120)
    nt = seq[:cutoff]
    if len(nt) < window:
        return None, "NONE"
    best_kd: float | None = None
    best_win = "NONE"
    for i in range(len(nt) - window + 1):
        seg = nt[i : i + window]
        score = sum(KD_HYDROPATHY.get(ch, 0.0) for ch in seg) / window
        if best_kd is None or score > best_kd:
            best_kd = score
            best_win = f"{i + 1}-{seg}-{i + window}"
    return best_kd, best_win


def classify_premt(nt_seq: str) -> tuple[str, str]:
    """Classify the N-terminal preMT targeting/dimerization cassette upstream of Motif I.

    ATPSCKMT_N (PF27912-type): gapless 14-aa cassette P[AGST][LFMIYV][RNKH]...P[FYWH][VILA]P[ATSV][TSN]
    ANTKMT_N (PF28400-type): 4-aa-inserted 18-aa cassette PG[FILMV][RKHA][RKQVA][LIVM]P.{4}VP[YFWH]
    """
    m_ant = re.search(r"(PG[FILMV][RKHA][RKQVA][LIVM]P[A-Z]{4}VP[YFWH][A-Z]{4})", nt_seq)
    if m_ant:
        start = m_ant.start() + 1
        end = m_ant.end()
        return "ANTKMT_N", f"{start}-{m_ant.group(1)}-{end}"

    m_atpsc = re.search(
        r"(P[AGST][LFMIYV][RNKH][A-Z]{2,5}P[FYWH][VILA]P[ATSV][TSN])", nt_seq
    )
    if m_atpsc:
        start = m_atpsc.start() + 1
        end = m_atpsc.end()
        return "ATPSCKMT_N", f"{start}-{m_atpsc.group(1)}-{end}"

    return "NONE", "NONE"


def fmt_res(res_tuple: tuple[str, int]) -> str:
    ch, pos = res_tuple
    return f"{ch}{pos}" if pos > 0 else "-"


def classify_leaf(
    has_tm: bool,
    premt_class: str,
    res_map: dict[str, tuple[str, int]],
) -> tuple[bool, bool, str]:
    """Assign sequence-intrinsic mechanistic class without consulting GO or PAINT."""
    d_i = res_map["motif_i_asp"][0]
    g1_i = res_map["motif_i_gly1"][0]
    g2_i = res_map["motif_i_gly2"][0]
    d2_i = res_map["motif_i_asp2"][0]
    g3_i = res_map["motif_i_gly3"][0]
    post_e = res_map["post_i_acidic"][0]

    motif_i_ok = d_i in ("D", "E") and g1_i == "G" and g2_i in ("G", "A") and g3_i in ("G", "A")
    post_i_ok = post_e in ("E", "D")
    catalytic_intact = motif_i_ok and post_i_ok
    strict_dxgxgdg = motif_i_ok and d2_i == "D" and post_i_ok

    if not catalytic_intact:
        return False, False, "MOTIF_I_DEGENERATE_7BS"
    if premt_class == "ANTKMT_N" and has_tm:
        return True, strict_dxgxgdg, "ANTKMT_PREMT_TM_7BS"
    if premt_class == "ATPSCKMT_N" and has_tm:
        return True, strict_dxgxgdg, "ATPSCKMT_PREMT_TM_7BS"
    if has_tm:
        return True, strict_dxgxgdg, "DIVERGENT_NTERM_TM_7BS"
    return True, strict_dxgxgdg, "UNANCHORED_AKMT_7BS"


def ancestor_ptns(tree, an: str) -> set[str]:
    out: set[str] = set()
    cur: str | None = an
    while cur is not None:
        ptn = tree.ptn_of.get(cur)
        if ptn:
            out.add(ptn)
        cur = tree.nodes[cur].parent
    return out


def main() -> None:
    rel = PantherRelease(PANTHER_DB)
    tree = rel.tree(FAMILY_ID)
    msa = rel.alignment(FAMILY_ID)
    panther_seqs = rel.sequences(FAMILY_ID)

    anchor_long = tree.nodes[ANCHOR_AN].long_id
    assert anchor_long is not None and ANCHOR_ACC in anchor_long
    anchor_seq = panther_seqs[anchor_long]
    anchor_emb = embed_row(msa[ANCHOR_AN], anchor_seq)
    assert anchor_emb is not None
    anchor_cols: dict[str, int] = {}
    for k, pos in ANCHOR_SITES.items():
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Anchor position {pos} ({k}) not aligned"
        anchor_cols[k] = col

    rows: list[dict[str, str]] = []
    by_sf_class: dict[str, Counter[str]] = defaultdict(Counter)
    by_clade_stats: dict[str, Counter[str]] = defaultdict(Counter)

    for an in sorted(tree.nodes, key=lambda x: int(x[2:])):
        nd = tree.nodes[an]
        if nd.event != "LEAF" or not nd.long_id:
            continue
        sf = tree.subfamily_of.get(an, "")
        ptn = tree.ptn_of.get(an, "")
        org_code = nd.long_id.split("|")[0]
        m_acc = re.search(r"UniProtKB=([A-Z0-9]+)", nd.long_id)
        acc = m_acc.group(1) if m_acc else nd.long_id
        native_seq = panther_seqs[nd.long_id]
        assert "-" not in native_seq, f"Unexpected gap in native sequence {an}"

        emb = embed_row(msa[an], native_seq)
        assert emb is not None, f"embed_row failed on {an}"

        res_map: dict[str, tuple[str, int]] = {}
        for k, col in anchor_cols.items():
            pos_1, _certain = emb[col]
            ch = msa[an][col].upper()
            if pos_1 > 0:
                assert native_seq[pos_1 - 1] == ch, (
                    f"Mismatch at {an} {k}: native {native_seq[pos_1 - 1]} vs MSA {ch}"
                )
                res_map[k] = (ch, pos_1)
            else:
                res_map[k] = ("-", 0)

        motif_i_pos = res_map["motif_i_asp"][1]
        kd_score, tm_win = max_nt_tm_kd(native_seq, motif_i_pos, window=19)
        has_tm = kd_score is not None and kd_score >= 1.35

        nt_cutoff = motif_i_pos - 1 if motif_i_pos > 0 else min(len(native_seq), 120)
        premt_class, premt_win = classify_premt(native_seq[:nt_cutoff])

        catalytic_intact, strict_dxgxgdg, mech_class = classify_leaf(
            has_tm, premt_class, res_map
        )

        anc = ancestor_ptns(tree, an)
        if "PTN000341005" in anc:
            major_clade = "PTN000341005_EUK_MITO"
        elif "PTN008550029" in anc:
            major_clade = "PTN008550029_SF20_PROTIST"
        elif "PTN002491915" in anc:
            major_clade = "PTN002491915_EUK_SF11"
        elif "PTN002670764" in anc:
            major_clade = "PTN002670764_PROK_SF11"
        else:
            major_clade = "OTHER"

        by_sf_class[sf][mech_class] += 1
        by_clade_stats[major_clade]["total"] += 1
        if has_tm:
            by_clade_stats[major_clade]["has_tm"] += 1
        if premt_class != "NONE":
            by_clade_stats[major_clade][f"premt_{premt_class}"] += 1
        if catalytic_intact:
            by_clade_stats[major_clade]["catalytic_intact"] += 1
        if strict_dxgxgdg:
            by_clade_stats[major_clade]["strict_dxgxgdg"] += 1
        by_clade_stats[major_clade][f"pos4_{res_map['motif_i_pos4'][0]}"] += 1

        rows.append(
            {
                "an_id": an,
                "ptn_id": ptn,
                "major_clade": major_clade,
                "subfamily": sf,
                "org_code": org_code,
                "uniprot_id": acc,
                "seq_len": str(len(native_seq)),
                "nt_tm19_kd": f"{kd_score:.2f}" if kd_score is not None else "NA",
                "has_nt_tm": str(has_tm),
                "nt_tm19_window": tm_win,
                "premt_class": premt_class,
                "premt_window": premt_win,
                "premt_pro": fmt_res(res_map["premt_pro"]),
                "premt_arom": fmt_res(res_map["premt_arom"]),
                "premt_cap": fmt_res(res_map["premt_cap"]),
                "motif_i_window": native_window(native_seq, res_map["motif_i_asp"][1], 1, 10),
                "motif_i_asp": fmt_res(res_map["motif_i_asp"]),
                "motif_i_gly1": fmt_res(res_map["motif_i_gly1"]),
                "motif_i_pos4": fmt_res(res_map["motif_i_pos4"]),
                "motif_i_gly2": fmt_res(res_map["motif_i_gly2"]),
                "motif_i_asp2": fmt_res(res_map["motif_i_asp2"]),
                "motif_i_gly3": fmt_res(res_map["motif_i_gly3"]),
                "post_i_window": native_window(native_seq, res_map["post_i_acidic"][1], 3, 5),
                "post_i_acidic": fmt_res(res_map["post_i_acidic"]),
                "adenine_acidic": fmt_res(res_map["adenine_acidic"]),
                "adenine_arom": fmt_res(res_map["adenine_arom"]),
                "beta4_window": native_window(native_seq, res_map["beta4_arom"][1], 3, 3),
                "beta4_mid": fmt_res(res_map["beta4_mid"]),
                "cterm_trp": fmt_res(res_map["cterm_trp"]),
                "cterm_tyr": fmt_res(res_map["cterm_tyr"]),
                "catalytic_core_intact": str(catalytic_intact),
                "strict_dxgxgdg": str(strict_dxgxgdg),
                "mechanistic_class": mech_class,
            }
        )

    fieldnames = list(rows[0].keys())
    with SURVEY_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {SURVEY_TSV.relative_to(REPO_ROOT)}")
    print("\n=== Subfamily x Mechanistic Class ===")
    for sf in sorted(by_sf_class):
        print(f"  {sf}: {dict(by_sf_class[sf])}")
    print("\n=== Major Clade Summary ===")
    for cl in sorted(by_clade_stats):
        print(f"  {cl}: {dict(by_clade_stats[cl])}")
    print("\n=== N-Terminal TM Hydropathy (KD) Sensitivity Near 1.35 ===")
    near = [
        r for r in rows
        if r["nt_tm19_kd"] != "NA" and 1.20 <= float(r["nt_tm19_kd"]) <= 1.45
    ]
    for r in sorted(near, key=lambda x: float(x["nt_tm19_kd"])):
        print(
            f"  {r['an_id']} {r['major_clade']} {r['subfamily']} "
            f"{r['org_code']} {r['uniprot_id']}: KD={r['nt_tm19_kd']} has_tm={r['has_nt_tm']}"
        )


if __name__ == "__main__":
    main()
