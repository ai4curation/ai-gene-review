#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-domain survey of PANTHER:PTHR12733.

Inputs (strictly sequence, phylogenetic tree, and InterPro member lists; ZERO GOA or PAINT
annotations or UniProt functional prose read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and native sequences)
  - interpro/panther/PTHR12733/PTHR12733-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (live ungapped UniProtKB sequences & sequence versions)

Outputs:
  - interpro/panther/PTHR12733/PTHR12733-bioinformatics/survey.tsv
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

FAMILY = "PTHR12733"
ANCHOR_ACC = (
    "P24539"  # Human ATP5PB (256 aa, UniProt sequence version 2; mature = pos - 42)
)
YEAST_ANCHOR_ACC = (
    "P05626"  # S. cerevisiae ATP4 (244 aa, seq version 2; mature = pos - 35)
)

# Kyte-Doolittle hydropathy scale for inner-membrane helix (bH2 / bH3) detection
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

# Structurally and mutageneically defined 1-based anchor positions on human ATP5PB (P24539, seq v2):
#   P43       : mature N-terminus after 42-aa matrix transit-peptide cleavage (PMID:1831354, PMID:25944712)
#   K53       : conserved basic residue in N-terminal subunit-d-interacting segment (mature Lys11; PMID:32900941)
#   G75 / Y86 : N- and C-proximal anchors of first transmembrane helix bH2 (74-89; mature 32-47; PMID:32900941)
#   E91 / Y93 / V94 : conserved IMS dimerization turn between bH2 and bH3 (90-96; yeast Atp4p E83/Y85/V86; PMID:18293929)
#   E98       : bH3 N-cap hydrogen-bonded to Fo proton-inlet water W1 (bovine mature bGlu-56; PMID:32900941)
#   Y111 / G112 : bH3 hydrophobic span corresponding to yeast Atp4p Leu103-Val104 (mature Leu68-Val69; PMID:8068646)
#   K114      : basic matrix stop-transfer cap at exit of bH3 (mature Lys72)
#   D125      : conserved hinge aspartate at base of matrix peripheral-stalk rod (mature Asp83; PMID:32900941)
#   L166 / E179 / D198 : conserved coiled-coil core of peripheral-stalk rod packing with subunit d (PMID:16791136)
#   Y199 / V219 : stator-rod residues contacting F6 Tyr50 and Tyr18 in PDB 2CLY (mature Tyr157 / Val177; PMID:16791136)
#   I240 / L243 / L246 : hydrophobic core of C-terminal helix bH4 tethering OSCP C-terminal domain (PMID:16791136, PMID:32900941)
ANCHOR_SITES: dict[str, int] = {
    "mat_p43": 43,
    "bh1_k53": 53,
    "bh2_g75": 75,
    "bh2_y86": 86,
    "ims_e91": 91,
    "ims_y93": 93,
    "ims_v94": 94,
    "bh3_e98": 98,
    "bh3_y111": 111,
    "bh3_g112": 112,
    "bh3_k114": 114,
    "rod_d125": 125,
    "rod_l166": 166,
    "rod_e179": 179,
    "rod_d198": 198,
    "rod_y199": 199,
    "rod_v219": 219,
    "bh4_i240": 240,
    "bh4_l243": 243,
    "bh4_l246": 246,
}

# Functional zone boundaries in human P24539 1-based precursor coordinates:
BH2_RANGE = range(74, 90)  # 16 aa: first Fo wedge transmembrane helix bH2
IMS_RANGE = range(90, 99)  # 9 aa: IMS dimerization loop + bH3 N-cap Glu98
BH3_RANGE = range(99, 117)  # 18 aa: second Fo channel-sealing transmembrane helix bH3
ROD_RANGE = range(
    117, 231
)  # 114 aa: hinge + continuous matrix stator alpha-helical rod
OSCP_RANGE = range(231, 251)  # 20 aa: C-terminal bH4 OSCP-tethering alpha-helix


def best_kd_window(seq: str, window: int = 15) -> tuple[int, int, float]:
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


def count_tm_segments(seq: str, window: int = 15, threshold: float = 1.25) -> int:
    """Greedy non-overlapping count of hydrophobic 15-aa membrane segments >= threshold."""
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
        clean = seq.replace("-", "").strip().upper()
        tok = header.split()[0]
        if "|" in tok:
            lid = parse_long_id(tok)
            if lid.accession:
                by_acc[lid.accession] = clean
                an = tree.find_leaf(f"UniProtKB:{lid.accession}")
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


def map_all_positions_via_msa(
    anchor_seq: str,
    target_seq: str,
    msa_anchor: str | None,
    msa_target: str | None,
) -> dict[int, int] | None:
    """Map every 1-based anchor position -> 1-based target position via PANTHER 19.0 MSA."""
    if msa_anchor is None or msa_target is None:
        return None
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return None
    pos_map: dict[int, int] = {}
    for apos in range(1, len(anchor_seq) + 1):
        col = column_of_position(emb_a, apos)
        if col is not None and emb_t[col][0] > 0:
            pos_map[apos] = emb_t[col][0]
    return pos_map


def fallback_semiglobal_align(anchor_seq: str, target_seq: str) -> dict[int, int]:
    """Semi-global Needleman-Wunsch map (free terminal gaps) for non-tree or updated sequences."""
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
        {"S", "T"},
    )
    # Free leading gaps on either sequence so N-terminal transit-peptide length differences
    # or mature-sequenced N-termini never distort bH2/bH3/rod alignment.
    for i in range(1, m + 1):
        dp[i][0] = 0
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = 0
        bt[0][j] = 3
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            sub = 4 if ai == bj else (2 if {ai, bj} in conservative else -3)
            s_diag = dp[i - 1][j - 1] + sub
            s_up = dp[i - 1][j] - 3
            s_left = dp[i][j - 1] - 3
            if s_diag >= s_up and s_diag >= s_left:
                dp[i][j] = s_diag
                bt[i][j] = 1
            elif s_up >= s_left:
                dp[i][j] = s_up
                bt[i][j] = 2
            else:
                dp[i][j] = s_left
                bt[i][j] = 3
    # Free trailing gaps: start traceback from best score along bottom row or right column
    best_i, best_j, best_sc = m, n, dp[m][n]
    for j in range(n + 1):
        if dp[m][j] > best_sc:
            best_i, best_j, best_sc = m, j, dp[m][j]
    for i in range(m + 1):
        if dp[i][n] > best_sc:
            best_i, best_j, best_sc = i, n, dp[i][n]

    pos_map: dict[int, int] = {}
    i, j = best_i, best_j
    while i > 0 and j > 0:
        move = bt[i][j]
        if move == 1:
            pos_map[i] = j
            i -= 1
            j -= 1
        elif move == 2:
            i -= 1
        else:
            j -= 1
    return pos_map


def residue_str(seq: str, pos: int) -> str:
    """Format 1-based residue token like 'E98' or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def extract_ungapped_span(
    seq: str, pos_map: dict[int, int], anchor_range: range
) -> str:
    """Extract contiguous native ungapped slice spanning mapped anchor_range endpoints."""
    t_positions = [pos_map[p] for p in anchor_range if p in pos_map and pos_map[p] > 0]
    if not t_positions:
        return ""
    lo, hi = min(t_positions), max(t_positions)
    span = seq[lo - 1 : hi]
    assert "-" not in span
    return span


def classify_clade(tree, an: str | None, tax_name: str, subfamily: str) -> str:
    """Assign phylogenetic clade label strictly from tree ancestry or taxonomy."""
    if subfamily == "PTHR12733:SF6":
        return "Caenorhabditis_SF6_somatic_b2"
    if an is not None:
        ancestors = set(tree.lineage(an))
        if an == "AN121":
            return "Stramenopiles_THAPS"
        if "AN93" in ancestors:
            return "Fungi_ATP4"
        if "AN63" in ancestors:
            return "Nematoda_SF3_b1"
        if "AN72" in ancestors:
            return "Arthropoda_SF3"
        if "AN61" in ancestors:
            return "Spiralia_SF3"
        if "AN5" in ancestors:
            if "AN8" in ancestors:
                return "Vertebrata_SF3"
            return "Invertebrate_Deuterostomia_SF3"
        return "Early_Metazoa_Choanoflagellata_SF3"
    if "Pongo" in tax_name:
        return "Vertebrata_SF3"
    return "Fungi_ATP4"


def classify_architecture(
    *,
    seq: str,
    bh2_cov: int,
    bh2_kd12: float,
    bh3_cov: int,
    bh3_kd14: float,
    rod_cov: int,
    oscp_cov: int,
    oscp_hydrophobic_hits: int,
    ntail_len: int,
    e98_aa: str,
) -> str:
    """Assign sequence-derived domain architecture without consulting any annotations."""
    # Complete or partial loss of the N-terminal Fo membrane-anchoring hairpin (bH2/bH3)
    if bh2_cov < 10 or bh3_cov < 12 or bh2_kd12 < 0.6 or bh3_kd14 < 0.8:
        if rod_cov < 80:
            return "FRAGMENTED_MEMBRANE_AND_ROD_TRUNCATED"
        return "MEMBRANE_ANCHOR_DELETED"
    # Loss of peripheral-stalk stator rod or C-terminal bH4 OSCP-binding hook, or scrambled C-terminus
    if rod_cov < 85:
        return "STATOR_ROD_AND_OSCP_TRUNCATED"
    if oscp_cov < 12 or oscp_hydrophobic_hits < 2 or e98_aa == "K":
        return "OSCP_HOOK_REPLACED_OR_TRUNCATED"
    # Intact bH2-bH3-rod-bH4, check N-terminal presequence / Met1 status
    if not seq.startswith("M"):
        return "PARTIAL_5P_OR_MATURE_SUBUNIT_B"
    if ntail_len < 15 and len(seq) < 205:
        return "NTERM_PRESEQUENCE_BH1_DELETED"
    return "CANONICAL_DUAL_TM_STATOR_B"


def main() -> None:
    repo_root = Path(__file__).resolve().parents[4]
    db_path = repo_root / DEFAULT_DB
    entries_csv = repo_root / "interpro/panther/PTHR12733/PTHR12733-entries.csv"
    seq_dir = repo_root / ".cache/uniprot_seq"
    out_tsv = Path(__file__).resolve().parent / "survey.tsv"

    rel = PantherRelease(db_path)
    tree = rel.tree(FAMILY)
    msa = rel.alignment(FAMILY)
    raw_seqs = rel.sequences(FAMILY)
    panther_by_an = map_panther_native_seqs(raw_seqs, tree)

    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(newline="") as fh:
        for row in csv.DictReader(fh):
            reviewed_meta[row["id"]] = row

    anchor_seq = (seq_dir / f"{ANCHOR_ACC}.seq").read_text().strip()
    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None
    msa_anchor = msa[anchor_an]

    yeast_seq = (seq_dir / f"{YEAST_ANCHOR_ACC}.seq").read_text().strip()
    yeast_an = tree.find_leaf(f"UniProtKB:{YEAST_ANCHOR_ACC}")
    assert yeast_an is not None
    human_to_yeast = map_all_positions_via_msa(
        anchor_seq, yeast_seq, msa_anchor, msa[yeast_an]
    )
    assert human_to_yeast is not None

    rows: list[dict[str, object]] = []
    tree_accs: set[str] = set()

    # 1. Score all 65 PANTHER 19.0 reference-proteome tree leaves
    for an, node in sorted(tree.nodes.items(), key=lambda kv: int(kv[0][2:])):
        if node.event != LEAF:
            continue
        lid = parse_long_id(node.long_id)
        acc = lid.accession
        tree_accs.add(acc)
        ptn = tree.ptn_of[an]
        sf = tree.subfamily_of.get(an, "")

        seq_file = seq_dir / f"{acc}.seq"
        sv_file = seq_dir / f"{acc}.sv"
        if seq_file.exists():
            seq = seq_file.read_text().strip()
            seq_ver = sv_file.read_text().strip() if sv_file.exists() else "-"
            seq_source = "uniprot_live"
        else:
            seq = panther_by_an[an]
            seq_ver = "retired"
            seq_source = "panther_19_retired_uniprot"

        pos_map = map_all_positions_via_msa(anchor_seq, seq, msa_anchor, msa.get(an))
        align_method = "panther_msa"
        if pos_map is None:
            pos_map = fallback_semiglobal_align(anchor_seq, seq)
            align_method = "semiglobal_seq_updated"

        rows.append(
            build_row(
                dataset="panther_tree_leaf",
                an=an,
                leaf_ptn=ptn,
                accession=acc,
                organism=lid.organism,
                gene_id=reviewed_meta.get(acc, {}).get("gene") or lid.gene_id,
                subfamily=sf,
                clade_group=classify_clade(tree, an, lid.organism, sf),
                is_reviewed=acc in reviewed_meta,
                seq_source=seq_source,
                seq_version=seq_ver,
                align_method=align_method,
                seq=seq,
                pos_map=pos_map,
                msa_row=msa.get(an),
            )
        )

    # 2. Score additional reviewed Swiss-Prot entries in PTHR12733-entries.csv not in tree
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in tree_accs:
            continue
        seq = (seq_dir / f"{acc}.seq").read_text().strip()
        sv_file = seq_dir / f"{acc}.sv"
        seq_ver = sv_file.read_text().strip() if sv_file.exists() else "-"
        sf = meta["subfamily"]
        clade = classify_clade(tree, None, meta["source_tax_name"], sf)
        if clade == "Fungi_ATP4":
            ymap = fallback_semiglobal_align(yeast_seq, seq)
            pos_map = {hp: ymap[yp] for hp, yp in human_to_yeast.items() if yp in ymap}
            align_method = "semiglobal_via_yeast_msa"
        else:
            pos_map = fallback_semiglobal_align(anchor_seq, seq)
            align_method = "semiglobal_non_tree"
        rows.append(
            build_row(
                dataset="non_tree_swissprot",
                an="-",
                leaf_ptn="-",
                accession=acc,
                organism=meta["source_tax_name"].split("(")[0].strip(),
                gene_id=meta["gene"] or acc,
                subfamily=sf,
                clade_group=clade,
                is_reviewed=True,
                seq_source="uniprot_live",
                seq_version=seq_ver,
                align_method=align_method,
                seq=seq,
                pos_map=pos_map,
                msa_row=None,
            )
        )

    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_tsv}")
    tree_rows = [r for r in rows if r["dataset"] == "panther_tree_leaf"]
    print(
        f"  Tree leaves: {len(tree_rows)} | Non-tree Swiss-Prot: {len(rows) - len(tree_rows)}"
    )
    print("\nArchitecture counts (all 70):")
    for k, v in Counter(str(r["architecture_class"]) for r in rows).most_common():
        print(f"  {k:40s}: {v}")
    print("\nClade counts (all 70):")
    for k, v in Counter(str(r["clade_group"]) for r in rows).most_common():
        print(f"  {k:40s}: {v}")
    print("\nNon-canonical / retired rows:")
    for r in rows:
        if (
            r["architecture_class"] != "CANONICAL_DUAL_TM_STATOR_B"
            or r["seq_source"] != "uniprot_live"
        ):
            print(
                f"  {r['accession']:10s} {r['leaf_ptn']:13s} {r['organism']:18s} "
                f"len={r['seq_len']:3d} src={r['seq_source']:26s} "
                f"bh2={r['bh2_cov']:2d}({r['bh2_kd12']}) bh3={r['bh3_cov']:2d}({r['bh3_kd14']}) "
                f"rod={r['rod_cov']:3d} oscp={r['oscp_cov']:2d} -> {r['architecture_class']}"
            )


def build_row(
    *,
    dataset: str,
    an: str,
    leaf_ptn: str,
    accession: str,
    organism: str,
    gene_id: str,
    subfamily: str,
    clade_group: str,
    is_reviewed: bool,
    seq_source: str,
    seq_version: str,
    align_method: str,
    seq: str,
    pos_map: dict[int, int],
    msa_row: str | None,
) -> dict[str, object]:
    """Compute non-circular domain, hydropathy, and residue metrics for one protein."""
    best_s, best_e, max_kd15 = best_kd_window(seq, window=15)
    tm15_count = count_tm_segments(seq, window=15, threshold=1.25)

    # Zone coverages (MSA column occupancy when embed_row succeeded, else pos_map occupancy)
    if msa_row is not None and align_method == "panther_msa":
        bh2_cov = sum(1 for c in msa_row[71:87] if c != "-")
        bh3_cov = sum(1 for c in msa_row[96:114] if c != "-")
        rod_cov = sum(1 for c in msa_row[114:225] if c != "-")
        oscp_cov = sum(1 for c in msa_row[226:247] if c != "-")
    else:
        bh2_cov = sum(1 for p in BH2_RANGE if p in pos_map)
        bh3_cov = sum(1 for p in BH3_RANGE if p in pos_map)
        rod_cov = min(111, sum(1 for p in ROD_RANGE if p in pos_map))
        oscp_cov = sum(1 for p in range(230, 251) if p in pos_map)

    bh2_span = extract_ungapped_span(seq, pos_map, BH2_RANGE)
    ims_span = extract_ungapped_span(seq, pos_map, IMS_RANGE)
    bh3_span = extract_ungapped_span(seq, pos_map, BH3_RANGE)

    _, _, bh2_kd12 = (
        best_kd_window(bh2_span, window=min(12, max(6, len(bh2_span))))
        if len(bh2_span) >= 10
        else (0, 0, -99.0)
    )
    _, _, bh3_kd14 = (
        best_kd_window(bh3_span, window=min(14, max(8, len(bh3_span))))
        if len(bh3_span) >= 12
        else (0, 0, -99.0)
    )

    k53_pos = pos_map.get(ANCHOR_SITES["bh1_k53"], 0)
    ntail_len = max(0, k53_pos - 11) if k53_pos > 0 else 0
    nterm35 = seq[: min(35, len(seq))]
    nterm35_kr = sum(1 for aa in nterm35 if aa in ("K", "R"))
    nterm35_de = sum(1 for aa in nterm35 if aa in ("D", "E"))
    nterm35_net_charge = nterm35_kr - nterm35_de

    e98_pos = pos_map.get(ANCHOR_SITES["bh3_e98"], 0)
    e98_aa = seq[e98_pos - 1] if 1 <= e98_pos <= len(seq) else "-"

    oscp_hydrophobic_hits = 0
    for oscp_site in ("bh4_i240", "bh4_l243", "bh4_l246"):
        tp = pos_map.get(ANCHOR_SITES[oscp_site], 0)
        if 1 <= tp <= len(seq) and seq[tp - 1] in {"I", "L", "V", "M", "F", "A"}:
            oscp_hydrophobic_hits += 1

    arch = classify_architecture(
        seq=seq,
        bh2_cov=bh2_cov,
        bh2_kd12=bh2_kd12,
        bh3_cov=bh3_cov,
        bh3_kd14=bh3_kd14,
        rod_cov=rod_cov,
        oscp_cov=oscp_cov,
        oscp_hydrophobic_hits=oscp_hydrophobic_hits,
        ntail_len=ntail_len,
        e98_aa=e98_aa,
    )

    row: dict[str, object] = {
        "dataset": dataset,
        "an_node": an,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "organism": organism,
        "gene_id": gene_id,
        "subfamily": subfamily,
        "clade_group": clade_group,
        "is_reviewed": is_reviewed,
        "seq_source": seq_source,
        "seq_version": seq_version,
        "align_method": align_method,
        "seq_len": len(seq),
        "ntail_len": ntail_len,
        "nterm35_net_charge": nterm35_net_charge,
        "tm15_count": tm15_count,
        "max_kd15_window": f"{best_s}-{best_e}" if best_s > 0 else "-",
        "max_kd15_score": max_kd15,
        "bh2_cov": bh2_cov,
        "bh2_kd12": bh2_kd12,
        "ims_loop_span": ims_span or "-",
        "bh3_cov": bh3_cov,
        "bh3_kd14": bh3_kd14,
        "rod_cov": rod_cov,
        "oscp_cov": oscp_cov,
    }
    for site_name, apos in ANCHOR_SITES.items():
        row[site_name] = residue_str(seq, pos_map.get(apos, 0))
    row["architecture_class"] = arch
    return row


if __name__ == "__main__":
    main()
