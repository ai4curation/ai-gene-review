#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR13822.

Inputs (strictly sequence/tree/InterPro member lists; ZERO GOA or PAINT labels read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 family tree, MSA, full native sequences)
  - interpro/panther/PTHR13822/PTHR13822-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (native ungapped UniProtKB sequences for non-tree Swiss-Prot entries)

Outputs:
  - interpro/panther/PTHR13822/PTHR13822-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue positions and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive coordinates; zero '-' gap characters).
"""

from __future__ import annotations

import csv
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

FAMILY = "PTHR13822"
HUMAN_ANCHOR = "P30049"  # Human mitochondrial ATP5F1D (168 aa, SV=2)
ECOLI_ANCHOR = "P0A6E6"  # E. coli bacterial F1 epsilon atpC (139 aa, SV=2)

# Functional positions on human ATP5F1D (UniProtKB:P30049, SV=2, 168 aa):
#   beta1_start = 38 (Met38, start of mature N-terminal beta-sandwich domain; transit peptide is 1..22)
#   cring_his   = 73 (His73 in 72-AHVPT-76 Fo/CFo c-ring intercalation loop; aligns to P09468:His37, P0A6E6:His39)
#   cring_pro   = 75 (Pro75 turn proline in Fo/CFo c-ring coupling loop; aligns to P09468:Pro39, P0A6E6:Pro41)
#   mc5dn5_pro  = 82 (Pro82 beta-sandwich core; pathogenic p.Pro82Leu in PMID:29478781; aligns to P0A6E6:Pro48)
#   mc5dn5_val  = 106 (Val106 beta-sandwich hydrophobic core; pathogenic p.Val106Gly in PMID:29478781; aligns to P0A6E6:Val72)
#   ctd_end     = 165 (Lys165 near C-terminus of alpha2 hairpin helix; aligns to P0A6E6:Arg130)
HUMAN_SITES = {
    "beta1_start": 38,
    "cring_his": 73,
    "cring_pro": 75,
    "mc5dn5_pro": 82,
    "mc5dn5_val": 106,
    "ctd_end": 165,
}

# Functional positions on E. coli atpC (UniProtKB:P0A6E6, SV=2, 139 aa; mature numbering in PMID:17581881 is -1):
#   atp_l90  = 90 (Leu90, position 1 of bacterial [ILM]DXXRA ATP-sensor motif; Ile88 in Bacillus PS3 P07678)
#   atp_d91  = 91 (Asp91, mature Asp90; backbone H-bonds adenine N6/N1 in bacterial ATP sensor)
#   atp_r94  = 94 (Arg94, mature Arg93; guanidinium pi-stacks adenine & H-bonds ribose/gamma-phosphate)
#   atp_a95  = 95 (Ala95, mature Ala94; adenine pocket floor of [ILM]DXXRA motif)
#   atp_r100 = 100 (Arg100, mature Arg99; accessory triphosphate-coordinating basic residue)
ECOLI_SITES = {
    "atp_l90": 90,
    "atp_d91": 91,
    "atp_r94": 94,
    "atp_a95": 95,
    "atp_r100": 100,
}

SIMILAR_PAIRS = (
    {"Y", "F"},
    {"K", "R"},
    {"D", "E"},
    {"I", "L"},
    {"I", "V"},
    {"L", "V"},
    {"S", "T"},
)


def map_native_seq_dict(raw_seqs: dict[str, str], tree) -> dict[str, str]:
    """Index native ungapped sequences from PANTHER19.0.sqlite by AN id."""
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


def msa_site_map(
    anchor_seq: str,
    target_seq: str,
    msa_anchor: str | None,
    msa_target: str | None,
    sites: dict[str, int],
) -> dict[str, int]:
    """Map anchor 1-based positions to target 1-based positions via PANTHER MSA + embed_row."""
    if msa_anchor is None or msa_target is None:
        return {}
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return {}
    out: dict[str, int] = {}
    for name, apos in sites.items():
        col = column_of_position(emb_a, apos)
        out[name] = emb_t[col][0] if col is not None else 0
    return out


def semiglobal_site_map(
    anchor_seq: str, target_seq: str, sites: dict[str, int]
) -> dict[str, int]:
    """Semi-global DP alignment (free leading/trailing overhang gaps) on native ungapped sequences."""
    m, n = len(anchor_seq), len(target_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    bt = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        dp[i][0] = 0
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = 0
        bt[0][j] = 3
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        row_prev = dp[i - 1]
        row_cur = dp[i]
        bt_cur = bt[i]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            sub = 4 if ai == bj else (1 if {ai, bj} in SIMILAR_PAIRS else -2)
            gap_pen = 0 if (i == m or j == n) else -3
            s_diag = row_prev[j - 1] + sub
            s_up = row_prev[j] + (0 if j == n else -3)
            s_left = row_cur[j - 1] + (0 if i == m else gap_pen)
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
    return {name: pos_map.get(apos, 0) for name, apos in sites.items()}


def nterm_net_charge(seq: str, limit: int) -> tuple[int, int, int]:
    """Return (basic_KR, acidic_DE, net_KR_minus_DE) over N-terminal prefix."""
    prefix = seq[: max(0, min(len(seq), limit))]
    kr = sum(1 for aa in prefix if aa in {"K", "R"})
    de = sum(1 for aa in prefix if aa in {"D", "E"})
    return kr, de, kr - de


def residue_at(seq: str, pos: int) -> str:
    """Return 1-based amino acid or '-' when unmapped."""
    return seq[pos - 1] if 1 <= pos <= len(seq) else "-"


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
    h_map: dict[str, int],
    e_map: dict[str, int],
) -> dict[str, object]:
    """Compute ungapped sequence features for one PTHR13822 protein."""
    beta1_pos = h_map.get("beta1_start", 0)
    nterm_ext = max(0, beta1_pos - 1) if beta1_pos > 0 else 0
    kr_n25, de_n25, net_n25 = nterm_net_charge(
        seq, min(25, nterm_ext if nterm_ext >= 12 else 25)
    )
    has_mito_preseq = nterm_ext >= 14 and kr_n25 >= 2 and de_n25 <= 2 and net_n25 >= 2

    h73_pos = h_map.get("cring_his", 0)
    p75_pos = h_map.get("cring_pro", 0)
    p82_pos = h_map.get("mc5dn5_pro", 0)
    v106_pos = h_map.get("mc5dn5_val", 0)
    ctd_pos = h_map.get("ctd_end", 0)

    h73_aa = residue_at(seq, h73_pos)
    p75_aa = residue_at(seq, p75_pos)
    p82_aa = residue_at(seq, p82_pos)
    v106_aa = residue_at(seq, v106_pos)

    cring_pentapeptide = (
        seq[h73_pos - 2 : h73_pos + 3] if 2 <= h73_pos <= len(seq) - 3 else ""
    )

    l90_pos = e_map.get("atp_l90", 0)
    d91_pos = e_map.get("atp_d91", 0)
    r94_pos = e_map.get("atp_r94", 0)
    a95_pos = e_map.get("atp_a95", 0)
    r100_pos = e_map.get("atp_r100", 0)

    l90_aa = residue_at(seq, l90_pos)
    d91_aa = residue_at(seq, d91_pos)
    r94_aa = residue_at(seq, r94_pos)
    a95_aa = residue_at(seq, a95_pos)
    r100_aa = residue_at(seq, r100_pos)

    atp_hexapeptide = (
        seq[d91_pos - 2 : d91_pos + 4] if 2 <= d91_pos <= len(seq) - 4 else ""
    )
    has_atp_sensor_motif = (
        l90_aa in {"I", "L", "V", "M"}
        and d91_aa == "D"
        and r94_aa == "R"
        and a95_aa in {"A", "I", "V", "S"}
    )
    has_ctd_hairpin = (
        ctd_pos > 0 and (len(seq) - (d91_pos if d91_pos > 0 else beta1_pos + 80)) >= 28
    )

    return {
        "dataset": dataset,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "organism": organism,
        "gene_id": gene_id,
        "subfamily": subfamily,
        "clade_group": clade_group,
        "is_reviewed": is_reviewed,
        "length": len(seq),
        "beta1_pos": beta1_pos,
        "nterm_ext_len": nterm_ext,
        "nterm25_kr": kr_n25,
        "nterm25_de": de_n25,
        "nterm25_net": net_n25,
        "has_mito_preseq": has_mito_preseq,
        "cring_his_pos": h73_pos,
        "cring_his_aa": h73_aa,
        "cring_pro_pos": p75_pos,
        "cring_pro_aa": p75_aa,
        "cring_motif": cring_pentapeptide,
        "mc5dn5_pro82_pos": p82_pos,
        "mc5dn5_pro82_aa": p82_aa,
        "mc5dn5_val106_pos": v106_pos,
        "mc5dn5_val106_aa": v106_aa,
        "atp_l90_pos": l90_pos,
        "atp_l90_aa": l90_aa,
        "atp_d91_pos": d91_pos,
        "atp_d91_aa": d91_aa,
        "atp_r94_pos": r94_pos,
        "atp_r94_aa": r94_aa,
        "atp_a95_pos": a95_pos,
        "atp_a95_aa": a95_aa,
        "atp_r100_pos": r100_pos,
        "atp_r100_aa": r100_aa,
        "atp_hexapeptide": atp_hexapeptide,
        "has_atp_sensor_motif": has_atp_sensor_motif,
        "has_ctd_hairpin": has_ctd_hairpin,
    }


def classify_non_tree_entry(meta: dict[str, str]) -> str:
    """Classify non-tree reviewed Swiss-Prot entries from entry name/gene/subfamily."""
    sf = meta.get("subfamily", "")
    name_l = meta.get("name", "").lower()
    if sf == "PTHR13822:SF7":
        return "Euk_Mito_Delta_SF7"
    if sf == "PTHR13822:SF22":
        return "Plant_Mito_DeltaPrime"
    if (
        "chloroplastic" in name_l
        or "plastid" in name_l
        or "cyanelle" in name_l
        or meta.get("gene") == "atpE"
    ):
        return "Plastid_CF1_Epsilon_SF10"
    return "Prokaryotic_F1_Epsilon_SF10"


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

    # Clade sets in PANTHER 19.0 tree (245 leaves total)
    euk_mito_leaves = set(
        tree.leaves_below(tree.an_of["PTN000352457"])
    )  # 147 Eukaryota leaves
    eubact_leaves = set(
        tree.leaves_below(tree.an_of["PTN000352521"])
    )  # 29 Eubacteria leaves
    endo_ht_leaves = set(
        tree.leaves_below(tree.an_of["PTN009013543"])
    )  # 68 plastid/cyanobacterial/protist branch

    human_an = tree.find_leaf(f"UniProtKB:{HUMAN_ANCHOR}")
    ecoli_an = tree.find_leaf(f"UniProtKB:{ECOLI_ANCHOR}")
    plastid_an = tree.find_leaf("UniProtKB:P09468")
    assert human_an is not None and ecoli_an is not None and plastid_an is not None
    human_seq = native_by_an[human_an]
    ecoli_seq = native_by_an[ecoli_an]
    plastid_seq = native_by_an[plastid_an]
    human_msa = msa[human_an]
    ecoli_msa = msa[ecoli_an]
    plastid_msa = msa[plastid_an]

    # Project HUMAN_SITES and ECOLI_SITES onto plastid P09468 and bacterial P0A6E6 via PANTHER MSA
    human_in_ecoli = msa_site_map(
        human_seq, ecoli_seq, human_msa, ecoli_msa, HUMAN_SITES
    )
    human_in_plastid = msa_site_map(
        human_seq, plastid_seq, human_msa, plastid_msa, HUMAN_SITES
    )
    ecoli_in_plastid = msa_site_map(
        ecoli_seq, plastid_seq, ecoli_msa, plastid_msa, ECOLI_SITES
    )

    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            reviewed_meta[r["id"]] = r

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    # 1. All 245 PANTHER 19.0 tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        seq = native_by_an.get(an) or seq_cache.get(f"UniProtKB:{acc}")
        assert "-" not in seq, f"Gap character found in native sequence of {acc}"
        sf = tree.subfamily_of.get(an, "")

        if an in euk_mito_leaves:
            clade_group = (
                "Euk_Mito_Delta_SF7"
                if sf == "PTHR13822:SF7"
                else "Plant_Mito_DeltaPrime"
            )
        elif an in eubact_leaves:
            clade_group = "Eubacteria_F1_Epsilon_SF10"
        elif an in endo_ht_leaves:
            if lid.organism in {"SYNY3", "GLOVI", "LEPIN"}:
                clade_group = "EndoBranch_Bacterial_SF10"
            elif lid.organism == "PARTE":
                clade_group = "Ciliate_Divergent_SF10"
            else:
                clade_group = "Plastid_CF1_Epsilon_SF10"
        else:
            clade_group = "Archaea_HGT_F1_Epsilon_SF10"

        h_map = msa_site_map(human_seq, seq, human_msa, msa.get(an), HUMAN_SITES)
        if not h_map:
            h_map = semiglobal_site_map(human_seq, seq, HUMAN_SITES)
        e_map = msa_site_map(ecoli_seq, seq, ecoli_msa, msa.get(an), ECOLI_SITES)
        if not e_map:
            e_map = semiglobal_site_map(ecoli_seq, seq, ECOLI_SITES)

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
                h_map=h_map,
                e_map=e_map,
            )
        )

    # 2. Remaining reviewed Swiss-Prot entries in PTHR13822-entries.csv outside the 245-leaf tree
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        seq = seq_cache.get(f"UniProtKB:{acc}")
        assert "-" not in seq, f"Gap character found in native sequence of {acc}"
        cg = classify_non_tree_entry(meta)
        if cg == "Plastid_CF1_Epsilon_SF10":
            h_map = semiglobal_site_map(plastid_seq, seq, human_in_plastid)
            e_map = semiglobal_site_map(plastid_seq, seq, ecoli_in_plastid)
        elif cg == "Prokaryotic_F1_Epsilon_SF10":
            h_map = semiglobal_site_map(ecoli_seq, seq, human_in_ecoli)
            e_map = semiglobal_site_map(ecoli_seq, seq, ECOLI_SITES)
        else:
            h_map = semiglobal_site_map(human_seq, seq, HUMAN_SITES)
            e_map = semiglobal_site_map(ecoli_seq, seq, ECOLI_SITES)
        rows_out.append(
            score_protein(
                dataset="swissprot_non_tree",
                leaf_ptn="",
                accession=acc,
                organism=meta.get("source_tax_name", ""),
                gene_id=meta.get("gene", ""),
                subfamily=meta.get("subfamily", ""),
                clade_group=cg,
                is_reviewed=True,
                seq=seq,
                h_map=h_map,
                e_map=e_map,
            )
        )

    survey_path = out_dir / "survey.tsv"
    fieldnames = list(rows_out[0].keys())
    with survey_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Print reproducible summary statistics
    tree_rows = [r for r in rows_out if r["dataset"] == "panther19_tree_leaf"]
    sp_non_tree = [r for r in rows_out if r["dataset"] == "swissprot_non_tree"]
    print(
        f"Total surveyed proteins: {len(rows_out)} (tree={len(tree_rows)}, swissprot_non_tree={len(sp_non_tree)})"
    )

    print("\n--- Tree Leaves by Clade Group (n=245) ---")
    by_clade: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_clade[str(r["clade_group"])].append(r)
    for cg, grp in sorted(by_clade.items(), key=lambda kv: -len(kv[1])):
        n = len(grp)
        lens = sorted(int(r["length"]) for r in grp)
        exts = sorted(int(r["nterm_ext_len"]) for r in grp)
        his_ok = sum(1 for r in grp if r["cring_his_aa"] == "H")
        pro82_ok = sum(1 for r in grp if r["mc5dn5_pro82_aa"] == "P")
        v106_aliph = sum(
            1 for r in grp if r["mc5dn5_val106_aa"] in {"V", "I", "L", "M", "F"}
        )
        atp_ok = sum(1 for r in grp if r["has_atp_sensor_motif"])
        ctd_ok = sum(1 for r in grp if r["has_ctd_hairpin"])
        pre_ok = sum(1 for r in grp if r["has_mito_preseq"])
        print(
            f"{cg:28s} | n={n:3d} | med_len={lens[n // 2]:3d} ({lens[0]}-{lens[-1]}) "
            f"| med_ext={exts[n // 2]:2d} | mito_pre={pre_ok:3d}/{n:3d} "
            f"| His73={his_ok:3d}/{n:3d} | Pro82={pro82_ok:3d}/{n:3d} | Aliph106={v106_aliph:3d}/{n:3d} "
            f"| CTD={ctd_ok:3d}/{n:3d} | ATP_motif={atp_ok:3d}/{n:3d}"
        )

    print("\n--- Tree Leaves by PANTHER Subfamily (n=245) ---")
    by_sf: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_sf[str(r["subfamily"])].append(r)
    for sf, grp in sorted(by_sf.items(), key=lambda kv: -len(kv[1])):
        n = len(grp)
        lens = sorted(int(r["length"]) for r in grp)
        exts = sorted(int(r["nterm_ext_len"]) for r in grp)
        his_ok = sum(1 for r in grp if r["cring_his_aa"] == "H")
        ctd_ok = sum(1 for r in grp if r["has_ctd_hairpin"])
        atp_ok = sum(1 for r in grp if r["has_atp_sensor_motif"])
        print(
            f"{sf:16s} | n={n:3d} | med_len={lens[n // 2]:3d} ({lens[0]}-{lens[-1]}) "
            f"| med_ext={exts[n // 2]:2d} | His73={his_ok:3d}/{n:3d} | CTD={ctd_ok:3d}/{n:3d} | ATP_motif={atp_ok:3d}/{n:3d}"
        )

    print("\n--- Reviewed Swiss-Prot Entries (n=736 total across tree + non-tree) ---")
    sp_all = [r for r in rows_out if r["is_reviewed"]]
    by_sp_cg: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in sp_all:
        cg = str(r["clade_group"])
        if cg in {
            "Eubacteria_F1_Epsilon_SF10",
            "EndoBranch_Bacterial_SF10",
            "Archaea_HGT_F1_Epsilon_SF10",
        }:
            cg = "Prokaryotic_F1_Epsilon_SF10"
        by_sp_cg[cg].append(r)
    for cg, grp in sorted(by_sp_cg.items(), key=lambda kv: -len(kv[1])):
        n = len(grp)
        his_ok = sum(1 for r in grp if r["cring_his_aa"] == "H")
        atp_ok = sum(1 for r in grp if r["has_atp_sensor_motif"])
        r94_dist = Counter(str(r["atp_r94_aa"]) for r in grp).most_common(5)
        print(
            f"{cg:28s} | n={n:3d} | His73={his_ok:3d}/{n:3d} | ATP_motif={atp_ok:3d}/{n:3d} | pos94_top={r94_dist}"
        )

    print("\n--- Reference / Curated Target Proteins ---")
    ref_accs = {
        "P30049",
        "Q9D3D9",
        "Q9W2X6",
        "Q12165",
        "Q96252",
        "P09468",
        "P0A6E6",
        "P37812",
    }
    for r in rows_out:
        if r["accession"] in ref_accs:
            print(
                f"{r['accession']} ({r['organism']} {r['gene_id']}, {r['subfamily']}, len={r['length']}): "
                f"ext={r['nterm_ext_len']}, cring={r['cring_motif']} ({r['cring_his_aa']}{r['cring_his_pos']}/{r['cring_pro_aa']}{r['cring_pro_pos']}), "
                f"Pro82={r['mc5dn5_pro82_aa']}{r['mc5dn5_pro82_pos']}, Val106={r['mc5dn5_val106_aa']}{r['mc5dn5_val106_pos']}, "
                f"atp_hex={r['atp_hexapeptide']} ({r['atp_d91_aa']}{r['atp_d91_pos']}/{r['atp_r94_aa']}{r['atp_r94_pos']}/{r['atp_a95_aa']}{r['atp_a95_pos']}), "
                f"ATP_sensor={r['has_atp_sensor_motif']}"
            )


if __name__ == "__main__":
    main()
