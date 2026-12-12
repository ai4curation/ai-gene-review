#!/usr/bin/env python3
"""Reproducible sequence, domain-architecture, and MSA residue survey of PANTHER:PTHR45879.

Covers:
  1. All 72 PANTHER 19.0 phylogenetic tree leaves (32 species) in PANTHER19.0.sqlite
  2. All 33 indexed rows in .cache/panther/panther-members-19.0.tsv
  3. All 16 reviewed Swiss-Prot entries in interpro/panther/PTHR45879/PTHR45879-entries.csv

Anchor protein: human CREB1 (UniProtKB:P16220, 327 aa, sequence_version=3; isoform CREB-B,
which is 14 aa shorter than the 341-aa CREB-A isoform P16220-1 used in classic "Ser133"
literature).

Strictly non-circular: uses only sequence, MSA, tree topology, and structural coordinates
(PDB:1KDX / PDB:2LXT for pKID-KIX; PDB:1DH3 / PDB:5ZK1 / PDB:5ZKO for bZIP-CRE and
CRTC2-CREB1-CRE); reads zero GO annotations.
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
import zlib
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
FAM_DIR = REPO_ROOT / "interpro" / "panther" / "PTHR45879"
OUT_DIR = Path(__file__).resolve().parent
SQLITE_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
MEMBERS_TSV = REPO_ROOT / ".cache" / "panther" / "panther-members-19.0.tsv"
SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"
ENTRIES_CSV = FAM_DIR / "PTHR45879-entries.csv"

ANCHOR_ACC = "P16220"
ANCHOR_AN = "AN16"

# Secondary accessions of human CREB1 (P16220) present in panther-members-19.0.tsv
SECONDARY_TO_PRIMARY = {
    "P21934": "P16220",
    "Q6V963": "P16220",
    "Q9UMA7": "P16220",
}

# Known inactive UniProtKB accessions retained in PANTHER 19.0 snapshot
KNOWN_INACTIVE = {
    "A0A5F5XL40": "DELETED in UniProtKB (horse CREM redundant TrEMBL entry)",
    "A0A8I6AH23": "DELETED in UniProtKB (rat Creb1 redundant TrEMBL isoform alongside AN24 P15337)",
    "A0A8M9PLS1": "DELETED in UniProtKB (zebrafish crem redundant TrEMBL entry)",
    "B7QE44": "DELETED in UniProtKB (Ixodes scapularis CrebB obsolete vectorbase gene model)",
    "M3W964": "DELETED in UniProtKB (cat CREB1 obsolete Ensembl TrEMBL model)",
    "M3WJP1": "DELETED in UniProtKB (cat ATF1 obsolete Ensembl TrEMBL model)",
}

# Anchor 1-based positions in human CREB1 (P16220, 327 aa, sv=3)
KEY_SITES = [
    # KID phospho-acceptor & CBP/p300 KIX-binding motif (PDB:1KDX, PDB:2LXT)
    (116, "R", "KID_Arg116_P_minus_3"),
    (117, "R", "KID_Arg117_P_minus_2"),
    (118, "P", "KID_Pro118_P_minus_1"),
    (119, "S", "KID_Ser119_phospho_acceptor"),
    (120, "Y", "KID_Tyr120_KIX_hydrophobic_P_plus_1"),
    (124, "L", "KID_Leu124_alphaB_KIX_groove"),
    (126, "D", "KID_Asp126_alphaB_acidic_cap"),
    (127, "L", "KID_Leu127_alphaB_KIX_groove"),
    # C-terminal bZIP basic CRE-recognition motif (PDB:1DH3, PDB:5ZK1)
    (279, "N", "bZIP_Asn279_CRE_major_groove"),
    (282, "A", "bZIP_Ala282_CRE_hydrophobic_contact"),
    (283, "A", "bZIP_Ala283_CRE_hydrophobic_contact"),
    (286, "C", "bZIP_Cys286_redox_CRE_pocket"),
    (287, "R", "bZIP_Arg287_CRE_central_CpG_guanine"),
    (293, "Y", "bZIP_Tyr293_Mg2_water_cavity"),
    # CRTC coactivator docking dyad & coiled-coil leucine zipper heptad (PDB:5ZKO, PDB:1DH3)
    (297, "L", "ZIP_Leu297_heptad_d1"),
    (298, "E", "CRTC_Glu298_salt_bridge"),
    (300, "R", "CRTC_Arg300_essential_docking"),
    (304, "L", "ZIP_Leu304_heptad_d2"),
    (307, "Q", "ZIP_Gln307_heptad_g2"),
    (308, "N", "ZIP_Asn308_heptad_a3_polar_register"),
    (311, "L", "ZIP_Leu311_heptad_d3"),
    (318, "L", "ZIP_Leu318_heptad_d4"),
]


def parse_fasta(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    cur_h = None
    buf: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if cur_h is not None:
                out[cur_h] = "".join(buf)
            cur_h = line[1:].strip()
            buf = []
        else:
            buf.append(line)
    if cur_h is not None:
        out[cur_h] = "".join(buf)
    return out


def load_live_seq(acc: str) -> tuple[str | None, int | None]:
    seq_p = SEQ_CACHE / f"{acc}.seq"
    sv_p = SEQ_CACHE / f"{acc}.sv"
    if not seq_p.exists():
        return None, None
    seq = seq_p.read_text().strip()
    sv = int(sv_p.read_text().strip()) if sv_p.exists() else None
    return seq, sv


def map_msa_columns(msa_seq: str, full_seq: str) -> tuple[dict[int, int], dict[int, int]]:
    """Map 1-based sequence positions <-> 0-based MSA columns.

    PANTHER MSA strips unaligned lowercase/insertion segments from some leaves or uses '-'
    for gaps and '.'/lowercase if present. In PANTHER19.0.sqlite, msa sequences contain
    uppercase letters and '-' only, representing aligned match states that form an ordered
    subsequence (typically contiguous blocks) of the PANTHER archived sequence.
    """
    ungapped = msa_seq.replace("-", "")
    # Exact substring or greedy subsequence alignment onto full_seq
    pos_to_col: dict[int, int] = {}
    col_to_pos: dict[int, int] = {}

    # Dynamic programming LCS to align ungapped MSA match states onto full_seq exactly
    m, n = len(ungapped), len(full_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        ui = ungapped[i]
        row_i = dp[i]
        row_ip1 = dp[i + 1]
        for j in range(n - 1, -1, -1):
            if ui == full_seq[j]:
                row_i[j] = 1 + row_ip1[j + 1]
            else:
                a = row_ip1[j]
                b = row_i[j + 1]
                row_i[j] = a if a >= b else b

    # Reconstruct 0-based ungapped index -> 1-based full_seq position
    ug_to_pos: dict[int, int] = {}
    i = j = 0
    while i < m and j < n:
        if ungapped[i] == full_seq[j] and dp[i][j] == 1 + dp[i + 1][j + 1]:
            ug_to_pos[i] = j + 1
            i += 1
            j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1

    ug_idx = 0
    for col, ch in enumerate(msa_seq):
        if ch != "-":
            if ug_idx in ug_to_pos:
                p = ug_to_pos[ug_idx]
                pos_to_col[p] = col
                col_to_pos[col] = p
            ug_idx += 1
    return pos_to_col, col_to_pos


def find_motif_positions(seq: str, anchor_mapped: dict[int, tuple[int | None, str]]) -> dict[str, str]:
    """Summarize N-terminal Q1 length, KID motif, Q2 length, and bZIP motif directly on `seq`."""
    kid_m = re.search(r"RR[PA][ST][YFLM]", seq)
    bzip_m = re.search(r"N..AA..CR", seq)
    kid_start = kid_m.start() + 1 if kid_m else None
    bzip_start = bzip_m.start() + 1 if bzip_m else None

    # Pre-KID N-terminal segment (contains Q1 in CREB1/CREM, truncated in ATF1 SF2)
    nterm_len = (kid_start - 1) if kid_start else None
    nterm_qp_frac = None
    if kid_start and kid_start > 1:
        seg = seq[: kid_start - 1]
        nterm_qp_frac = round(sum(1 for c in seg if c in "QPST") / len(seg), 3)

    # Inter-KID-to-bZIP segment (contains Q2 / CAD domain)
    q2_span = None
    q2_q_count = None
    if kid_start and bzip_start and bzip_start > kid_start + 15:
        q2_seg = seq[kid_start + 14 : bzip_start - 6]
        q2_span = len(q2_seg)
        q2_q_count = q2_seg.count("Q")

    return {
        "has_kid_rrpsy": bool(kid_m),
        "kid_motif": seq[kid_m.start() : kid_m.start() + 13] if kid_m else "",
        "kid_phospho_pos": str(kid_m.start() + 4) if kid_m else "",
        "kid_phospho_aa": seq[kid_m.start() + 3] if kid_m else "",
        "nterm_pre_kid_len": str(nterm_len) if nterm_len is not None else "",
        "nterm_qpst_frac": str(nterm_qp_frac) if nterm_qp_frac is not None else "",
        "inter_kid_bzip_len": str(q2_span) if q2_span is not None else "",
        "inter_kid_bzip_gln_count": str(q2_q_count) if q2_q_count is not None else "",
        "has_bzip_nxxaaxxcr": bool(bzip_m),
        "bzip_basic_motif": seq[bzip_m.start() : bzip_m.start() + 16] if bzip_m else "",
        "bzip_asn_pos": str(bzip_m.start() + 1) if bzip_m else "",
    }


def main() -> None:
    conn = sqlite3.connect(SQLITE_PATH)
    tree_blob, msa_blob, seq_blob = conn.execute(
        'SELECT tree, msa, sequences FROM family WHERE family="PTHR45879"'
    ).fetchone()
    msa_text = zlib.decompress(msa_blob).decode() if isinstance(msa_blob, bytes) else str(msa_blob)
    seq_text = zlib.decompress(seq_blob).decode() if isinstance(seq_blob, bytes) else str(seq_blob)

    msa_by_an = parse_fasta(msa_text)
    panther_seq_by_acc: dict[str, tuple[str, str]] = {}
    for hdr, s in parse_fasta(seq_text).items():
        # header format: ORGANISM|GeneID|UniProtKB=ACC
        m_acc = re.search(r"UniProtKB=([A-Z0-9]+)", hdr)
        org = hdr.split("|")[0]
        if m_acc:
            panther_seq_by_acc[m_acc.group(1)] = (org, s)

    leaves = conn.execute(
        'SELECT accession, an FROM leaf WHERE family="PTHR45879" ORDER BY an'
    ).fetchall()
    node_info = dict(
        conn.execute(
            'SELECT an, ptn || "|" || COALESCE(subfamily, "") FROM node WHERE family="PTHR45879"'
        ).fetchall()
    )

    # Load panther-members-19.0.tsv rows for PTHR45879
    indexed_members: dict[str, str] = {}
    with open(MEMBERS_TSV) as fh:
        for line in fh:
            if "\tPTHR45879" in line:
                acc, sf = line.rstrip("\n").split("\t")
                indexed_members[acc] = sf

    # Load PTHR45879-entries.csv (16 reviewed Swiss-Prot entries)
    entries_csv_rows: dict[str, dict[str, str]] = {}
    with open(ENTRIES_CSV) as fh:
        for r in csv.DictReader(fh):
            entries_csv_rows[r["id"]] = r

    # Map anchor P16220 (AN16) positions to MSA columns
    anchor_live_seq, anchor_sv = load_live_seq(ANCHOR_ACC)
    assert anchor_live_seq is not None and len(anchor_live_seq) == 327
    anchor_pos_to_col, _ = map_msa_columns(msa_by_an[ANCHOR_AN], anchor_live_seq)

    anchor_col_for_pos: dict[int, int] = {}
    for pos, exp_aa, label in KEY_SITES:
        actual = anchor_live_seq[pos - 1]
        assert actual == exp_aa, f"Anchor {ANCHOR_ACC}:{pos} expected {exp_aa}, got {actual}"
        assert pos in anchor_pos_to_col, f"Anchor {ANCHOR_ACC}:{pos} not in MSA match columns"
        anchor_col_for_pos[pos] = anchor_pos_to_col[pos]

    # Build unified member records across:
    #   - 72 tree leaves
    #   - 2 non-tree Swiss-Prot entries in entries.csv (P51984, P51985)
    #   - 3 secondary accessions in panther-members-19.0.tsv (P21934, Q6V963, Q9UMA7)
    records: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    an_by_acc = {acc: an for acc, an in leaves}
    all_ordered_accs = (
        [acc for acc, _ in sorted(leaves, key=lambda x: int(x[1][2:]))]
        + [acc for acc in sorted(entries_csv_rows) if acc not in an_by_acc]
        + [acc for acc in sorted(indexed_members) if acc not in an_by_acc and acc not in entries_csv_rows]
    )

    for acc in all_ordered_accs:
        if acc in seen_accs:
            continue
        seen_accs.add(acc)

        an = an_by_acc.get(acc, "")
        ptn_sf = node_info.get(an, "|") if an else "|"
        leaf_ptn, tree_sf = ptn_sf.split("|")
        sf = tree_sf or entries_csv_rows.get(acc, {}).get("subfamily", "") or indexed_members.get(acc, "")

        org_code, panther_seq = panther_seq_by_acc.get(acc, ("", ""))
        if not org_code and acc in entries_csv_rows:
            org_code = entries_csv_rows[acc]["source_tax_name"]

        primary_acc = SECONDARY_TO_PRIMARY.get(acc, acc)
        live_seq, live_sv = load_live_seq(primary_acc)

        if acc in SECONDARY_TO_PRIMARY:
            status = f"SECONDARY_OF_{primary_acc}"
            eval_seq = live_seq or ""
        elif acc in KNOWN_INACTIVE:
            status = "INACTIVE_UNIPROT"
            eval_seq = panther_seq  # evaluate archived PANTHER sequence for completeness, flag inactive
        elif live_seq is not None:
            status = "ACTIVE"
            eval_seq = live_seq
        else:
            status = "MISSING_SEQ"
            eval_seq = panther_seq

        # Map MSA columns onto eval_seq if in tree
        col_to_eval_pos: dict[int, int] = {}
        msa_seq = msa_by_an.get(an, "") if an else ""
        if msa_seq and eval_seq:
            _, col_to_eval_pos = map_msa_columns(msa_seq, eval_seq)

        site_obs: dict[str, str] = {}
        for pos, exp_aa, label in KEY_SITES:
            col = anchor_col_for_pos[pos]
            if msa_seq:
                ch = msa_seq[col]
                ep = col_to_eval_pos.get(col)
                if ch == "-":
                    site_obs[f"p{pos}_{exp_aa}"] = "-"
                elif ep is not None:
                    site_obs[f"p{pos}_{exp_aa}"] = f"{eval_seq[ep - 1]}{ep}"
                else:
                    site_obs[f"p{pos}_{exp_aa}"] = f"{ch}?"
            else:
                site_obs[f"p{pos}_{exp_aa}"] = "NO_MSA"

        motif_info = find_motif_positions(eval_seq, {}) if eval_seq else {}

        rec = {
            "accession": acc,
            "uniprot_status": status,
            "in_tree": bool(an),
            "tree_an": an,
            "leaf_ptn": leaf_ptn,
            "in_panther_members_tsv": acc in indexed_members,
            "in_entries_csv_swissprot": acc in entries_csv_rows,
            "subfamily": sf,
            "organism": entries_csv_rows.get(acc, {}).get("source_tax_name") or org_code,
            "gene_symbol": entries_csv_rows.get(acc, {}).get("gene", ""),
            "live_len": len(live_seq) if (live_seq and acc not in SECONDARY_TO_PRIMARY) else "",
            "live_sv": live_sv if (live_sv and acc not in SECONDARY_TO_PRIMARY) else "",
            "panther_len": len(panther_seq) if panther_seq else "",
            "len_diff_live_vs_panther": (
                len(live_seq) - len(panther_seq)
                if (live_seq and panther_seq and acc not in SECONDARY_TO_PRIMARY)
                else ""
            ),
            **motif_info,
            **site_obs,
        }
        records.append(rec)

    # Write TSV
    tsv_path = OUT_DIR / "pthr45879_member_survey.tsv"
    fieldnames = list(records[0].keys())
    with open(tsv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        w.writeheader()
        w.writerows(records)

    # Compute subfamily & residue conservation summary across active tree leaves (n=66) and all 72 tree leaves
    tree_records = [r for r in records if r["in_tree"]]
    active_tree_records = [r for r in tree_records if r["uniprot_status"] == "ACTIVE"]

    sf_stats: dict[str, dict[str, object]] = {}
    for sf_id in ["PTHR45879:SF1", "PTHR45879:SF2", "PTHR45879:SF3", "PTHR45879:SF4"]:
        sub_all = [r for r in tree_records if r["subfamily"] == sf_id]
        sub_act = [r for r in active_tree_records if r["subfamily"] == sf_id]
        pre_kid = [int(r["nterm_pre_kid_len"]) for r in sub_act if r.get("nterm_pre_kid_len")]
        live_lens = [int(r["live_len"]) for r in sub_act if r.get("live_len")]
        sf_stats[sf_id] = {
            "tree_leaves_total": len(sub_all),
            "tree_leaves_active": len(sub_act),
            "tree_leaves_inactive": len(sub_all) - len(sub_act),
            "swissprot_entries_csv": sum(
                1 for r in records if r["in_entries_csv_swissprot"] and r["subfamily"] == sf_id
            ),
            "indexed_panther_members_tsv": sum(
                1 for r in records if r["in_panther_members_tsv"] and r["subfamily"] == sf_id
            ),
            "active_len_min_median_max": [
                min(live_lens),
                sorted(live_lens)[len(live_lens) // 2],
                max(live_lens),
            ]
            if live_lens
            else [],
            "pre_kid_len_min_median_max": [
                min(pre_kid),
                sorted(pre_kid)[len(pre_kid) // 2],
                max(pre_kid),
            ]
            if pre_kid
            else [],
            "kid_motif_present_active": sum(1 for r in sub_act if r.get("has_kid_rrpsy")),
            "bzip_motif_present_active": sum(1 for r in sub_act if r.get("has_bzip_nxxaaxxcr")),
        }

    site_conservation: dict[str, dict[str, object]] = {}
    for pos, exp_aa, label in KEY_SITES:
        key = f"p{pos}_{exp_aa}"
        aa_counts_active: Counter[str] = Counter()
        for r in active_tree_records:
            val = str(r[key])
            aa = "-" if val == "-" else val[0]
            aa_counts_active[aa] += 1
        site_conservation[f"P16220_{exp_aa}{pos}_{label}"] = {
            "msa_col_1based": anchor_col_for_pos[pos] + 1,
            "active_tree_aa_counts": dict(aa_counts_active.most_common()),
        }

    # Extract exact coordinates for the 8 curated target/existing genes
    reviewed_targets = ["P16220", "P15337", "P18846", "P81269", "Q03060", "P27699", "Q9VWW0", "Q9U2I0"]
    target_coords: dict[str, dict[str, str]] = {}
    for r in records:
        if r["accession"] in reviewed_targets:
            target_coords[str(r["accession"])] = {
                "subfamily": str(r["subfamily"]),
                "live_len": str(r["live_len"]),
                "live_sv": str(r["live_sv"]),
                "panther_len": str(r["panther_len"]),
                "kid_motif": str(r["kid_motif"]),
                "bzip_basic_motif": str(r["bzip_basic_motif"]),
                **{f"p{pos}_{exp_aa}": str(r[f"p{pos}_{exp_aa}"]) for pos, exp_aa, _ in KEY_SITES},
            }

    summary = {
        "family": "PANTHER:PTHR45879",
        "family_name": "CYCLIC AMP RESPONSE ELEMENT-BINDING PROTEIN B",
        "anchor_protein": {"accession": ANCHOR_ACC, "length": 327, "sequence_version": anchor_sv, "tree_an": ANCHOR_AN},
        "counts": {
            "total_unique_accessions_surveyed": len(records),
            "tree_leaves_total": len(tree_records),
            "tree_leaves_active_uniprot": len(active_tree_records),
            "tree_leaves_inactive_uniprot": len(tree_records) - len(active_tree_records),
            "panther_members_tsv_rows": len(indexed_members),
            "secondary_accessions_in_members_tsv": sorted(SECONDARY_TO_PRIMARY.keys()),
            "inactive_uniprot_accessions": KNOWN_INACTIVE,
            "entries_csv_swissprot": len(entries_csv_rows),
            "non_tree_swissprot_entries": sorted(
                acc for acc in entries_csv_rows if acc not in an_by_acc
            ),
        },
        "subfamily_summary": sf_stats,
        "key_site_conservation_active_66_leaves": site_conservation,
        "reviewed_gene_coordinates": target_coords,
    }

    json_path = OUT_DIR / "survey_summary.json"
    json_path.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
