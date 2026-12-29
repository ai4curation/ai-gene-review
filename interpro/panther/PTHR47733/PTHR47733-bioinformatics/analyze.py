#!/usr/bin/env python3
"""Non-circular sequence, hydropathy, domain-loss, and MSA conservation analysis of PANTHER:PTHR47733.

Reads ONLY the PANTHER 19.0 release tree, alignment, and full-length leaf sequences from
``.cache/panther_release/PANTHER19.0.sqlite``, plus the raw ``SQ`` sequence block of
committed ``genes/rat/Atxn7l3b/Atxn7l3b-uniprot.txt`` to verify 97/97 amino-acid identity
between PANTHER 19.0 rat leaf ``D3ZFQ1`` and active GRCr8 UniProtKB record ``A0ABK0L834``
(zero reads of GOA, PAINT, Ensembl, or UniProt functional/comment/feature lines).

Quantifies across all 11 Eutheria PTHR47733 reference-tree leaves (and compares against
parental human ATXN7L3 UniProtKB:Q14CW9 and mouse Atxn7l3 UniProtKB:A2AWT3 in PTHR46367
from the same SQLite database):
1. Sequence length, net charge, and Kyte-Doolittle 19-residue hydropathy (max_kd19),
   verifying soluble non-transmembrane cytoplasmic architecture across 11/11 leaves.
2. Exact colinear conservation of the N-terminal Sus1/ENY2-binding amphipathic alpha-helix
   hydrophobic stripe (Leu14, Ile17/Leu17, Ile21, Tyr22, Leu25, Ile26 on human Q96GX2) and
   adjacent extended ENY2/USP-ZnF-UBP interface segment (Phe33, Cys34, His38, Arg39, Cys43,
   Gly44, Tyr45, Phe46, Leu48 on Q96GX2; aligned to Q14CW9 residues 3..51).
3. Complete evolutionary absence (0/11 leaves) of the parental ATXN7L3 Sgf11-type C2HC DUBm
   zinc finger (C-X2-C-X11-H-X3-C; Q14CW9 Cys86/Cys89/His101/Cys105), SCA7 C2HC zinc finger
   (C-X(9,10)-C-X5-C-X2-H; Q14CW9 Cys209/Cys220/Cys226/His229), and polybasic nuclear
   localization clusters ([KR]{4,}), which are 100% present in parental ATXN7L3/Atxn7l3.
4. Branch-specific sequence degeneration in the Felis catus paralog duplicate AN18
   (M3WWS3, ENSFCAG00000030072.3, branch length 0.158 under cat duplication AN17 /
   PTN002935843) versus canonical cat ortholog AN19 (M3XAS0, branch length 0.032):
   N-terminal Ile4Ser/Leu9Arg substitutions plus Phe33Leu, Gly44Asp, helix-breaking Leu48Pro,
   Arg71Cys, Pro73Gln, and 1-aa C-terminal truncation (96 aa).
"""

from __future__ import annotations

import csv
import re
import sqlite3
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY = "PTHR47733"
ANCHOR_AN = "AN5"  # HUMAN|HGNC=37931|UniProtKB=Q96GX2 (97 aa, sv=2)
PARENTAL_FAMILY = "PTHR46367"
PARENTAL_CONTROLS = ("Q14CW9", "A2AWT3")  # human ATXN7L3, mouse Atxn7l3 (347 aa)

# Kyte-Doolittle hydropathy scale (pure sequence biophysics)
KD = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

# Parental ATXN7L3 domain motifs positively validated on Q14CW9 and A2AWT3 in PTHR46367:
# 1) Sgf11-type DUBm-activating C2HC zinc finger (Q14CW9 C86-P-N-C89-...-H101-L-E-K-C105)
SGF11_DUBM_ZNF_RE = re.compile(r"C.{2}C.{10,13}H.{3}C")
# 2) SCA7 C2HC zinc finger (Q14CW9 C209-...-C220-...-C226-P-Q-H229)
SCA7_ZNF_RE = re.compile(r"C.{9,11}C.{5}C.{2}H")
# 3) Polybasic nuclear localization cluster (Q14CW9 KKAKKRK, KKKK, KKKKPK)
POLYBASIC_NLS_RE = re.compile(r"[KR]{4,}")

# Key N-terminal ENY2-binding amphipathic helix & extended interface positions on Q96GX2 (sv=2)
# (homologous to Q14CW9 residues +2: I6/M6, L11, L16, I19, I23, Y24, L27, V28, F35, C36, H40, R41, C45, G46, Y47, F48, L50)
SITES: list[tuple[str, int, tuple[str, ...]]] = [
    ("I4", 4, ("I", "V")),
    ("L9", 9, ("L",)),
    ("L14", 14, ("L",)),
    ("I17", 17, ("I", "L")),
    ("I21", 21, ("I",)),
    ("Y22", 22, ("Y",)),
    ("L25", 25, ("L",)),
    ("I26", 26, ("I", "V")),
    ("F33", 33, ("F",)),
    ("C34", 34, ("C",)),
    ("H38", 38, ("H",)),
    ("R39", 39, ("R",)),
    ("C43", 43, ("C",)),
    ("G44", 44, ("G",)),
    ("Y45", 45, ("Y",)),
    ("F46", 46, ("F",)),
    ("L48", 48, ("L",)),
]
HELIX_STRIPE_LABELS = ("I4", "L9", "L14", "I17", "I21", "Y22", "L25", "I26")
EXTENDED_INTERFACE_LABELS = ("F33", "C34", "H38", "R39", "C43", "G44", "Y45", "F46", "L48")


def max_kd_window(seq: str, window: int = 19) -> tuple[float, int]:
    """Return (max mean Kyte-Doolittle hydropathy, 1-based start) across ``seq``."""
    if len(seq) < window:
        if not seq:
            return 0.0, 0
        mean_val = sum(KD.get(aa, 0.0) for aa in seq) / len(seq)
        return round(mean_val, 3), 1
    best_score = -99.0
    best_pos = 1
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, 0.0) for aa in sub) / window
        if score > best_score:
            best_score = score
            best_pos = i + 1
    return round(best_score, 3), best_pos


def pct_identity(seq_a: str, seq_b: str) -> float:
    """Pairwise identity across equal-length aligned strings, ignoring double-gaps."""
    matches = 0
    compared = 0
    for a, b in zip(seq_a, seq_b):
        if a == "-" and b == "-":
            continue
        compared += 1
        if a == b:
            matches += 1
    return round(100.0 * matches / compared, 1) if compared else 0.0


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    pr = PantherRelease(db_path)

    # Validate domain regexes positively on parental ATXN7L3 / Atxn7l3 in PTHR46367
    parental_seqs = pr.sequences(PARENTAL_FAMILY)
    q14cw9_seq = ""
    with sqlite3.connect(db_path) as con:
        for ctrl_acc in PARENTAL_CONTROLS:
            row = con.execute(
                "SELECT family FROM leaf WHERE accession = ?", (ctrl_acc,)
            ).fetchone()
            assert row is not None and row[0] == PARENTAL_FAMILY, (
                f"Parental control {ctrl_acc} missing from {PARENTAL_FAMILY}"
            )
            matches = [
                s for lid, s in parental_seqs.items() if f"UniProtKB={ctrl_acc}" in lid
            ]
            assert matches, f"No sequence found for {ctrl_acc}"
            cseq = matches[0]
            assert SGF11_DUBM_ZNF_RE.search(cseq), f"SGF11_DUBM_ZNF_RE failed on {ctrl_acc}"
            assert SCA7_ZNF_RE.search(cseq), f"SCA7_ZNF_RE failed on {ctrl_acc}"
            assert POLYBASIC_NLS_RE.search(cseq), f"POLYBASIC_NLS_RE failed on {ctrl_acc}"
            if ctrl_acc == "Q14CW9":
                q14cw9_seq = cseq

    tree = pr.tree(FAMILY)
    assert tree is not None, f"{FAMILY} missing from {db_path}"
    msa = pr.alignment(FAMILY)
    seqs = pr.sequences(FAMILY)

    euarchontoglires_leaves = set(tree.leaves_below("AN1"))  # PTN002935834
    laurasiatheria_leaves = set(tree.leaves_below("AN12"))  # PTN002935839

    anchor_seq = seqs[tree.nodes[ANCHOR_AN].long_id]
    anchor_emb = embed_row(msa[ANCHOR_AN], anchor_seq)
    assert anchor_emb is not None

    # Verify colinear homology between Q96GX2[1..49] and parental Q14CW9[3..51]
    nterm_id_vs_atxn7l3 = pct_identity(anchor_seq[:49], q14cw9_seq[2:51])

    # Verify 100% sequence identity between PANTHER 19.0 RAT AN11 (D3ZFQ1) and committed
    # active GRCr8 UniProtKB record A0ABK0L834 (reading ONLY the raw SQ sequence block)
    rat_uniprot_path = repo_root / "genes" / "rat" / "Atxn7l3b" / "Atxn7l3b-uniprot.txt"
    in_sq = False
    rat_sq_parts: list[str] = []
    for raw_line in rat_uniprot_path.read_text(encoding="utf-8").splitlines():
        if raw_line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if raw_line.startswith("//"):
                break
            rat_sq_parts.append(re.sub(r"\s+", "", raw_line))
    rat_a0abk0l834_seq = "".join(rat_sq_parts)
    rat_d3zfq1_seq = seqs[tree.nodes["AN11"].long_id]
    assert len(rat_a0abk0l834_seq) == 97 and rat_a0abk0l834_seq == rat_d3zfq1_seq, (
        "Committed A0ABK0L834 SQ does not match PANTHER 19.0 RAT AN11 D3ZFQ1"
    )

    site_cols: dict[str, int] = {}
    for label, pos, expected_aas in SITES:
        assert anchor_seq[pos - 1] in expected_aas, (
            f"Q96GX2 position {pos} is {anchor_seq[pos - 1]}, expected {expected_aas}"
        )
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Q96GX2 {label} not mapped to MSA column"
        site_cols[label] = col

    rows: list[dict[str, str | int | float]] = []
    for an in sorted(tree.leaves_below(tree.root), key=lambda x: int(x.removeprefix("AN"))):
        node = tree.nodes[an]
        leaf_id = parse_long_id(node.long_id)
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        seq = seqs.get(node.long_id, "")
        emb = embed_row(msa[an], seq) if seq and an in msa else None

        if an == "AN18":
            clade_group = "Laurasiatheria_FELCA_dup"
        elif an in euarchontoglires_leaves:
            clade_group = "Euarchontoglires"
        elif an in laurasiatheria_leaves:
            clade_group = "Laurasiatheria"
        else:
            clade_group = "Other"

        max_kd19, kd19_pos = max_kd_window(seq, window=19)
        acidic = seq.count("D") + seq.count("E")
        basic = seq.count("K") + seq.count("R")
        net_charge = basic - acidic
        pro_gly_tail_pct = round(
            100.0 * sum(seq[75:].count(x) for x in ("P", "G", "Q", "S")) / len(seq[75:]), 1
        ) if len(seq) > 75 else 0.0

        has_dubm_znf = int(bool(SGF11_DUBM_ZNF_RE.search(seq)))
        has_sca7_znf = int(bool(SCA7_ZNF_RE.search(seq)))
        has_polybasic_nls = int(bool(POLYBASIC_NLS_RE.search(seq)))

        id_vs_human_full = pct_identity(msa[ANCHOR_AN], msa[an])
        id_vs_human_nterm51 = pct_identity(msa[ANCHOR_AN][:51], msa[an][:51])
        id_vs_atxn7l3_nterm49 = pct_identity(q14cw9_seq[2:51], seq[:49]) if len(seq) >= 49 else 0.0

        site_cells: dict[str, str] = {}
        stripe_matches = 0
        ext_matches = 0
        for label, _, expected_aas in SITES:
            col = site_cols[label]
            aa = msa[an][col] if an in msa else "-"
            pos_in_leaf = emb[col][0] if (emb is not None and aa != "-") else 0
            site_cells[label] = f"{aa}{pos_in_leaf}" if pos_in_leaf > 0 else "-"
            if label in HELIX_STRIPE_LABELS and aa in expected_aas:
                stripe_matches += 1
            if label in EXTENDED_INTERFACE_LABELS and aa in expected_aas:
                ext_matches += 1

        rows.append({
            "an_id": an,
            "ptn_id": ptn,
            "subfamily": sf,
            "clade_group": clade_group,
            "organism": leaf_id.organism,
            "gene_id": f"{leaf_id.db}:{leaf_id.gene_id}",
            "uniprot": leaf_id.accession,
            "branch_len": node.branch_length if node.branch_length is not None else 0.0,
            "seq_len": len(seq),
            "max_kd19": max_kd19,
            "kd19_start": kd19_pos,
            "net_charge": net_charge,
            "ctail_pgqs_pct": pro_gly_tail_pct,
            "has_dubm_znf": has_dubm_znf,
            "has_sca7_znf": has_sca7_znf,
            "has_polybasic_nls": has_polybasic_nls,
            "id_human_full_pct": id_vs_human_full,
            "id_human_1_51_pct": id_vs_human_nterm51,
            "id_atxn7l3_nterm49_pct": id_vs_atxn7l3_nterm49,
            "helix_stripe_8": stripe_matches,
            "ext_interface_9": ext_matches,
            "total_sites_17": stripe_matches + ext_matches,
            **site_cells,
        })

    out_tsv = here / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Q96GX2[1..49] vs parental Q14CW9[3..51] identity: {nterm_id_vs_atxn7l3}%")
    print("Verified RAT AN11 D3ZFQ1 == A0ABK0L834 SQ (97/97 aa, 100.0%)")
    for r in rows:
        print(
            f"{r['an_id']:4s} {r['ptn_id']} {r['organism']:5s} {r['uniprot']:10s} "
            f"len={r['seq_len']} kd19={r['max_kd19']:5.3f} chg={r['net_charge']:3d} "
            f"idFull={r['id_human_full_pct']:5.1f}% idN51={r['id_human_1_51_pct']:5.1f}% "
            f"idL3={r['id_atxn7l3_nterm49_pct']:4.1f}% "
            f"stripe={r['helix_stripe_8']}/8 ext={r['ext_interface_9']}/9 "
            f"ZNF={r['has_dubm_znf']}/{r['has_sca7_znf']} NLS={r['has_polybasic_nls']}"
        )


if __name__ == "__main__":
    main()
