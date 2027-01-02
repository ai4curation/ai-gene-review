#!/usr/bin/env python3
"""Non-circular sequence, phylogenetic, and structural-motif survey of PANTHER PTHR31017.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (via `PantherRelease` / `sqlite3`),
without touching `PTHR31017-entries.csv`, `PTHR31017-paint.tsv`, or any `*-ai-review.yaml`.

Outputs:
- `survey.tsv`: per-leaf quantitative profile across all 84 leaves of PTHR31017
- stdout summary of clade architecture, sequence lengths, tripartite DENN alignment
  coverage, active-site / Rab8-interface residue conservation, and Kyte-Doolittle
  19-aa hydropathy across the family and inside the cDENN hydrophobic core.
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path
from statistics import median

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
    parse_long_id,
)

FAMILY_ID = "PTHR31017"

# Kyte & Doolittle (1982) hydropathy scale
KD_SCALE: dict[str, float] = {
    "I": 4.5,
    "V": 4.2,
    "L": 3.8,
    "F": 2.8,
    "C": 2.5,
    "M": 1.9,
    "A": 1.8,
    "G": -0.4,
    "T": -0.7,
    "S": -0.8,
    "W": -0.9,
    "Y": -1.3,
    "P": -1.6,
    "H": -3.2,
    "E": -3.5,
    "Q": -3.5,
    "D": -3.5,
    "N": -3.5,
    "K": -3.9,
    "R": -4.5,
}

# Functional anchor positions on S. cerevisiae Avl9 (UniProtKB:Q12500) from
# Harsay & Schekman 2007 (PMID:17229886) and Vignogna & Fromme 2026 (PMID:42714338)
ANCHOR_ACC = "Q12500"
ANCHOR_SITES: list[tuple[str, int, str]] = [
    ("udenn_g52", 52, "G"),
    ("udenn_arg_finger", 116, "R"),
    ("rab8_siteB_i141", 141, "I"),
    ("rab8_siteB_g185", 185, "G"),
    ("rab8_siteA_f261", 261, "F"),
    ("rab8_siteA_f272", 272, "F"),
    ("rab8_siteB_d370", 370, "D"),
    ("rab8_siteA_l461", 461, "L"),
]

# Reference domain boundaries on human AVL9 (UniProtKB:Q8NBF6) to partition MSA columns:
# uDENN: 51-161, cDENN: 173-341, dDENN: 363-508; putative UniProt TRANSMEM: 204-229
HUMAN_AVL9_ACC = "Q8NBF6"

FOCUS_ACCESSIONS = [
    "Q12500",  # yeast AVL9 (SF1)
    "Q8NBF6",  # human AVL9 (SF1)
    "Q80U56",  # mouse Avl9 (SF1)
    "Q9VYB2",  # fly CG11178 (SF1)
    "A4D1U4",  # human DENND11 (SF2)
    "Q3UHG7",  # mouse Dennd11 (SF2)
    "Q0PGW2",  # rat Dennd11 / LCHN (SF2)
    "Q1LX49",  # zebrafish dennd11 (SF2)
]


def max_kd_window(seq: str, window: int = 19) -> tuple[float, int]:
    """Return `(max_mean_kd, start_1based)` across all `window`-residue slices."""
    if len(seq) < window:
        vals = [KD_SCALE.get(aa, 0.0) for aa in seq]
        return (sum(vals) / len(vals) if vals else 0.0, 1)
    scores = [KD_SCALE.get(aa, 0.0) for aa in seq]
    cur = sum(scores[:window])
    best = cur
    best_idx = 0
    for i in range(1, len(scores) - window + 1):
        cur += scores[i + window - 1] - scores[i - 1]
        if cur > best:
            best = cur
            best_idx = i
    return (best / window, best_idx + 1)


def mean_kd_slice(seq: str, start_1based: int, end_1based: int) -> float:
    """Mean Kyte-Doolittle hydropathy across inclusive 1-based slice `[start, end]`."""
    sub = seq[max(0, start_1based - 1) : min(len(seq), end_1based)]
    if not sub:
        return 0.0
    return sum(KD_SCALE.get(aa, 0.0) for aa in sub) / len(sub)


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    pr = PantherRelease(DEFAULT_DB)
    tree = pr.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {DEFAULT_DB}")
    aln = pr.alignment(FAMILY_ID)
    seqs = pr.sequences(FAMILY_ID)

    # Index leaves by AN and accession
    leaves_an = sorted(tree.leaves_below(tree.root), key=lambda a: int(a[2:]))
    acc_to_an: dict[str, str] = {}
    for an in leaves_an:
        lid = parse_long_id(tree.nodes[an].long_id)
        if lid.accession:
            acc_to_an[lid.accession] = an

    # Map anchor positions (Q12500) to 0-based MSA columns
    anchor_an = acc_to_an[ANCHOR_ACC]
    anchor_seq = seqs[tree.nodes[anchor_an].long_id]
    anchor_emb = embed_row(aln[anchor_an], anchor_seq)
    site_cols: dict[str, int] = {}
    for site_name, pos, expected_aa in ANCHOR_SITES:
        actual_aa = anchor_seq[pos - 1]
        if actual_aa != expected_aa:
            raise ValueError(f"{ANCHOR_ACC} pos {pos}: expected {expected_aa}, got {actual_aa}")
        col = column_of_position(anchor_emb, pos)
        if col is None:
            raise ValueError(f"{ANCHOR_ACC} pos {pos} not in match columns")
        site_cols[site_name] = col

    # Map human AVL9 (Q8NBF6) domain ranges and putative TM segment (204..229) to MSA columns
    h_an = acc_to_an[HUMAN_AVL9_ACC]
    h_seq = seqs[tree.nodes[h_an].long_id]
    h_emb = embed_row(aln[h_an], h_seq)

    def cols_in_range(start_pos: int, end_pos: int) -> list[int]:
        return [c for c, (p, _) in enumerate(h_emb) if start_pos <= p <= end_pos]

    udenn_cols = cols_in_range(51, 161)
    cdenn_cols = cols_in_range(173, 341)
    ddenn_cols = cols_in_range(363, 508)
    cdenn_tm_cols = cols_in_range(204, 229)

    msa_len = len(aln[anchor_an])

    rows_out: list[dict[str, object]] = []
    for an in leaves_an:
        node = tree.nodes[an]
        lid = parse_long_id(node.long_id)
        sf = tree.subfamily_of.get(an, "")
        ptn = tree.ptn_of.get(an, "")
        seq = seqs.get(node.long_id, "")
        row_str = aln[an]
        emb = embed_row(row_str, seq)

        match_res = sum(1 for c in row_str if c != "-")
        udenn_cov = sum(1 for c in udenn_cols if row_str[c] != "-") / len(udenn_cols)
        cdenn_cov = sum(1 for c in cdenn_cols if row_str[c] != "-") / len(cdenn_cols)
        ddenn_cov = sum(1 for c in ddenn_cols if row_str[c] != "-") / len(ddenn_cols)

        max_kd19, max_kd19_start = max_kd_window(seq, 19)

        # Equivalent hydrophobic segment aligned to human AVL9 204..229 inside cDENN
        tm_positions = [emb[c][0] for c in cdenn_tm_cols if emb[c][0] > 0]
        if tm_positions:
            cdenn_seg_kd = mean_kd_slice(seq, min(tm_positions), max(tm_positions))
        else:
            cdenn_seg_kd = 0.0

        # Pairwise identity to yeast Q12500 and human DENND11 A4D1U4
        pw_yeast = pairwise_alignment_stats(row_str, aln[anchor_an])
        pw_dennd11 = pairwise_alignment_stats(row_str, aln[acc_to_an["A4D1U4"]])

        rec: dict[str, object] = {
            "an_id": an,
            "ptn_id": ptn,
            "organism": lid.organism,
            "gene_db": f"{lid.db}:{lid.gene_id}",
            "uniprot_acc": lid.accession,
            "subfamily": sf,
            "seq_len": len(seq),
            "msa_matched_cols": match_res,
            "msa_coverage": round(match_res / msa_len, 4),
            "udenn_cov": round(udenn_cov, 4),
            "cdenn_cov": round(cdenn_cov, 4),
            "ddenn_cov": round(ddenn_cov, 4),
            "pct_id_to_yeast_avl9": round(pw_yeast.identity * 100.0, 2) if pw_yeast else 0.0,
            "pct_id_to_human_dennd11": round(pw_dennd11.identity * 100.0, 2) if pw_dennd11 else 0.0,
            "max_kd19": round(max_kd19, 3),
            "max_kd19_start": max_kd19_start,
            "cdenn_204_229_kd": round(cdenn_seg_kd, 3),
        }

        for site_name, _, _ in ANCHOR_SITES:
            col = site_cols[site_name]
            pos_in_seq, unambig = emb[col]
            if pos_in_seq == 0:
                rec[f"{site_name}_aa"] = "-"
                rec[f"{site_name}_pos"] = ""
            else:
                rec[f"{site_name}_aa"] = seq[pos_in_seq - 1]
                rec[f"{site_name}_pos"] = pos_in_seq
                if not unambig:
                    rec[f"{site_name}_pos"] = f"{pos_in_seq}*"

        rows_out.append(rec)

    survey_path = out_dir / "survey.tsv"
    fieldnames = list(rows_out[0].keys())
    with survey_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Print structured summary
    species = {r["organism"] for r in rows_out}
    print(f"Family {FAMILY_ID}: {len(rows_out)} leaves across {len(species)} species; MSA columns={msa_len}")
    print(
        f"Domain column counts (mapped via Q8NBF6): uDENN={len(udenn_cols)} cols "
        f"(cols {min(udenn_cols)}..{max(udenn_cols)}), cDENN={len(cdenn_cols)} cols "
        f"(cols {min(cdenn_cols)}..{max(cdenn_cols)}), dDENN={len(ddenn_cols)} cols "
        f"(cols {min(ddenn_cols)}..{max(ddenn_cols)})"
    )

    for sf in ["PTHR31017:SF1", "PTHR31017:SF2"]:
        sub = [r for r in rows_out if r["subfamily"] == sf]
        lens = [int(r["seq_len"]) for r in sub]
        orgs = sorted({str(r["organism"]) for r in sub})
        kd_vals = [float(r["max_kd19"]) for r in sub]
        c_kd = [float(r["cdenn_204_229_kd"]) for r in sub]
        u_cov = [float(r["udenn_cov"]) for r in sub]
        c_cov = [float(r["cdenn_cov"]) for r in sub]
        d_cov = [float(r["ddenn_cov"]) for r in sub]
        print(f"\n=== {sf} (n={len(sub)}, species={len(orgs)}) ===")
        print(f"  Lengths: min={min(lens)}, median={median(lens):.1f}, mean={sum(lens)/len(lens):.1f}, max={max(lens)}")
        print(
            f"  Mean domain match occupancy: uDENN={sum(u_cov)/len(u_cov):.3f}, "
            f"cDENN={sum(c_cov)/len(c_cov):.3f}, dDENN={sum(d_cov)/len(d_cov):.3f}"
        )
        print(
            f"  Max 19-aa KD hydropathy: min={min(kd_vals):.3f}, median={median(kd_vals):.3f}, "
            f"max={max(kd_vals):.3f} (leaves >= 1.8: {sum(1 for x in kd_vals if x >= 1.8)}/{len(sub)})"
        )
        print(
            f"  cDENN 204-229 equivalent segment KD: min={min(c_kd):.3f}, "
            f"median={median(c_kd):.3f}, max={max(c_kd):.3f}"
        )
        print(f"  Organisms: {', '.join(orgs)}")
        for site_name, pos, exp_aa in ANCHOR_SITES:
            cnt = Counter(str(r[f"{site_name}_aa"]) for r in sub)
            top_str = ", ".join(f"{k}:{v}" for k, v in cnt.most_common())
            print(f"  Site {site_name} (Q12500 {exp_aa}{pos}, col {site_cols[site_name]}): {top_str}")

    print("\n=== Focus Proteins ===")
    by_acc = {str(r["uniprot_acc"]): r for r in rows_out}
    for acc in FOCUS_ACCESSIONS:
        r = by_acc[acc]
        print(
            f"  {acc} ({r['organism']} {r['subfamily']} {r['ptn_id']}): len={r['seq_len']}, "
            f"uDENN={r['udenn_cov']}, cDENN={r['cdenn_cov']}, dDENN={r['ddenn_cov']}, "
            f"G52={r['udenn_g52_aa']}{r['udenn_g52_pos']}, "
            f"Arg={r['udenn_arg_finger_aa']}{r['udenn_arg_finger_pos']}, "
            f"siteB=({r['rab8_siteB_i141_aa']}{r['rab8_siteB_i141_pos']},"
            f"{r['rab8_siteB_g185_aa']}{r['rab8_siteB_g185_pos']},"
            f"{r['rab8_siteB_d370_aa']}{r['rab8_siteB_d370_pos']}), "
            f"siteA=({r['rab8_siteA_f261_aa']}{r['rab8_siteA_f261_pos']},"
            f"{r['rab8_siteA_f272_aa']}{r['rab8_siteA_f272_pos']},"
            f"{r['rab8_siteA_l461_aa']}{r['rab8_siteA_l461_pos']}), "
            f"maxKD19={r['max_kd19']}@{r['max_kd19_start']}, cDENN_204_229_KD={r['cdenn_204_229_kd']}"
        )


if __name__ == "__main__":
    main()
