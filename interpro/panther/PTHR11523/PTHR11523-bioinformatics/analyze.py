#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR11523.

Inputs (strictly sequence/tree/InterPro member lists; ZERO GOA or PAINT labels read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 family tree, MSA, full native sequences)
  - interpro/panther/PTHR11523/PTHR11523-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (native ungapped UniProtKB sequences for reviewed entries outside the 152-leaf tree)

Outputs:
  - interpro/panther/PTHR11523/PTHR11523-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue positions and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive coordinates; zero '-' gap characters).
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

FAMILY = "PTHR11523"
ANCHOR_ACC = "P05026"  # Human ATP1B1 (303 aa, sequence version 1)

# Kyte-Doolittle hydropathy scale for 19-aa single-pass TM helix detection
KD = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5, "M": 1.9, "A": 1.8,
    "G": -0.4, "T": -0.7, "S": -0.8, "W": -0.9, "Y": -1.3, "P": -1.6,
    "H": -3.2, "E": -3.5, "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}

# Functional positions on human ATP1B1 (UniProtKB:P05026, seq v1, 303 aa):
#   TM_START = 36 (Ile36), TM_Y39 = 39, TM_Y43 = 43 (alpha-TM7 contact aromatics; mature dog/pig Tyr40/Tyr44 in some crystal numbering)
#   SS1 = Cys126-Cys149, SS2 = Cys159-Cys175, SS3 = Cys213-Cys276
#   ECTO_MOTIF_START = 242 (YYPYYGK at 242-248, alpha-L7/8 ectodomain contact loop)
ANCHOR_SITES = {
    "tm_start": 36,
    "tm_y1": 39,
    "tm_y2": 43,
    "ss1_a": 126,
    "ss1_b": 149,
    "ss2_a": 159,
    "ss2_b": 175,
    "ss3_a": 213,
    "ss3_b": 276,
    "ecto_motif_start": 242,
}


def find_tm_window(seq: str, window: int = 19, max_end: int = 175) -> tuple[int, int, float]:
    """Find highest-scoring 19-aa Kyte-Doolittle hydrophobic TM segment in N-terminal region."""
    limit = min(len(seq), max_end)
    if limit < window:
        return (0, 0, -99.0)
    best_start = 1
    best_score = -99.0
    for i in range(0, limit - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, -1.0) for aa in sub) / window
        if score > best_score:
            best_score = score
            best_start = i + 1
    return (best_start, best_start + window - 1, round(best_score, 3))


def count_tm_helices(seq: str, window: int = 19, threshold: float = 1.6) -> int:
    """Greedy non-overlapping count of hydrophobic 19-aa segments >= threshold."""
    hits: list[int] = []
    i = 0
    while i <= len(seq) - window:
        sub = seq[i : i + window]
        score = sum(KD.get(aa, -1.0) for aa in sub) / window
        if score >= threshold:
            hits.append(i + 1)
            i += window
        else:
            i += 1
    return len(hits)


def map_native_seq_dict(raw_seqs: dict[str, str], tree) -> dict[str, str]:
    """Index native sequences from PANTHER19.0.sqlite by AN id and accession."""
    by_an: dict[str, str] = {}
    by_acc: dict[str, str] = {}
    for header, seq in raw_seqs.items():
        clean_seq = seq.replace("-", "").strip()
        tok = header.split()[0]
        if "|" in tok:
            lid = parse_long_id(tok)
            if lid.accession:
                by_acc[lid.accession] = clean_seq
            an = tree.find_leaf(f"UniProtKB:{lid.accession}") if lid.accession else None
            if an:
                by_an[an] = clean_seq
        elif tok.startswith("AN"):
            by_an[tok] = clean_seq
    for an, node in tree.nodes.items():
        if node.event == LEAF and an not in by_an:
            lid = parse_long_id(node.long_id)
            if lid.accession in by_acc:
                by_an[an] = by_acc[lid.accession]
    return by_an


def pairwise_ungapped_map(anchor_seq: str, target_seq: str, msa_anchor: str | None = None, msa_target: str | None = None):
    """Map anchor 1-based positions to target 1-based positions via PANTHER MSA + embed_row."""
    if msa_anchor is None or msa_target is None:
        return {}
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return {}
    mapping: dict[int, int] = {}
    for name, apos in ANCHOR_SITES.items():
        col = column_of_position(emb_a, apos)
        if col is not None:
            tpos, _ = emb_t[col]
            mapping[name] = tpos
        else:
            mapping[name] = 0
    return mapping


def fallback_ungapped_needleman(anchor_seq: str, target_seq: str) -> dict[int, int]:
    """Simple global DP alignment on native ungapped sequences for non-tree Swiss-Prot entries."""
    m, n = len(anchor_seq), len(target_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    bt = [[0] * (n + 1) for _ in range(m + 1)]  # 1=diag, 2=up, 3=left
    for i in range(1, m + 1):
        dp[i][0] = -2 * i
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = -2 * j
        bt[0][j] = 3
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        row_prev = dp[i - 1]
        row_cur = dp[i]
        bt_cur = bt[i]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            s_diag = row_prev[j - 1] + (3 if ai == bj else (1 if {ai, bj} in ({"Y", "F"}, {"K", "R"}, {"D", "E"}, {"I", "L"}, {"I", "V"}, {"L", "V"}) else -1))
            s_up = row_prev[j] - 2
            s_left = row_cur[j - 1] - 2
            if s_diag >= s_up and s_diag >= s_left:
                row_cur[j] = s_diag
                bt_cur[j] = 1
            elif s_up >= s_left:
                row_cur[j] = s_up
                bt_cur[j] = 2
            else:
                row_cur[j] = s_left
                bt_cur[j] = 3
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
    return {name: pos_map.get(apos, 0) for name, apos in ANCHOR_SITES.items()}


def main() -> None:
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    entries_csv = out_dir.parent / f"{FAMILY}-entries.csv"
    seq_cache = SequenceCache(repo_root / ".cache" / "uniprot_seq")

    rel = PantherRelease(repo_root / DEFAULT_DB)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Missing {FAMILY} tree in {DEFAULT_DB}"
    msa = rel.alignment(FAMILY)
    native_by_an = map_native_seq_dict(rel.sequences(FAMILY), tree)

    # Identify key clade leaf sets in PANTHER 19.0 tree
    sf11_an = tree.an_of["PTN002609202"]          # Euteleostomi ATP4B SF11 clade (18 leaves)
    sf12_an = tree.an_of["PTN002609208"]          # Euteleostomi ATP1B4 SF12 clade (21 leaves)
    eutheria_sf12_an = tree.an_of["PTN000162649"] # Eutheria BetaM clade inside SF12 (11 leaves)

    sf11_leaves = set(tree.leaves_below(sf11_an))
    sf12_leaves = set(tree.leaves_below(sf12_an))
    eutheria_sf12_leaves = set(tree.leaves_below(eutheria_sf12_an))

    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None
    anchor_seq = native_by_an[anchor_an]
    anchor_msa = msa[anchor_an]

    # Load reviewed Swiss-Prot entries from PTHR11523-entries.csv
    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            reviewed_meta[r["id"]] = r

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    # 1. Process all 152 PANTHER 19.0 tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        seq = native_by_an.get(an) or seq_cache.get(f"UniProtKB:{acc}")
        assert "-" not in seq, f"Gap character found in native sequence of {acc}"
        sf = tree.subfamily_of.get(an, "")
        clade_group = (
            "SF12_Eutheria_BetaM"
            if an in eutheria_sf12_leaves
            else "SF12_NonEutheria"
            if an in sf12_leaves
            else "SF11_Gastric_ATP4B"
            if an in sf11_leaves
            else sf or "Other"
        )
        mapped = pairwise_ungapped_map(anchor_seq, seq, anchor_msa, msa.get(an))
        if not mapped:
            mapped = fallback_ungapped_needleman(anchor_seq, seq)
        rows_out.append(
            score_protein(
                dataset="panther19_tree_leaf",
                leaf_ptn=tree.ptn_of.get(an, an),
                accession=acc,
                organism=lid.organism,
                gene_id=reviewed_meta.get(acc, {}).get("gene") or lid.gene_id,
                subfamily=sf,
                clade_group=clade_group,
                is_reviewed=acc in reviewed_meta,
                seq=seq,
                mapped=mapped,
            )
        )

    # 2. Process reviewed Swiss-Prot entries outside the 152-leaf PANTHER reference proteome tree
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        seq = seq_cache.get(f"UniProtKB:{acc}").replace("-", "").strip()
        sf = meta["subfamily"]
        tax = meta["full_tax_name"]
        clade_group = (
            "SF12_Eutheria_BetaM"
            if sf == "PTHR11523:SF12" and any(k in tax for k in ("Bos", "Sus", "Rattus", "Mus", "Homo"))
            else "SF12_NonEutheria"
            if sf == "PTHR11523:SF12"
            else "SF11_Gastric_ATP4B"
            if sf == "PTHR11523:SF11"
            else sf
        )
        mapped = fallback_ungapped_needleman(anchor_seq, seq)
        rows_out.append(
            score_protein(
                dataset="swissprot_extra",
                leaf_ptn="-",
                accession=acc,
                organism=meta["source_tax_name"],
                gene_id=meta["gene"] or "-",
                subfamily=sf,
                clade_group=clade_group,
                is_reviewed=True,
                seq=seq,
                mapped=mapped,
            )
        )

    out_tsv = out_dir / "survey.tsv"
    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print_summary(rows_out)


def residue_str(seq: str, pos: int) -> str:
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def residue_char(seq: str, pos: int) -> str:
    if pos <= 0 or pos > len(seq):
        return "-"
    return seq[pos - 1]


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
) -> dict[str, object]:
    tm_s, tm_e, tm_kd = find_tm_window(seq, window=19, max_end=175)
    tm_count = count_tm_helices(seq, window=19, threshold=1.6)
    ntail_end = max(0, (mapped.get("tm_start") or tm_s) - 1)
    ntail = seq[:ntail_end]
    ectodomain_start = max(tm_e + 1, (mapped.get("tm_start") or tm_s) + 21)
    ectodomain_len = max(0, len(seq) - ectodomain_start + 1)

    ntail_e = ntail.count("E")
    ntail_ed = ntail.count("E") + ntail.count("D")
    ntail_ed_frac = round(ntail_ed / len(ntail), 3) if ntail else 0.0
    ncap_rk = sum(1 for aa in seq[:12] if aa in ("R", "K"))
    has_poly_glu = bool(re.search(r"[ED]{6,}", ntail))
    has_yxxphi_ntail = bool(re.search(r"Y..[WFYLIVM]", ntail))

    ss_pairs = [
        (mapped.get("ss1_a", 0), mapped.get("ss1_b", 0)),
        (mapped.get("ss2_a", 0), mapped.get("ss2_b", 0)),
        (mapped.get("ss3_a", 0), mapped.get("ss3_b", 0)),
    ]
    intact_ss = sum(
        1 for a, b in ss_pairs if residue_char(seq, a) == "C" and residue_char(seq, b) == "C"
    )

    mstart = mapped.get("ecto_motif_start", 0)
    ecto_7mer = seq[mstart - 1 : mstart + 6] if 1 <= mstart <= len(seq) - 6 else "-"
    assert "-" not in ecto_7mer or ecto_7mer == "-"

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
        "tm_kd_start": tm_s,
        "tm_kd_end": tm_e,
        "tm_kd_score": tm_kd,
        "tm_segments_ge1_6": tm_count,
        "ntail_len": len(ntail),
        "ectodomain_len": ectodomain_len,
        "ntail_glu_count": ntail_e,
        "ntail_ed_frac": ntail_ed_frac,
        "ncap12_rk_count": ncap_rk,
        "ntail_has_acidic_run6": has_poly_glu,
        "ntail_has_yxxphi": has_yxxphi_ntail,
        "tm_y39_eq": residue_str(seq, mapped.get("tm_y1", 0)),
        "tm_y43_eq": residue_str(seq, mapped.get("tm_y2", 0)),
        "ss1_c126_eq": residue_str(seq, mapped.get("ss1_a", 0)),
        "ss1_c149_eq": residue_str(seq, mapped.get("ss1_b", 0)),
        "ss2_c159_eq": residue_str(seq, mapped.get("ss2_a", 0)),
        "ss2_c175_eq": residue_str(seq, mapped.get("ss2_b", 0)),
        "ss3_c213_eq": residue_str(seq, mapped.get("ss3_a", 0)),
        "ss3_c276_eq": residue_str(seq, mapped.get("ss3_b", 0)),
        "intact_ss_pairs": intact_ss,
        "ecto_242_7mer": ecto_7mer,
    }


def print_summary(rows: list[dict[str, object]]) -> None:
    tree_rows = [r for r in rows if r["dataset"] == "panther19_tree_leaf"]
    rev_rows = [r for r in rows if r["is_reviewed"]]
    print(f"Total surveyed proteins: {len(rows)} ({len(tree_rows)} PANTHER 19.0 tree leaves; {len(rev_rows)} Swiss-Prot reviewed)")
    ss_dist = Counter(r["intact_ss_pairs"] for r in tree_rows)
    print("Tree leaves intact_ss_pairs distribution:", dict(sorted(ss_dist.items())))
    ss_rev = Counter(r["intact_ss_pairs"] for r in rev_rows)
    print("Reviewed Swiss-Prot intact_ss_pairs distribution:", dict(sorted(ss_rev.items())))

    by_group: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_group[str(r["clade_group"])].append(r)

    print("\n--- Clade/Subfamily Breakdown (152 PANTHER 19.0 Tree Leaves) ---")
    for grp in sorted(by_group):
        g = by_group[grp]
        n = len(g)
        ss3 = sum(1 for r in g if r["intact_ss_pairs"] == 3)
        lens = [int(r["length"]) for r in g]
        ntails = [int(r["ntail_len"]) for r in g]
        glus = [int(r["ntail_glu_count"]) for r in g]
        poly_e = sum(1 for r in g if r["ntail_has_acidic_run6"])
        yxx = sum(1 for r in g if r["ntail_has_yxxphi"])
        tm_arom1 = sum(1 for r in g if str(r["tm_y39_eq"])[:1] in ("Y", "F"))
        tm_arom2 = sum(1 for r in g if str(r["tm_y43_eq"])[:1] in ("Y", "F"))
        motifs = Counter(str(r["ecto_242_7mer"]) for r in g).most_common(3)
        print(
            f"{grp:22s} n={n:3d} | len={min(lens)}-{max(lens)} | ntail={min(ntails)}-{max(ntails)} "
            f"| E={min(glus)}-{max(glus)} | acidic6={poly_e}/{n} | YxxPhi={yxx}/{n} "
            f"| 3xSS={ss3}/{n} | TM39_YF={tm_arom1}/{n} TM43_YF={tm_arom2}/{n} | top_7mer={motifs}"
        )

    print("\n--- Outliers in Tree Leaves with <3 Disulfide Pairs ---")
    for r in tree_rows:
        if int(r["intact_ss_pairs"]) < 3:
            print(
                f"  {r['leaf_ptn']} {r['accession']} ({r['organism']}, {r['subfamily']}, len={r['length']}): "
                f"SS1={r['ss1_c126_eq']}-{r['ss1_c149_eq']} SS2={r['ss2_c159_eq']}-{r['ss2_c175_eq']} SS3={r['ss3_c213_eq']}-{r['ss3_c276_eq']}"
            )

    print("\n--- Key Reviewed & Focal Targets ---")
    focal = {"P05026", "P14415", "P54709", "P51164", "Q9UN42", "Q24048", "Q93235", "Q202B1", "Q2HZ96", "Q99ME6", "Q9BDK6", "A7MB71", "E7F9R1"}
    for r in rows:
        if r["accession"] in focal:
            print(
                f"  {r['accession']:8s} {str(r['gene']):8s} {str(r['organism']):18s} {str(r['clade_group']):22s} "
                f"len={r['length']:3d} ntail={r['ntail_len']:3d} E={r['ntail_glu_count']:2d} RK12={r['ncap12_rk_count']} "
                f"TM=({r['tm_y39_eq']},{r['tm_y43_eq']}) SS=({r['ss1_c126_eq']}-{r['ss1_c149_eq']},{r['ss2_c159_eq']}-{r['ss2_c175_eq']},{r['ss3_c213_eq']}-{r['ss3_c276_eq']}) "
                f"7mer={r['ecto_242_7mer']}"
            )


if __name__ == "__main__":
    main()
