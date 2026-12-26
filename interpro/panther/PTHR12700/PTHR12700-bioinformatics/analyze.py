#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR12700.

Inputs (strictly sequence, phylogenetic tree, and InterPro member lists; ZERO GOA or PAINT
annotations or UniProt functional text read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and native sequences)
  - interpro/panther/PTHR12700/PTHR12700-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (live ungapped UniProtKB sequences, sequence versions, & active status)

Outputs:
  - interpro/panther/PTHR12700/PTHR12700-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue coordinates and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive numbering; zero '-' gap characters).
"""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)
from ai_gene_review.validation.family_residue_validator import SequenceCache

FAMILY = "PTHR12700"
ANCHOR_ACC = "O75947"  # Human ATP5PD (161 aa, UniProt sequence version 3)

# Kyte-Doolittle hydropathy scale for 18-aa transmembrane helix screening
KD: dict[str, float] = {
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

# Structurally defined anchor positions on human ATP5PD (UniProtKB:O75947, seq v3, 161 aa;
# PDB 8H9S chain M residues 2-161; bovine mature numbering in Spikes et al. PMID:32900941 is
# human position - 1 after initiator Met1 cleavage):
#   W13         : N-terminal clamp-cap aromatic residue (IDW motif, preceding helix dH1)
#   L31         : conserved hydrophobic residue in peripheral-stalk helix dH1 (residues 25-44)
#   P49         : N-cap turn proline entering central clamp helix dH2
#   I52/W54/Y57/K58 : conserved hydrophobic-aromatic-basic turn-helix clamp core (dH2, 54-60)
#                 packing against peripheral-stalk subunits b (ATP5PB) and F6 (ATP5PF)
#   P80/D84     : inter-helical hinge & N-cap entering central long clamp helix dH4 (85-123;
#                 deleted in splice isoform O75947-2 lacking 74-97)
#   T132        : C-terminal clamp helix dH5 contact to N-terminus of subunit b (bovine d128-138)
#   P141/W153   : C-terminal peripheral-stalk foot wrapping subunits b and ATP8/A6L at membrane exit
#   L161        : canonical C-terminus of human ATP5PD (boundary for C-terminal tail measurement)
ANCHOR_SITES: dict[str, int] = {
    "ncap_w13": 13,
    "dh1_l31": 31,
    "turn_p49": 49,
    "clamp_i52": 52,
    "clamp_w54": 54,
    "clamp_y57": 57,
    "clamp_k58": 58,
    "hinge_p80": 80,
    "dh4_d84": 84,
    "foot_t132": 132,
    "foot_p141": 141,
    "foot_w153": 153,
    "cterm_l161": 161,
}


def best_kd_window(seq: str, window: int = 18) -> tuple[int, int, float]:
    """Return (1-based start, 1-based end, mean KD score) of best 18-aa window."""
    if len(seq) < window:
        return (0, 0, -99.0)
    best_start = 1
    best_score = -99.0
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, -1.0) for aa in sub) / window
        if score > best_score:
            best_score = score
            best_start = i + 1
    return (best_start, best_start + window - 1, round(best_score, 3))


def count_tm_helices(seq: str, window: int = 18, threshold: float = 1.6) -> int:
    """Greedy non-overlapping count of transmembrane-grade 18-aa segments >= threshold."""
    hits = 0
    i = 0
    while i <= len(seq) - window:
        sub = seq[i : i + window]
        score = sum(KD.get(aa, -1.0) for aa in sub) / window
        if score >= threshold:
            hits += 1
            i += window
        else:
            i += 1
    return hits


def charge_fraction(seq: str) -> tuple[float, float]:
    """Return (charged residue fraction DEKR, net charge per residue KR - DE)."""
    if not seq:
        return (0.0, 0.0)
    pos = sum(1 for c in seq if c in "KR")
    neg = sum(1 for c in seq if c in "DE")
    return (round((pos + neg) / len(seq), 3), round((pos - neg) / len(seq), 3))


def map_panther_native_seqs(raw_seqs: dict[str, str], tree) -> dict[str, str]:
    """Index native ungapped PANTHER 19.0 sequences by AN node id."""
    by_an: dict[str, str] = {}
    by_acc: dict[str, str] = {}
    for header, seq in raw_seqs.items():
        clean = seq.replace("-", "").strip()
        tok = header.split()[0]
        if "|" in tok:
            lid = parse_long_id(tok)
            if lid.accession:
                by_acc[lid.accession] = clean
            an = tree.find_leaf(f"UniProtKB:{lid.accession}") if lid.accession else None
            if an:
                by_an[an] = clean
        elif tok.startswith("AN"):
            by_an[tok] = clean
    for an, node in tree.nodes.items():
        if node.event == LEAF and an not in by_an:
            lid = parse_long_id(node.long_id)
            if lid.accession in by_acc:
                by_an[an] = by_acc[lid.accession]
    return by_an


def map_via_msa(
    anchor_seq: str,
    target_seq: str,
    msa_anchor: str | None,
    msa_target: str | None,
) -> tuple[dict[str, int], int, int]:
    """Map human O75947 1-based sites onto target 1-based sequence via PANTHER MSA.

    Returns (mapped_sites, aligned_anchor_cols, core_end_pos_in_target).
    """
    if msa_anchor is None or msa_target is None:
        return ({}, 0, 0)
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return ({}, 0, 0)
    aligned_cols = 0
    core_end_pos = 0
    for pos in range(1, len(anchor_seq) + 1):
        col = column_of_position(emb_a, pos)
        if col is not None and emb_t[col][0] > 0:
            aligned_cols += 1
            if emb_t[col][0] > core_end_pos:
                core_end_pos = emb_t[col][0]
    mapped: dict[str, int] = {}
    for name, apos in ANCHOR_SITES.items():
        col = column_of_position(emb_a, apos)
        mapped[name] = emb_t[col][0] if col is not None else 0
    return (mapped, aligned_cols, core_end_pos)


def fallback_global_align(
    anchor_seq: str, target_seq: str
) -> tuple[dict[str, int], int, int]:
    """Needleman-Wunsch ungapped coordinate map for non-tree Swiss-Prot entries."""
    m, n = len(anchor_seq), len(target_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    bt = [[0] * (n + 1) for _ in range(m + 1)]
    conservative = (
        {"Y", "F"},
        {"Y", "W"},
        {"F", "W"},
        {"K", "R"},
        {"D", "E"},
        {"I", "L"},
        {"I", "V"},
        {"L", "V"},
    )
    for i in range(1, m + 1):
        dp[i][0] = -2 * i
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = -2 * j
        bt[0][j] = 3
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            sub = 3 if ai == bj else (1 if {ai, bj} in conservative else -1)
            s_diag = dp[i - 1][j - 1] + sub
            s_up = dp[i - 1][j] - 2
            s_left = dp[i][j - 1] - 2
            if s_diag >= s_up and s_diag >= s_left:
                dp[i][j] = s_diag
                bt[i][j] = 1
            elif s_up >= s_left:
                dp[i][j] = s_up
                bt[i][j] = 2
            else:
                dp[i][j] = s_left
                bt[i][j] = 3
    pos_map: dict[int, int] = {}
    i, j = m, n
    while i > 0 or j > 0:
        move = bt[i][j]
        if move == 1:
            pos_map[i] = j
            i -= 1
            j -= 1
        elif move == 2:
            i -= 1
        else:
            j -= 1
    mapped = {name: pos_map.get(apos, 0) for name, apos in ANCHOR_SITES.items()}
    core_end = max(pos_map.values()) if pos_map else 0
    return (mapped, len(pos_map), core_end)


def residue_str(seq: str, pos: int) -> str:
    """Format 1-based residue token like 'W54' or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def residue_aa(seq: str, pos: int) -> str:
    """Return single-letter amino acid at 1-based pos or '-'."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return seq[pos - 1]


def classify_architecture(
    seq: str,
    aligned_cols: int,
    cterm_ext_len: int,
    w54_aa: str,
    p141_aa: str,
) -> str:
    """Classify subunit d domain architecture strictly from sequence & alignment geometry."""
    length = len(seq)
    intact_clamp = w54_aa in {"W", "F", "Y"}
    intact_foot = p141_aa == "P"
    if length < 130 or aligned_cols < 110:
        if p141_aa == "-" and w54_aa in {"W", "F", "Y"}:
            return "truncated_cterm_fragment"
        if w54_aa == "-" and p141_aa == "P":
            return "truncated_nterm_fragment"
        return "truncated_partial_fragment"
    if not intact_clamp and not intact_foot and length >= 220:
        return "divergent_noncanonical_fusion"
    if cterm_ext_len >= 350 and intact_clamp and intact_foot:
        return "giant_cterm_extended_subunit_d"
    if cterm_ext_len >= 45 and intact_clamp and intact_foot:
        return "moderately_extended_subunit_d"
    if intact_clamp and intact_foot:
        return "canonical_hydrophilic_subunit_d"
    return "divergent_variant_subunit_d"


def score_protein(
    *,
    dataset: str,
    leaf_ptn: str,
    accession: str,
    uniprot_status: str,
    organism: str,
    gene_id: str,
    subfamily: str,
    is_reviewed: bool,
    seq: str,
    mapped: dict[str, int],
    aligned_cols: int,
    core_end_pos: int,
) -> dict[str, object]:
    """Compute sequence-derived metrics for one PTHR12700 protein."""
    kd_s, kd_e, kd_val = best_kd_window(seq, 18)
    tm_cnt = count_tm_helices(seq, 18, 1.6)
    cterm_ext_len = max(0, len(seq) - core_end_pos) if core_end_pos > 0 else 0
    tail_seq = seq[core_end_pos:] if cterm_ext_len > 0 else ""
    full_chg, full_net = charge_fraction(seq)
    tail_chg, tail_net = charge_fraction(tail_seq)

    w54_pos = mapped.get("clamp_w54", 0)
    p141_pos = mapped.get("foot_p141", 0)
    w54_aa = residue_aa(seq, w54_pos)
    p141_aa = residue_aa(seq, p141_pos)

    arch = classify_architecture(
        seq=seq,
        aligned_cols=aligned_cols,
        cterm_ext_len=cterm_ext_len,
        w54_aa=w54_aa,
        p141_aa=p141_aa,
    )

    clamp_start = max(1, w54_pos - 5) if w54_pos > 0 else 0
    clamp_10mer = seq[clamp_start - 1 : clamp_start + 9] if clamp_start > 0 else "-"

    row: dict[str, object] = {
        "dataset": dataset,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "uniprot_status": uniprot_status,
        "organism": organism,
        "gene": gene_id,
        "subfamily": subfamily,
        "reviewed": "yes" if is_reviewed else "no",
        "length": len(seq),
        "aligned_anchor_cols": aligned_cols,
        "core_end_pos": core_end_pos,
        "cterm_ext_len": cterm_ext_len,
        "architecture_class": arch,
        "max_kd18_score": kd_val,
        "max_kd18_span": f"{kd_s}-{kd_e}" if kd_s > 0 else "-",
        "tm_helix_count_kd16": tm_cnt,
        "charged_frac_dekr": full_chg,
        "net_charge_per_res": full_net,
        "cterm_ext_charged_frac": tail_chg,
        "cterm_ext_net_charge": tail_net,
        "clamp_10mer": clamp_10mer,
    }
    for site_name in ANCHOR_SITES:
        row[f"{site_name}_eq"] = residue_str(seq, mapped.get(site_name, 0))
    return row


def print_summary(rows: list[dict[str, object]]) -> None:
    """Print reproducible summary statistics to stdout for RESULTS.md."""
    tree_rows = [r for r in rows if r["dataset"] == "panther19_tree_leaf"]
    extra_rows = [r for r in rows if r["dataset"] == "swissprot_extra"]
    active_tree = [r for r in tree_rows if r["uniprot_status"] == "active"]

    print(
        f"Total surveyed: {len(rows)} "
        f"(PANTHER 19.0 tree leaves: {len(tree_rows)} [{len(active_tree)} active, "
        f"{len(tree_rows) - len(active_tree)} inactive in live UniProtKB]; "
        f"extra reviewed Swiss-Prot: {len(extra_rows)})"
    )

    print("\n--- Subfamily Breakdown (PANTHER 19.0 Tree Leaves) ---")
    by_sf: dict[str, list[dict[str, object]]] = {}
    for r in tree_rows:
        by_sf.setdefault(str(r["subfamily"]), []).append(r)
    for sf in sorted(by_sf):
        sub = by_sf[sf]
        lens = [int(r["length"]) for r in sub]
        act = sum(1 for r in sub if r["uniprot_status"] == "active")
        archs = Counter(str(r["architecture_class"]) for r in sub)
        print(
            f"  {sf:16s} n={len(sub):3d} (active={act:3d}) "
            f"len={min(lens)}-{max(lens)} aa  classes={dict(archs)}"
        )

    print("\n--- Architecture Class Counts (All 171 Tree Leaves) ---")
    for cls, cnt in Counter(
        str(r["architecture_class"]) for r in tree_rows
    ).most_common():
        print(f"  {cls:34s}: {cnt:3d}")

    print("\n--- Transmembrane / Hydropathy Screening (KD18 >= 1.6) ---")
    tm_hits = [r for r in rows if int(r["tm_helix_count_kd16"]) > 0]
    print(f"  Proteins with KD18 >= 1.6: {len(tm_hits)} / {len(rows)}")
    for r in tm_hits:
        print(
            f"    {r['leaf_ptn']} {r['accession']} ({r['organism']}, {r['uniprot_status']}) "
            f"len={r['length']} KD18={r['max_kd18_score']} ({r['max_kd18_span']}) "
            f"class={r['architecture_class']}"
        )

    print(
        "\n--- Site Conservation Across Canonical + Extended Subunit d Tree Leaves ---"
    )
    canon = [
        r
        for r in tree_rows
        if str(r["architecture_class"])
        in {
            "canonical_hydrophilic_subunit_d",
            "moderately_extended_subunit_d",
            "giant_cterm_extended_subunit_d",
        }
    ]
    for site_name in ANCHOR_SITES:
        col = f"{site_name}_eq"
        aas = Counter(str(r[col])[0] for r in canon if str(r[col]) != "-")
        mapped_n = sum(aas.values())
        top = ", ".join(f"{k}:{v}" for k, v in aas.most_common(5))
        print(f"  {site_name:14s} (mapped {mapped_n:3d}/{len(canon)}): {top}")

    print("\n--- Focal Batch 65 Target Proteins & Structural Reference Orthologs ---")
    focal = {
        "O75947",
        "Q9DCX2",
        "P13620",
        "P31399",
        "Q24251",
        "A1ZAH1",
        "Q17763",
        "P30902",
        "O94390",
        "Q9FT52",
    }
    for r in rows:
        if str(r["accession"]) in focal:
            print(
                f"  {str(r['accession']):8s} {str(r['organism']):8s} {str(r['subfamily']):15s} "
                f"len={int(r['length']):3d} ext={int(r['cterm_ext_len']):3d} "
                f"KD18={float(r['max_kd18_score']):5.3f} chg={float(r['charged_frac_dekr']):.3f} "
                f"W13={r['ncap_w13_eq']} I52={r['clamp_i52_eq']} W54={r['clamp_w54_eq']} "
                f"Y57={r['clamp_y57_eq']} K58={r['clamp_k58_eq']} P80={r['hinge_p80_eq']} "
                f"D84={r['dh4_d84_eq']} T132={r['foot_t132_eq']} P141={r['foot_p141_eq']} "
                f"W153={r['foot_w153_eq']}"
            )

    print("\n--- Non-Canonical Outliers & Active Truncated Fragments ---")
    for r in tree_rows:
        if str(r["architecture_class"]) not in {"canonical_hydrophilic_subunit_d"}:
            if r["uniprot_status"] == "active" or int(r["length"]) >= 215:
                print(
                    f"  {str(r['leaf_ptn']):13s} {str(r['accession']):10s} {str(r['organism']):8s} "
                    f"{str(r['uniprot_status']):8s} len={int(r['length']):3d} "
                    f"ext={int(r['cterm_ext_len']):3d} class={r['architecture_class']} "
                    f"W13={r['ncap_w13_eq']} W54={r['clamp_w54_eq']} P80={r['hinge_p80_eq']} "
                    f"P141={r['foot_p141_eq']} W153={r['foot_w153_eq']}"
                )


def main() -> None:
    """Run full PTHR12700 sequence survey and write survey.tsv."""
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    entries_csv = out_dir.parent / f"{FAMILY}-entries.csv"
    seq_cache = SequenceCache(repo_root / ".cache" / "uniprot_seq")

    rel = PantherRelease(repo_root / DEFAULT_DB)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Missing {FAMILY} tree in {DEFAULT_DB}"
    msa = rel.alignment(FAMILY)
    panther_seqs = map_panther_native_seqs(rel.sequences(FAMILY), tree)

    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None
    anchor_seq = panther_seqs[anchor_an]
    anchor_msa = msa[anchor_an]

    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            reviewed_meta[row["id"]] = row

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    # 1. Survey all 171 PANTHER 19.0 reference-proteome tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        p_seq = panther_seqs.get(an, "")
        uniprot_status = "active"
        try:
            u_seq = seq_cache.get(f"UniProtKB:{acc}").replace("-", "").strip()
        except Exception:
            uniprot_status = "inactive"
            u_seq = p_seq
        # Use PANTHER's sequence when MSA coordinates are computed so MSA embedding matches 100%;
        # verify active UniProt sequences match PANTHER length/sequence or fall back to global align
        seq = u_seq or p_seq
        assert "-" not in seq, f"Gap character in native sequence of {acc}"
        sf = tree.subfamily_of.get(an) or "PTHR12700:SF12"
        if seq == p_seq:
            mapped, aligned_cols, core_end = map_via_msa(
                anchor_seq, seq, anchor_msa, msa.get(an)
            )
        else:
            mapped, aligned_cols, core_end = fallback_global_align(anchor_seq, seq)
        if not mapped:
            mapped, aligned_cols, core_end = fallback_global_align(anchor_seq, seq)

        rows_out.append(
            score_protein(
                dataset="panther19_tree_leaf",
                leaf_ptn=tree.ptn_of.get(an, an),
                accession=acc,
                uniprot_status=uniprot_status,
                organism=lid.organism,
                gene_id=reviewed_meta.get(acc, {}).get("gene") or lid.gene_id,
                subfamily=sf,
                is_reviewed=acc in reviewed_meta,
                seq=seq,
                mapped=mapped,
                aligned_cols=aligned_cols,
                core_end_pos=core_end,
            )
        )

    # 2. Survey reviewed Swiss-Prot entries outside the 171-leaf PANTHER tree
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        u_seq = seq_cache.get(f"UniProtKB:{acc}").replace("-", "").strip()
        sf = meta["subfamily"] or "unassigned_swissprot"
        mapped, aligned_cols, core_end = fallback_global_align(anchor_seq, u_seq)
        rows_out.append(
            score_protein(
                dataset="swissprot_extra",
                leaf_ptn="-",
                accession=acc,
                uniprot_status="active",
                organism=meta["source_tax_name"],
                gene_id=meta["gene"] or "-",
                subfamily=sf,
                is_reviewed=True,
                seq=u_seq,
                mapped=mapped,
                aligned_cols=aligned_cols,
                core_end_pos=core_end,
            )
        )

    out_tsv = out_dir / "survey.tsv"
    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print_summary(rows_out)


if __name__ == "__main__":
    main()
