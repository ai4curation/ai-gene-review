#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR34038.

Inputs (strictly sequence, phylogenetic tree, and InterPro member lists; ZERO GOA or PAINT
annotations or UniProt functional text read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and native sequences)
  - interpro/panther/PTHR34038/PTHR34038-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (live ungapped UniProtKB sequences & sequence versions)

Outputs:
  - interpro/panther/PTHR34038/PTHR34038-bioinformatics/survey.tsv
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
from ai_gene_review.validation.family_residue_validator import (
    InactiveEntryError,
    SequenceCache,
)

FAMILY = "PTHR34038"
ANCHOR_ACC = (
    "Q96IX5"  # Human ATP5MK / ATP5MD / DAPIT (58 aa, UniProt sequence version 1)
)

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

# Structurally grounded anchor sites on human Q96IX5 (58 aa, UniProt sequence version 1;
# mature chain 2-58 after Met1 cleavage, so mammalian mature numbering in Spikes et al.
# PMID:32900941 is human precursor numbering minus 1):
#   F12 / G14 / K16 / K17 / F19 / N20 : conserved N-terminal juxtamembrane amphipathic segment
#                                       (K16/K17 = mouse SIRT3-regulated acetylation positions)
#   G26 / R27                         : conserved Gly-Arg basic N-cap preceding the Fo TM span
#   A33 / T34 / Y35 / G36 / S37       : TM entry & small-residue Fo wedge/dimer packing face
#   I41                               : central hydrophobic core of single-pass Fo TM alpha-helix
#   Y44 / F45                         : aromatic belt at intermembrane-space (IMS) exit of TM span
#   K46 / R48 / K50 / K51 / P53       : basic IMS stop-transfer & cardiolipin-proximal C-tail
ANCHOR_SITES: dict[str, int] = {
    "nt_f12": 12,
    "nt_g14": 14,
    "nt_k16": 16,
    "nt_k17": 17,
    "nt_f19": 19,
    "nt_n20": 20,
    "ncap_g26": 26,
    "ncap_r27": 27,
    "tm_a33": 33,
    "tm_t34": 34,
    "tm_y35": 35,
    "tm_g36": 36,
    "tm_s37": 37,
    "tm_i41": 41,
    "tm_y44": 44,
    "tm_f45": 45,
    "ims_k46": 46,
    "ims_r48": 48,
    "ims_k50": 50,
    "ims_k51": 51,
    "ims_p53": 53,
}

POLYPROLINE_RE = re.compile(r"P{5,}")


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


def count_tm_helices(seq: str, window: int = 18, threshold: float = 1.35) -> int:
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
    """Map human Q96IX5 1-based sites onto target 1-based sequence via PANTHER MSA."""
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
    """Needleman-Wunsch ungapped coordinate map for sequences not embedded in MSA."""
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
        {"G", "A"},
        {"S", "T"},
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
    """Format 1-based residue token like 'R27' or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def classify_architecture(
    seq: str,
    nt65_kd: float,
    tm_core_charged: int,
    tm_core_span_aa: int,
    r27_aa: str,
    y44_aa: str,
) -> str:
    """Assign sequence-derived structural class without consulting annotations."""
    if tm_core_charged > 0 or nt65_kd < 1.30 or (0 < tm_core_span_aa < 13):
        return "DEGRADED_TM_RETROCOPY"
    if len(seq) > 100:
        return "CTERM_EXTENDED_PARALOG"
    if r27_aa not in ("R", "K") or y44_aa not in ("Y", "F", "W", "V", "I", "L"):
        return "DIVERGENT_PARALOG"
    return "CANONICAL_FO_K"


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
    uniprot_active: bool,
    seq_version: int | None,
    seq_matches_panther19: bool,
    seq: str,
    mapped: dict[str, int],
    aligned_cols: int,
) -> dict[str, object]:
    """Compute non-circular sequence metrics for one PTHR34038 protein."""
    all_s, all_e, all_kd = best_kd_window(seq, window=18)
    nt65_s, nt65_e, nt65_kd = best_kd_window(seq[:65], window=18)
    tm_count = count_tm_helices(seq[:65], window=18, threshold=1.30)

    a33_p = mapped.get("tm_a33", 0)
    f45_p = mapped.get("tm_f45", 0)
    if a33_p > 0 and f45_p >= a33_p:
        tm_core = seq[a33_p - 1 : f45_p]
        tm_core_span_aa = f45_p - a33_p + 1
    else:
        tm_core = ""
        tm_core_span_aa = 0
    tm_core_charged = sum(1 for aa in tm_core if aa in ("D", "E", "K", "R"))

    k46_p = mapped.get("ims_k46", 0)
    ims_tail = seq[k46_p - 1 : min(len(seq), k46_p + 8)] if k46_p > 0 else ""
    ims_basic_count = sum(1 for aa in ims_tail if aa in ("K", "R"))

    r27_p = mapped.get("ncap_r27", 0)
    y44_p = mapped.get("tm_y44", 0)
    r27_aa = seq[r27_p - 1] if 1 <= r27_p <= len(seq) else "-"
    y44_aa = seq[y44_p - 1] if 1 <= y44_p <= len(seq) else "-"
    ctail_ext_len = max(0, len(seq) - f45_p - 13) if f45_p > 0 else 0
    has_polypro = bool(POLYPROLINE_RE.search(seq))

    g26_p = mapped.get("ncap_g26", 0)
    tm_entry_12mer = (
        seq[g26_p - 1 : min(len(seq), g26_p + 11)] if 1 <= g26_p <= len(seq) else "-"
    )
    assert "-" not in tm_entry_12mer or tm_entry_12mer == "-"

    arch = classify_architecture(
        seq=seq,
        nt65_kd=nt65_kd,
        tm_core_charged=tm_core_charged,
        tm_core_span_aa=tm_core_span_aa,
        r27_aa=r27_aa,
        y44_aa=y44_aa,
    )

    return {
        "dataset": dataset,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "organism": organism,
        "gene": gene_id,
        "subfamily": subfamily,
        "clade_group": clade_group,
        "is_reviewed": is_reviewed,
        "uniprot_active": uniprot_active,
        "seq_version": seq_version if seq_version is not None else "-",
        "seq_matches_panther19": seq_matches_panther19,
        "length": len(seq),
        "aligned_anchor_cols": aligned_cols,
        "ctail_ext_len": ctail_ext_len,
        "has_polyproline": has_polypro,
        "tm_kd18_start": nt65_s,
        "tm_kd18_end": nt65_e,
        "nt65_kd18_score": nt65_kd,
        "full_kd18_score": all_kd,
        "nt65_tm_helices_ge1_30": tm_count,
        "tm_core_span_aa": tm_core_span_aa,
        "tm_core_charged_count": tm_core_charged,
        "ims_basic_count": ims_basic_count,
        "nt_f12_eq": residue_str(seq, mapped.get("nt_f12", 0)),
        "nt_g14_eq": residue_str(seq, mapped.get("nt_g14", 0)),
        "nt_k16_eq": residue_str(seq, mapped.get("nt_k16", 0)),
        "nt_k17_eq": residue_str(seq, mapped.get("nt_k17", 0)),
        "nt_f19_eq": residue_str(seq, mapped.get("nt_f19", 0)),
        "nt_n20_eq": residue_str(seq, mapped.get("nt_n20", 0)),
        "ncap_g26_eq": residue_str(seq, mapped.get("ncap_g26", 0)),
        "ncap_r27_eq": residue_str(seq, mapped.get("ncap_r27", 0)),
        "tm_a33_eq": residue_str(seq, mapped.get("tm_a33", 0)),
        "tm_t34_eq": residue_str(seq, mapped.get("tm_t34", 0)),
        "tm_y35_eq": residue_str(seq, mapped.get("tm_y35", 0)),
        "tm_g36_eq": residue_str(seq, mapped.get("tm_g36", 0)),
        "tm_s37_eq": residue_str(seq, mapped.get("tm_s37", 0)),
        "tm_i41_eq": residue_str(seq, mapped.get("tm_i41", 0)),
        "tm_y44_eq": residue_str(seq, mapped.get("tm_y44", 0)),
        "tm_f45_eq": residue_str(seq, mapped.get("tm_f45", 0)),
        "ims_k46_eq": residue_str(seq, mapped.get("ims_k46", 0)),
        "ims_r48_eq": residue_str(seq, mapped.get("ims_r48", 0)),
        "ims_k50_eq": residue_str(seq, mapped.get("ims_k50", 0)),
        "ims_k51_eq": residue_str(seq, mapped.get("ims_k51", 0)),
        "tm_entry_12mer": tm_entry_12mer,
        "architecture_class": arch,
    }


def determine_clade_group(
    an: str,
    arthropoda_leaves: set[str],
    neopterygii_leaves: set[str],
) -> str:
    """Group tree leaves by major phylogenetic division in PTHR34038."""
    if an in arthropoda_leaves:
        return "SF1_Arthropoda"
    if an in neopterygii_leaves:
        return "SF1_Neopterygii"
    return "SF1_Mammalia"


def resolve_live_uniprot(
    seq_cache: SequenceCache, cache_dir: Path, acc: str
) -> tuple[str | None, int | None, bool]:
    """Return (live_seq, seq_version, is_active) using local cache first."""
    has_local = any(
        (cache_dir / name).exists()
        for name in (acc, f"{acc}.json", f"{acc}.fasta", f"{acc}.txt")
    )
    if not has_local:
        try:
            seq = seq_cache.get(acc)
            return (seq, seq_cache.sequence_version(acc), True)
        except (InactiveEntryError, RuntimeError):
            return (None, None, False)
    try:
        seq = seq_cache.get(acc)
        return (seq, seq_cache.sequence_version(acc), True)
    except (InactiveEntryError, RuntimeError):
        return (None, None, False)


def print_summary(rows: list[dict[str, object]]) -> None:
    """Print deterministic summary statistics for RESULTS.md verification."""
    tree_rows = [r for r in rows if r["dataset"] == "panther19_tree_leaf"]
    rev_rows = [r for r in rows if r["is_reviewed"]]
    active_rows = [r for r in tree_rows if r["uniprot_active"]]
    print(
        f"Total surveyed proteins: {len(rows)} "
        f"({len(tree_rows)} PANTHER 19.0 tree leaves across "
        f"{len({str(r['organism']) for r in tree_rows})} species; "
        f"{len(active_rows)} active in live UniProtKB, "
        f"{len(tree_rows) - len(active_rows)} deleted/inactive in live UniProtKB; "
        f"{len(rev_rows)} Swiss-Prot reviewed)"
    )
    arch_dist = Counter(str(r["architecture_class"]) for r in tree_rows)
    print(
        "Tree leaves architecture_class distribution:", dict(sorted(arch_dist.items()))
    )

    # Family-wide residue conservation across all 30 leaves and 22 active leaves
    print("\n--- Key Motif Conservation Across PANTHER 19.0 Leaves ---")
    checks = [
        ("F19_FY", lambda r: str(r["nt_f19_eq"])[:1] in ("F", "Y")),
        ("N20_N", lambda r: str(r["nt_n20_eq"])[:1] == "N"),
        ("K17_KR", lambda r: str(r["nt_k17_eq"])[:1] in ("K", "R")),
        ("G26_G", lambda r: str(r["ncap_g26_eq"])[:1] == "G"),
        ("R27_R", lambda r: str(r["ncap_r27_eq"])[:1] == "R"),
        ("A33_AV", lambda r: str(r["tm_a33_eq"])[:1] in ("A", "V")),
        ("T34_T", lambda r: str(r["tm_t34_eq"])[:1] == "T"),
        ("Y35_YFW", lambda r: str(r["tm_y35_eq"])[:1] in ("Y", "F", "W")),
        ("G36_GA", lambda r: str(r["tm_g36_eq"])[:1] in ("G", "A")),
        (
            "I41_nonpolar",
            lambda r: str(r["tm_i41_eq"])[:1] in ("I", "L", "M", "V", "A", "F", "Y"),
        ),
        ("Y44_Y", lambda r: str(r["tm_y44_eq"])[:1] == "Y"),
        ("IMS_basic_ge2", lambda r: int(r["ims_basic_count"]) >= 2),
    ]
    canon_rows = [r for r in tree_rows if r["architecture_class"] == "CANONICAL_FO_K"]
    for label, pred in checks:
        all_hit = sum(1 for r in tree_rows if pred(r))
        act_hit = sum(1 for r in active_rows if pred(r))
        can_hit = sum(1 for r in canon_rows if pred(r))
        print(
            f"  {label:16s}: all_leaves={all_hit:2d}/{len(tree_rows)} | "
            f"live_uniprot={act_hit:2d}/{len(active_rows)} | "
            f"canonical_fo_k={can_hit:2d}/{len(canon_rows)}"
        )

    by_grp: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_grp[str(r["clade_group"])].append(r)

    print("\n--- Clade Breakdown (30 PANTHER 19.0 Tree Leaves, all PTHR34038:SF1) ---")
    for grp in sorted(by_grp):
        g = by_grp[grp]
        n = len(g)
        lens = [int(r["length"]) for r in g]
        kds = [float(r["nt65_kd18_score"]) for r in g]
        act = sum(1 for r in g if r["uniprot_active"])
        can = sum(1 for r in g if r["architecture_class"] == "CANONICAL_FO_K")
        r27 = sum(1 for r in g if str(r["ncap_r27_eq"])[:1] == "R")
        t34 = sum(1 for r in g if str(r["tm_t34_eq"])[:1] == "T")
        y35 = sum(1 for r in g if str(r["tm_y35_eq"])[:1] in ("Y", "F", "W"))
        print(
            f"  {grp:18s} n={n:2d} (live={act:2d}, canonical={can:2d}) | "
            f"len={min(lens):2d}-{max(lens):3d} | nt65_KD18={min(kds):5.3f}..{max(kds):5.3f} | "
            f"R27={r27}/{n} T34={t34}/{n} Y35_YFW={y35}/{n}"
        )

    print("\n--- Structural & Paralogy Outliers (Non-Canonical Architecture) ---")
    for r in rows:
        if r["architecture_class"] != "CANONICAL_FO_K":
            print(
                f"  {str(r['leaf_ptn']):15s} {str(r['accession']):10s} "
                f"{str(r['organism']):6s} {str(r['gene']):22s} "
                f"live={str(r['uniprot_active']):5s} len={r['length']:3d} "
                f"class={r['architecture_class']} nt65_KD18={r['nt65_kd18_score']:5.3f} "
                f"tm_span={r['tm_core_span_aa']} tm_chg={r['tm_core_charged_count']} "
                f"R27={r['ncap_r27_eq']} Y35={r['tm_y35_eq']} G36={r['tm_g36_eq']} "
                f"I41={r['tm_i41_eq']} Y44={r['tm_y44_eq']} R48={r['ims_r48_eq']} "
                f"motif={r['tm_entry_12mer']}"
            )

    print("\n--- Focal Target Proteins & Reviewed Swiss-Prot Members ---")
    focal = {
        "Q96IX5",
        "Q78IK2",
        "Q9JJW3",
        "Q3ZBI7",
        "H0WES8",
        "Q9W2U8",
        "Q9VR93",
        "Q9VR92",
    }
    for r in rows:
        if r["accession"] in focal:
            print(
                f"  {str(r['accession']):8s} {str(r['gene']):10s} {str(r['organism']):6s} "
                f"ptn={str(r['leaf_ptn']):15s} ver={str(r['seq_version']):2s} len={r['length']:3d} "
                f"KD18={r['nt65_kd18_score']:5.3f}({r['tm_kd18_start']}-{r['tm_kd18_end']}) "
                f"K16={r['nt_k16_eq']} K17={r['nt_k17_eq']} F19={r['nt_f19_eq']} "
                f"G26={r['ncap_g26_eq']} R27={r['ncap_r27_eq']} A33={r['tm_a33_eq']} "
                f"T34={r['tm_t34_eq']} Y35={r['tm_y35_eq']} G36={r['tm_g36_eq']} "
                f"I41={r['tm_i41_eq']} Y44={r['tm_y44_eq']} F45={r['tm_f45_eq']} "
                f"K46={r['ims_k46_eq']} R48={r['ims_r48_eq']} imsKR={r['ims_basic_count']}"
            )


def main() -> None:
    """Run full PTHR34038 sequence survey and write survey.tsv."""
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    entries_csv = out_dir.parent / f"{FAMILY}-entries.csv"
    cache_dir = repo_root / ".cache" / "uniprot_seq"
    seq_cache = SequenceCache(cache_dir)

    rel = PantherRelease(repo_root / DEFAULT_DB)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Missing {FAMILY} tree in {DEFAULT_DB}"
    msa = rel.alignment(FAMILY)
    panther_seqs = map_panther_native_seqs(rel.sequences(FAMILY), tree)

    arthropoda_an = tree.an_of["PTN002145737"]
    neopterygii_an = tree.an_of["PTN002854613"]
    arthropoda_leaves = set(tree.leaves_below(arthropoda_an))
    neopterygii_leaves = set(tree.leaves_below(neopterygii_an))

    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None
    anchor_live, _, _ = resolve_live_uniprot(seq_cache, cache_dir, ANCHOR_ACC)
    anchor_seq = anchor_live or panther_seqs[anchor_an]
    anchor_msa = msa[anchor_an]

    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            reviewed_meta[row["id"]] = row

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    # 1. Survey all 30 PANTHER 19.0 reference-proteome tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        p_seq = panther_seqs.get(an, "")
        live_seq, seq_ver, is_active = resolve_live_uniprot(seq_cache, cache_dir, acc)
        seq = live_seq or p_seq
        assert seq and "-" not in seq, f"Invalid or gapped native sequence for {acc}"
        sf = tree.subfamily_of.get(an) or "PTHR34038:SF1"
        clade_grp = determine_clade_group(an, arthropoda_leaves, neopterygii_leaves)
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
                uniprot_active=is_active,
                seq_version=seq_ver,
                seq_matches_panther19=(live_seq == p_seq)
                if live_seq is not None
                else True,
                seq=seq,
                mapped=mapped,
                aligned_cols=aligned_cols,
            )
        )

    # 2. Survey any reviewed Swiss-Prot entries outside the 30-leaf PANTHER tree
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        live_seq, seq_ver, is_active = resolve_live_uniprot(seq_cache, cache_dir, acc)
        assert live_seq is not None, f"Missing sequence for reviewed entry {acc}"
        sf = meta["subfamily"]
        mapped, aligned_cols = fallback_global_align(anchor_seq, live_seq)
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
                uniprot_active=is_active,
                seq_version=seq_ver,
                seq_matches_panther19=False,
                seq=live_seq,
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
