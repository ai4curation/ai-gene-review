#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR13080.

Inputs (strictly sequence, phylogenetic tree, and InterPro member lists; ZERO GOA or PAINT
annotations or UniProt functional text read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and native sequences)
  - interpro/panther/PTHR13080/PTHR13080-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (live ungapped UniProtKB sequences & sequence versions)

Outputs:
  - interpro/panther/PTHR13080/PTHR13080-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue coordinates and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive numbering; zero '-' gap characters).
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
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

FAMILY = "PTHR13080"
ANCHOR_ACC = "P56134"  # Human ATP5MF (94 aa, UniProt sequence version 3)

# Kyte-Doolittle hydropathy scale for 18-aa single-pass Fo inner-membrane helix detection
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

# Structurally defined anchor positions on human ATP5MF (UniProtKB:P56134, seq v3, 94 aa;
# PDB 8H9S/8H9V chain R; bovine mature numbering in Spikes et al. PMID:32900941 is human - 7):
#   K22 / W29  : conserved matrix amphipathic helix fH1 (V21-M32; bovine mature fLys-15 / fTrp-22)
#   R50 / K54  : matrix wedge helix fH2 basic dyad coordinating cardiolipin CDL3 (bovine mature fArg-43 / fLys-47)
#   Y55 / K59  : C-cap of fH2 preceding the fH3 transmembrane span
#   M68 / L85  : boundaries of single C-proximal transmembrane helix fH3 (63-85)
#   H87        : IMS proton-inlet surface histidine (bovine mature fHis-80)
#   Y93 / H94  : conserved C-terminal IMS aromatic-histidine cap (-KYH / -MYHW)
ANCHOR_SITES: dict[str, int] = {
    "fh1_v21": 21,
    "fh1_k22": 22,
    "fh1_w29": 29,
    "fh2_r46": 46,
    "fh2_y48": 48,
    "fh2_r50": 50,
    "fh2_k54": 54,
    "fh2_y55": 55,
    "fh2_k59": 59,
    "tm_m68": 68,
    "tm_v74": 74,
    "tm_l75": 75,
    "tm_l85": 85,
    "ims_h87": 87,
    "ims_y93": 93,
    "ims_h94": 94,
}

# N-terminal C2H2-like zinc-finger motif diagnostic of vertebrate C17orf80 chimeras / contaminants
C2H2_ZNF_RE = re.compile(r"CP[FYH]C.{2}[KRPSTQ][FY]KRL[KR].H[LI]P[HY]CK")


def best_kd_window(seq: str, window: int = 18) -> tuple[int, int, float]:
    """Return (1-based start, 1-based end, mean KD score) of best hydrophobic window."""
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


def count_tm_helices(seq: str, window: int = 18, threshold: float = 1.3) -> int:
    """Greedy non-overlapping count of hydrophobic 18-aa segments >= threshold."""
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
) -> tuple[dict[str, int], int]:
    """Map human P56134 1-based sites onto target 1-based sequence via PANTHER MSA."""
    if msa_anchor is None or msa_target is None:
        return ({}, 0)
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return ({}, 0)
    aligned_cols = 0
    for pos in range(1, len(anchor_seq) + 1):
        col = column_of_position(emb_a, pos)
        if col is not None and emb_t[col][0] > 0:
            aligned_cols += 1
    mapped: dict[str, int] = {}
    for name, apos in ANCHOR_SITES.items():
        col = column_of_position(emb_a, apos)
        mapped[name] = emb_t[col][0] if col is not None else 0
    return (mapped, aligned_cols)


def fallback_global_align(
    anchor_seq: str, target_seq: str
) -> tuple[dict[str, int], int]:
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
    return (mapped, len(pos_map))


def residue_str(seq: str, pos: int) -> str:
    """Format 1-based residue token like 'R50' or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def classify_architecture(
    seq: str,
    has_znf: bool,
    cterm_kd: float,
    all_kd: float,
    tm_dibasic: bool,
) -> str:
    """Assign sequence-derived structural class without consulting annotations."""
    if has_znf and cterm_kd < 0.5 and all_kd < 1.0:
        return "NON_MEMBER_ZNF_ONLY"
    if has_znf and all_kd >= 1.2:
        return "ZNF_FO_F_CHIMERA"
    if tm_dibasic or all_kd < 1.1:
        return "DEGRADED_TM_RETROCOPY"
    if len(seq) >= 140 and not has_znf:
        return "EXTENDED_FO_F"
    return "CANONICAL_FO_F"


def score_protein(
    *,
    dataset: str,
    leaf_ptn: str,
    accession: str,
    organism: str,
    gene_id: str,
    subfamily: str,
    clade_group: str,
    is_reviewed: bool,
    seq: str,
    mapped: dict[str, int],
    aligned_cols: int,
) -> dict[str, object]:
    """Compute non-circular sequence metrics for one PTHR13080 protein."""
    all_s, all_e, all_kd = best_kd_window(seq, window=18)
    ct_offset = max(0, len(seq) - 55)
    ct_s, ct_e, ct_kd = best_kd_window(seq[ct_offset:], window=18)
    if ct_s > 0:
        ct_s += ct_offset
        ct_e += ct_offset
    tm_count = count_tm_helices(seq, window=18, threshold=1.3)

    v21_pos = mapped.get("fh1_v21", 0)
    ntail_len = max(0, v21_pos - 1) if v21_pos > 0 else 0
    h94_pos = mapped.get("ims_h94", 0)
    ctail_ext_len = max(0, len(seq) - h94_pos) if h94_pos > 0 else 0

    has_znf = bool(C2H2_ZNF_RE.search(seq[:200]))

    # Check whether the aligned TM core (around V74-L75) carries adjacent K/R charges
    v74_p = mapped.get("tm_v74", 0)
    tm_window = seq[max(0, v74_p - 3) : min(len(seq), v74_p + 5)] if v74_p > 0 else ""
    tm_rk_count = sum(1 for aa in tm_window if aa in ("K", "R"))
    tm_dibasic = bool(re.search(r"[KR]{2}", tm_window))

    r46_p = mapped.get("fh2_r46", 0)
    wedge_10mer = seq[r46_p - 1 : r46_p + 9] if 1 <= r46_p <= len(seq) - 9 else "-"
    assert "-" not in wedge_10mer or wedge_10mer == "-"

    arch = classify_architecture(seq, has_znf, ct_kd, all_kd, tm_dibasic)

    return {
        "dataset": dataset,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "organism": organism,
        "gene": gene_id,
        "subfamily": subfamily,
        "clade_group": clade_group,
        "is_reviewed": is_reviewed,
        "length": len(seq),
        "aligned_anchor_cols": aligned_cols,
        "ntail_len": ntail_len,
        "ctail_ext_len": ctail_ext_len,
        "has_c2h2_znf": has_znf,
        "tm_kd18_start": all_s,
        "tm_kd18_end": all_e,
        "tm_kd18_score": all_kd,
        "cterm55_kd18_score": ct_kd,
        "tm_helices_ge1_3": tm_count,
        "tm_core_rk_count": tm_rk_count,
        "fh1_k22_eq": residue_str(seq, mapped.get("fh1_k22", 0)),
        "fh1_w29_eq": residue_str(seq, mapped.get("fh1_w29", 0)),
        "fh2_r50_eq": residue_str(seq, mapped.get("fh2_r50", 0)),
        "fh2_k54_eq": residue_str(seq, mapped.get("fh2_k54", 0)),
        "fh2_y55_eq": residue_str(seq, mapped.get("fh2_y55", 0)),
        "fh2_k59_eq": residue_str(seq, mapped.get("fh2_k59", 0)),
        "tm_v74_eq": residue_str(seq, mapped.get("tm_v74", 0)),
        "tm_l75_eq": residue_str(seq, mapped.get("tm_l75", 0)),
        "ims_h87_eq": residue_str(seq, mapped.get("ims_h87", 0)),
        "ims_y93_eq": residue_str(seq, mapped.get("ims_y93", 0)),
        "ims_h94_eq": residue_str(seq, mapped.get("ims_h94", 0)),
        "wedge_10mer": wedge_10mer,
        "architecture_class": arch,
    }


def determine_clade_group(an: str, sf: str, protostome_leaves: set[str]) -> str:
    """Group tree leaves by major phylogenetic/subfamily division."""
    if an in protostome_leaves:
        return "SF20_Protostomia"
    if sf == "PTHR13080:SF20":
        return "SF20_Invertebrate_Deuterostomia"
    if sf in ("PTHR13080:SF10", "PTHR13080:SF11", "PTHR13080:SF12"):
        return f"{sf.split(':')[1]}_Homininae_Paralog"
    return sf or "Unassigned"


def print_summary(rows: list[dict[str, object]]) -> None:
    """Print deterministic summary statistics for RESULTS.md verification."""
    tree_rows = [r for r in rows if r["dataset"] == "panther19_tree_leaf"]
    rev_rows = [r for r in rows if r["is_reviewed"]]
    print(
        f"Total surveyed proteins: {len(rows)} "
        f"({len(tree_rows)} PANTHER 19.0 tree leaves; {len(rev_rows)} Swiss-Prot reviewed)"
    )
    arch_dist = Counter(str(r["architecture_class"]) for r in tree_rows)
    print(
        "Tree leaves architecture_class distribution:", dict(sorted(arch_dist.items()))
    )

    by_grp: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_grp[str(r["clade_group"])].append(r)

    print("\n--- Subfamily / Clade Breakdown (56 PANTHER 19.0 Tree Leaves) ---")
    for grp in sorted(by_grp):
        g = by_grp[grp]
        n = len(g)
        lens = [int(r["length"]) for r in g]
        kds = [float(r["tm_kd18_score"]) for r in g]
        znf = sum(1 for r in g if r["has_c2h2_znf"])
        w29 = sum(1 for r in g if str(r["fh1_w29_eq"]).startswith("W"))
        r50_rk = sum(1 for r in g if str(r["fh2_r50_eq"])[:1] in ("R", "K"))
        k54_rk = sum(1 for r in g if str(r["fh2_k54_eq"])[:1] in ("R", "K"))
        h87 = sum(1 for r in g if str(r["ims_h87_eq"]).startswith("H"))
        h94 = sum(1 for r in g if str(r["ims_h94_eq"]).startswith("H"))
        print(
            f"{grp:32s} n={n:2d} | len={min(lens):3d}-{max(lens):3d} "
            f"| KD18={min(kds):5.3f}..{max(kds):5.3f} | ZnF={znf}/{n} "
            f"| W29={w29}/{n} R50_RK={r50_rk}/{n} K54_RK={k54_rk}/{n} "
            f"H87={h87}/{n} H94={h94}/{n}"
        )

    print("\n--- Structural & Domain Outliers (Non-Canonical Architecture) ---")
    for r in rows:
        if r["architecture_class"] != "CANONICAL_FO_F":
            print(
                f"  {str(r['leaf_ptn']):12s} {str(r['accession']):10s} "
                f"{str(r['organism']):6s} {str(r['gene']):22s} {str(r['subfamily']):14s} "
                f"len={r['length']:3d} "
                f"class={r['architecture_class']} KD18={r['tm_kd18_score']} "
                f"ctKD18={r['cterm55_kd18_score']} W29={r['fh1_w29_eq']} "
                f"R50={r['fh2_r50_eq']} K54={r['fh2_k54_eq']} "
                f"TM=({r['tm_v74_eq']},{r['tm_l75_eq']}) H87={r['ims_h87_eq']} H94={r['ims_h94_eq']}"
            )

    print("\n--- Focal Target Proteins & Reviewed Swiss-Prot Members ---")
    focal = {
        "P56134",
        "P56135",
        "D3ZAF6",
        "Q28851",
        "Q5R6T5",
        "Q95339",
        "F6P873",
        "Q9W141",
        "Q22021",
    }
    for r in rows:
        if r["accession"] in focal:
            print(
                f"  {str(r['accession']):8s} {str(r['gene']):10s} {str(r['organism']):18s} "
                f"{str(r['subfamily']):14s} len={r['length']:3d} ntail={r['ntail_len']:2d} "
                f"KD18={r['tm_kd18_score']:5.3f}({r['tm_kd18_start']}-{r['tm_kd18_end']}) "
                f"K22={r['fh1_k22_eq']} W29={r['fh1_w29_eq']} R50={r['fh2_r50_eq']} "
                f"K54={r['fh2_k54_eq']} Y55={r['fh2_y55_eq']} H87={r['ims_h87_eq']} "
                f"Y93={r['ims_y93_eq']} H94={r['ims_h94_eq']} wedge={r['wedge_10mer']}"
            )


def main() -> None:
    """Run full PTHR13080 sequence survey and write survey.tsv."""
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    entries_csv = out_dir.parent / f"{FAMILY}-entries.csv"
    seq_cache = SequenceCache(repo_root / ".cache" / "uniprot_seq")

    rel = PantherRelease(repo_root / DEFAULT_DB)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Missing {FAMILY} tree in {DEFAULT_DB}"
    msa = rel.alignment(FAMILY)
    panther_seqs = map_panther_native_seqs(rel.sequences(FAMILY), tree)

    protostome_an = tree.an_of["PTN002661232"]
    protostome_leaves = set(tree.leaves_below(protostome_an))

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

    # 1. Survey all 56 PANTHER 19.0 reference-proteome tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        seq = (
            panther_seqs.get(an)
            or seq_cache.get(f"UniProtKB:{acc}").replace("-", "").strip()
        )
        assert "-" not in seq, f"Gap character in native sequence of {acc}"
        sf = tree.subfamily_of.get(an) or ""
        clade_grp = determine_clade_group(an, sf, protostome_leaves)
        mapped, aligned_cols = map_via_msa(anchor_seq, seq, anchor_msa, msa.get(an))
        if not mapped:
            mapped, aligned_cols = fallback_global_align(anchor_seq, seq)
        rows_out.append(
            score_protein(
                dataset="panther19_tree_leaf",
                leaf_ptn=tree.ptn_of.get(an, an),
                accession=acc,
                organism=lid.organism,
                gene_id=reviewed_meta.get(acc, {}).get("gene") or lid.gene_id,
                subfamily=sf,
                clade_group=clade_grp,
                is_reviewed=acc in reviewed_meta,
                seq=seq,
                mapped=mapped,
                aligned_cols=aligned_cols,
            )
        )

    # 2. Survey reviewed Swiss-Prot entries outside the 56-leaf PANTHER tree (Q5R6T5, Q95339)
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        u_seq = seq_cache.get(f"UniProtKB:{acc}").replace("-", "").strip()
        sf = meta["subfamily"]
        mapped, aligned_cols = fallback_global_align(anchor_seq, u_seq)
        rows_out.append(
            score_protein(
                dataset="swissprot_extra",
                leaf_ptn="-",
                accession=acc,
                organism=meta["source_tax_name"],
                gene_id=meta["gene"] or "-",
                subfamily=sf,
                clade_group=sf,
                is_reviewed=True,
                seq=u_seq,
                mapped=mapped,
                aligned_cols=aligned_cols,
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
