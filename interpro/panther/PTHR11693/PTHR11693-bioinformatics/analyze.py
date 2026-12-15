#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR11693.

Inputs (strictly sequence/tree/InterPro member lists; ZERO GOA or PAINT files read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 family tree, MSA, native sequences)
  - interpro/panther/PTHR11693/PTHR11693-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (native ungapped UniProtKB sequences for non-tree reviewed entries)

Outputs:
  - interpro/panther/PTHR11693/PTHR11693-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue positions and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive coordinates; zero '-' gap characters).
"""

from __future__ import annotations

import csv
import re
import statistics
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

FAMILY = "PTHR11693"
HUMAN_ANCHOR = "P36542"  # Human ATP5F1C (298 aa, SV=1)
ARATH_ANCHOR = "Q01908"  # Arabidopsis ATPC1 (373 aa, SV=1)
ECOLI_ANCHOR = "P0ABA6"  # E. coli atpG (287 aa, SV=1)

# Conserved rotor-shaft & Rossmann-core positions on human ATP5F1C (P36542, SV=1):
#   N-helix DELSEED collar: Asn40, Gln42, Lys43, Thr45 (NIQKITK, 40-46)
#   Rossmann-like alpha/beta core: Asp99, Arg100, Gly101, Cys103, Gly104 (DRGLCG, 99-104)
#   Globular foot loop: Lys188, Phe189 (NKFRSVISYK, 187-196)
#   CD-loop boundary anchors: Thr198 (before plastid CD-loop insertion), Asp220 (after insertion)
#   C-helix catch-loop & central bearing: Arg277, Arg279, Gln280, Glu286, Gly293 (NRTRQAVITKELIEIISGA, 276-294)
HUMAN_SITES = {
    "n_k43": 43,
    "n_t45": 45,
    "ross_d99": 99,
    "ross_r100": 100,
    "ross_g101": 101,
    "ross_c103": 103,
    "ross_g104": 104,
    "foot_k188": 188,
    "foot_f189": 189,
    "cd_left": 198,
    "cd_right": 220,
    "c_r277": 277,
    "c_r279": 279,
    "c_q280": 280,
    "c_e286": 286,
    "c_g293": 293,
}

# E. coli atpG (P0ABA6, SV=1) Fo c-ring / epsilon cross-linking foot loop:
#   Tyr206 (mature gamma-Tyr205) and Tyr208 (mature gamma-Tyr207) in SWDYLYEP (203-210)
ECOLI_SITES = {
    "ec_m1": 1,
    "ec_y206": 206,
    "ec_y208": 208,
}

CD_DITHIOL_RE = re.compile(r"C.{5}C")


def map_native_seq_dict(raw_seqs: dict[str, str], tree) -> dict[str, str]:
    """Index native ungapped sequences from PANTHER19.0.sqlite by AN id and accession."""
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


def fallback_ungapped_needleman(
    anchor_seq: str, target_seq: str, anchor_sites: dict[str, int]
) -> dict[str, int]:
    """Global DP alignment on native ungapped sequences for non-tree Swiss-Prot entries."""
    m, n = len(anchor_seq), len(target_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    bt = [[0] * (n + 1) for _ in range(m + 1)]  # 1=diag, 2=up, 3=left
    for i in range(1, m + 1):
        dp[i][0] = -2 * i
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = -2 * j
        bt[0][j] = 3
    sim_pairs = (
        {"Y", "F"},
        {"K", "R"},
        {"D", "E"},
        {"I", "L"},
        {"I", "V"},
        {"L", "V"},
        {"S", "T"},
    )
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        row_prev = dp[i - 1]
        row_cur = dp[i]
        bt_cur = bt[i]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            sub = 3 if ai == bj else (1 if {ai, bj} in sim_pairs else -1)
            s_diag = row_prev[j - 1] + sub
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
    return {name: pos_map.get(apos, 0) for name, apos in anchor_sites.items()}


def nterm_targeting_metrics(
    seq: str, mature_start_pos: int
) -> tuple[int, float, float]:
    """Compute presequence length before bacterial Met1 column, net charge, and Ser+Thr fraction."""
    ext_len = max(0, mature_start_pos - 1) if mature_start_pos > 0 else 0
    window = seq[: min(len(seq), max(ext_len, 45))]
    if not window:
        return (ext_len, 0.0, 0.0)
    pos_chg = sum(1 for ch in window if ch in ("R", "K"))
    neg_chg = sum(1 for ch in window if ch in ("D", "E"))
    st_frac = sum(1 for ch in window if ch in ("S", "T")) / len(window)
    return (ext_len, float(pos_chg - neg_chg), round(st_frac, 3))


def inspect_cd_loop(
    seq: str, left_pos: int, right_pos: int
) -> tuple[int, bool, str, str]:
    """Inspect native ungapped segment between CD-loop boundary positions for C.{5}C dithiol."""
    if left_pos <= 0 or right_pos <= 0 or right_pos <= left_pos:
        return (0, False, "", "")
    seg = seq[left_pos : right_pos - 1]
    m = CD_DITHIOL_RE.search(seg)
    if not m:
        return (len(seg), False, "", "")
    motif = m.group(0)  # 7-aa CxxxxxC
    # Extract 9-aa context (e.g. EICDINGTC in ATPC1 vs ESCDVKGEC in ATPC2)
    start_idx = left_pos + m.start() - 2
    end_idx = left_pos + m.end()
    nine_mer = seq[max(0, start_idx) : min(len(seq), end_idx)]
    penult = motif[
        -2
    ]  # residue immediately preceding second Cys (T in ATPC1, E in ATPC2)
    return (len(seg), True, nine_mer, penult)


def classify_clade(an: str, sf: str, clade_sets: dict[str, set[str]]) -> str:
    """Assign phylogenetic clade partition inside PTHR11693."""
    if an in clade_sets["sf28_myb"]:
        return "SF28_Embryophyta_Myb_GON4L"
    if an in clade_sets["sf32_retro"]:
        return "SF32_Homininae_retrocopy"
    if an in clade_sets["eubac_sf22"]:
        return "SF22_Eubacteria_atpG"
    if an in clade_sets["archaea_sf22"]:
        return "SF22_Methanosarcina_HGT"
    if an in clade_sets["unikont_mito"]:
        return f"{sf.split(':')[-1]}_Unikont_mito"
    if an in clade_sets["trypano_mito"]:
        return "SF22_Trypanosomatidae_mito"
    if an in clade_sets["bikont_mito"]:
        return f"{sf.split(':')[-1]}_Bikont_mito"
    if an in clade_sets["cyano_sf41"]:
        return "SF41_Cyanobacteria_atpG"
    if an in clade_sets["plastid_clade"]:
        return f"{sf.split(':')[-1]}_Plastid_CF1"
    return f"{sf.split(':')[-1]}_other"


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

    # Key internal PANTHER 19.0 clade leaf sets
    clade_nodes = {
        "eubac_sf22": "PTN008524255",  # Eubacteria plasma-membrane atpG (34 leaves)
        "archaea_sf22": "PTN000190457",  # Methanosarcina acetivorans Q8TN60 (1 leaf)
        "unikont_mito": "PTN000190383",  # Unikonts mitochondrial clade (57 leaves incl. SF31, SF32)
        "sf32_retro": "PTN004290549",  # Homininae SF32 retrocopy pair (2 leaves)
        "trypano_mito": "PTN000914686",  # Trypanosomatidae mitochondrial gamma (2 leaves)
        "bikont_mito": "PTN008327502",  # Bikont mitochondrial gamma (80 leaves: SF22, SF39, SF44)
        "plastid_clade": "PTN008327485",  # Plastid + Cyanobacteria + SF28 clade (125 leaves)
        "cyano_sf41": "PTN002269587",  # Cyanobacteria inside SF41 (2 leaves: P17253, Q7NDC0)
        "sf28_myb": "PTN008524238",  # Spurious Embryophyta Myb/GON4L nuclear clade (43 leaves)
    }
    clade_sets = {
        k: set(tree.leaves_below(tree.an_of[ptn])) for k, ptn in clade_nodes.items()
    }

    an_h = tree.find_leaf(f"UniProtKB:{HUMAN_ANCHOR}")
    an_e = tree.find_leaf(f"UniProtKB:{ECOLI_ANCHOR}")
    an_a = tree.find_leaf(f"UniProtKB:{ARATH_ANCHOR}")
    assert an_h and an_e and an_a

    seq_h = native_by_an[an_h]
    seq_e = native_by_an[an_e]
    seq_a = native_by_an[an_a]
    emb_h = embed_row(msa[an_h], seq_h)
    emb_e = embed_row(msa[an_e], seq_e)
    assert emb_h is not None and emb_e is not None

    human_cols = {k: column_of_position(emb_h, pos) for k, pos in HUMAN_SITES.items()}
    ecoli_cols = {k: column_of_position(emb_e, pos) for k, pos in ECOLI_SITES.items()}

    # Load reviewed Swiss-Prot entries from PTHR11693-entries.csv
    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            reviewed_meta[r["id"]] = r

    rows: list[dict[str, object]] = []
    tree_accs: set[str] = set()

    for an in sorted(tree.nodes, key=lambda x: int(x[2:])):
        node = tree.nodes[an]
        if node.event != LEAF:
            continue
        lid = parse_long_id(node.long_id)
        acc = lid.accession or ""
        tree_accs.add(acc)
        sf = f"PANTHER:{tree.subfamily_of.get(an, '')}"
        seq = native_by_an[an]
        msa_row = msa[an]
        emb = embed_row(msa_row, seq)
        assert emb is not None

        aligned_cols = sum(1 for ch in msa_row if ch.isupper())
        h_pos: dict[str, int] = {}
        h_aa: dict[str, str] = {}
        for k, col in human_cols.items():
            tp = emb[col][0] if col is not None else 0
            h_pos[k] = tp
            h_aa[k] = seq[tp - 1] if tp > 0 else "-"

        e_pos: dict[str, int] = {}
        e_aa: dict[str, str] = {}
        for k, col in ecoli_cols.items():
            tp = emb[col][0] if col is not None else 0
            e_pos[k] = tp
            e_aa[k] = seq[tp - 1] if tp > 0 else "-"

        # Find first aligned residue >= E. coli Met1 column for presequence length
        ec_m1_col = ecoli_cols["ec_m1"]
        mature_start = 0
        if ec_m1_col is not None:
            for c in range(ec_m1_col, len(emb)):
                if emb[c][0] > 0:
                    mature_start = emb[c][0]
                    break
        ext_len, net_chg, st_frac = nterm_targeting_metrics(seq, mature_start)
        cd_len, has_dithiol, dithiol_9mer, dithiol_penult = inspect_cd_loop(
            seq, h_pos["cd_left"], h_pos["cd_right"]
        )

        n_collar_ok = h_aa["n_k43"] in ("K", "R") and h_aa["n_t45"] in ("T", "S")
        rossmann_ok = (
            h_aa["ross_d99"] in ("D", "E")
            and h_aa["ross_r100"] in ("R", "K")
            and h_aa["ross_g101"] == "G"
            and h_aa["ross_g104"] == "G"
        )
        c_catch_ok = (
            h_aa["c_r277"] in ("R", "K")
            and h_aa["c_r279"] in ("R", "K")
            and h_aa["c_q280"] == "Q"
        )
        c_bearing_ok = h_aa["c_e286"] in ("E", "D", "Q") and h_aa["c_g293"] in (
            "G",
            "A",
            "S",
        )

        rows.append(
            {
                "source": "PANTHER19_TREE",
                "an_id": an,
                "accession": acc,
                "organism": lid.organism,
                "subfamily": sf,
                "clade_group": classify_clade(an, sf, clade_sets),
                "length": len(seq),
                "aligned_cols": aligned_cols,
                "nterm_ext": ext_len,
                "nterm_net_charge": int(net_chg),
                "nterm_st_frac": st_frac,
                "n_k43": f"{h_pos['n_k43']}:{h_aa['n_k43']}",
                "n_t45": f"{h_pos['n_t45']}:{h_aa['n_t45']}",
                "n_collar_intact": int(n_collar_ok),
                "ross_motif": "".join(
                    h_aa[k]
                    for k in (
                        "ross_d99",
                        "ross_r100",
                        "ross_g101",
                        "ross_c103",
                        "ross_g104",
                    )
                ),
                "rossmann_intact": int(rossmann_ok),
                "foot_kf": f"{h_aa['foot_k188']}{h_aa['foot_f189']}",
                "ec_y206_y208": f"{e_aa['ec_y206']}{e_aa['ec_y208']}",
                "cd_span_len": cd_len,
                "cd_dithiol": int(has_dithiol),
                "cd_dithiol_9mer": dithiol_9mer,
                "cd_penult_aa": dithiol_penult,
                "c_r277": f"{h_pos['c_r277']}:{h_aa['c_r277']}",
                "c_r279": f"{h_pos['c_r279']}:{h_aa['c_r279']}",
                "c_q280": f"{h_pos['c_q280']}:{h_aa['c_q280']}",
                "c_e286": f"{h_pos['c_e286']}:{h_aa['c_e286']}",
                "c_g293": f"{h_pos['c_g293']}:{h_aa['c_g293']}",
                "c_catch_intact": int(c_catch_ok),
                "c_bearing_intact": int(c_bearing_ok),
            }
        )

    # Also evaluate non-tree reviewed Swiss-Prot entries from PTHR11693-entries.csv
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in tree_accs:
            continue
        seq = seq_cache.get(acc)
        h_pos = fallback_ungapped_needleman(seq_h, seq, HUMAN_SITES)
        e_pos = fallback_ungapped_needleman(seq_e, seq, ECOLI_SITES)
        h_aa = {k: (seq[p - 1] if p > 0 else "-") for k, p in h_pos.items()}
        e_aa = {k: (seq[p - 1] if p > 0 else "-") for k, p in e_pos.items()}
        ext_len, net_chg, st_frac = nterm_targeting_metrics(seq, e_pos["ec_m1"])
        cd_len, has_dithiol, dithiol_9mer, dithiol_penult = inspect_cd_loop(
            seq, h_pos["cd_left"], h_pos["cd_right"]
        )
        n_collar_ok = h_aa["n_k43"] in ("K", "R") and h_aa["n_t45"] in ("T", "S")
        rossmann_ok = (
            h_aa["ross_d99"] in ("D", "E")
            and h_aa["ross_r100"] in ("R", "K")
            and h_aa["ross_g101"] == "G"
            and h_aa["ross_g104"] == "G"
        )
        c_catch_ok = (
            h_aa["c_r277"] in ("R", "K")
            and h_aa["c_r279"] in ("R", "K")
            and h_aa["c_q280"] == "Q"
        )
        c_bearing_ok = h_aa["c_e286"] in ("E", "D", "Q") and h_aa["c_g293"] in (
            "G",
            "A",
            "S",
        )
        sf = (
            f"PANTHER:{meta['subfamily']}"
            if meta.get("subfamily")
            else "PANTHER:UNASSIGNED"
        )
        tax_lineage = meta.get("full_tax_name", "")
        domain = (
            "Bacteria"
            if "Bacteria" in tax_lineage or "obacter" in tax_lineage
            else "SwissProt_non_tree"
        )
        rows.append(
            {
                "source": "ENTRIES_CSV_ONLY",
                "an_id": "",
                "accession": acc,
                "organism": meta.get("source_tax_name", "")[:32],
                "subfamily": sf,
                "clade_group": f"{sf.split(':')[-1]}_{domain}",
                "length": len(seq),
                "aligned_cols": 0,
                "nterm_ext": ext_len,
                "nterm_net_charge": int(net_chg),
                "nterm_st_frac": st_frac,
                "n_k43": f"{h_pos['n_k43']}:{h_aa['n_k43']}",
                "n_t45": f"{h_pos['n_t45']}:{h_aa['n_t45']}",
                "n_collar_intact": int(n_collar_ok),
                "ross_motif": "".join(
                    h_aa[k]
                    for k in (
                        "ross_d99",
                        "ross_r100",
                        "ross_g101",
                        "ross_c103",
                        "ross_g104",
                    )
                ),
                "rossmann_intact": int(rossmann_ok),
                "foot_kf": f"{h_aa['foot_k188']}{h_aa['foot_f189']}",
                "ec_y206_y208": f"{e_aa['ec_y206']}{e_aa['ec_y208']}",
                "cd_span_len": cd_len,
                "cd_dithiol": int(has_dithiol),
                "cd_dithiol_9mer": dithiol_9mer,
                "cd_penult_aa": dithiol_penult,
                "c_r277": f"{h_pos['c_r277']}:{h_aa['c_r277']}",
                "c_r279": f"{h_pos['c_r279']}:{h_aa['c_r279']}",
                "c_q280": f"{h_pos['c_q280']}:{h_aa['c_q280']}",
                "c_e286": f"{h_pos['c_e286']}:{h_aa['c_e286']}",
                "c_g293": f"{h_pos['c_g293']}:{h_aa['c_g293']}",
                "c_catch_intact": int(c_catch_ok),
                "c_bearing_intact": int(c_bearing_ok),
            }
        )

    survey_path = out_dir / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with survey_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    tree_rows = [r for r in rows if r["source"] == "PANTHER19_TREE"]
    csv_only_rows = [r for r in rows if r["source"] == "ENTRIES_CSV_ONLY"]
    print(
        f"Wrote {len(rows)} rows to {survey_path.name} "
        f"({len(tree_rows)} PANTHER 19.0 tree leaves + {len(csv_only_rows)} non-tree Swiss-Prot entries)."
    )
    print(
        f"ARATH ATPC1 ({ARATH_ANCHOR}) length={len(seq_a)}, EICDINGTC at {seq_a.index('EICDINGTC') + 1}..{seq_a.index('EICDINGTC') + 9}"
    )

    print("\n=== BY PANTHER 19.0 SUBFAMILY (299 TREE LEAVES) ===")
    by_sf: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_sf[str(r["subfamily"])].append(r)
    for sf in sorted(by_sf):
        grp = by_sf[sf]
        lens = [int(r["length"]) for r in grp]
        acols = [int(r["aligned_cols"]) for r in grp]
        exts = [int(r["nterm_ext"]) for r in grp]
        ncol = sum(int(r["n_collar_intact"]) for r in grp)
        ross = sum(int(r["rossmann_intact"]) for r in grp)
        ccatch = sum(int(r["c_catch_intact"]) for r in grp)
        cbear = sum(int(r["c_bearing_intact"]) for r in grp)
        dith = sum(int(r["cd_dithiol"]) for r in grp)
        penults = Counter(str(r["cd_penult_aa"]) for r in grp if int(r["cd_dithiol"]))
        print(
            f"{sf:22s} n={len(grp):3d} | len={min(lens)}-{max(lens)} (med {int(statistics.median(lens))}) "
            f"| msa_cols={min(acols)}-{max(acols)} | nterm_ext={min(exts)}-{max(exts)} (med {int(statistics.median(exts))}) "
            f"| collar={ncol}/{len(grp)} | rossmann={ross}/{len(grp)} "
            f"| catch={ccatch}/{len(grp)} | bearing={cbear}/{len(grp)} "
            f"| dithiol={dith}/{len(grp)} {dict(penults)}"
        )

    print("\n=== BY PHYLOGENETIC CLADE PARTITION (299 TREE LEAVES) ===")
    by_clade: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_clade[str(r["clade_group"])].append(r)
    for cg in sorted(by_clade):
        grp = by_clade[cg]
        lens = [int(r["length"]) for r in grp]
        exts = [int(r["nterm_ext"]) for r in grp]
        chgs = [int(r["nterm_net_charge"]) for r in grp]
        sts = [float(r["nterm_st_frac"]) for r in grp]
        ncol = sum(int(r["n_collar_intact"]) for r in grp)
        ross = sum(int(r["rossmann_intact"]) for r in grp)
        ccatch = sum(int(r["c_catch_intact"]) for r in grp)
        cbear = sum(int(r["c_bearing_intact"]) for r in grp)
        dith = sum(int(r["cd_dithiol"]) for r in grp)
        print(
            f"{cg:30s} n={len(grp):3d} | len_med={int(statistics.median(lens)):4d} "
            f"| ext_med={int(statistics.median(exts)):2d} | chg_med={statistics.median(chgs):+4.1f} "
            f"| ST_med={statistics.median(sts):.3f} | collar={ncol}/{len(grp)} | ross={ross}/{len(grp)} "
            f"| catch={ccatch}/{len(grp)} | bear={cbear}/{len(grp)} | dithiol={dith}/{len(grp)}"
        )

    print("\n=== NON-TREE SWISS-PROT ENTRIES SUMMARY ===")
    if csv_only_rows:
        ncol = sum(int(r["n_collar_intact"]) for r in csv_only_rows)
        ross = sum(int(r["rossmann_intact"]) for r in csv_only_rows)
        ccatch = sum(int(r["c_catch_intact"]) for r in csv_only_rows)
        cbear = sum(int(r["c_bearing_intact"]) for r in csv_only_rows)
        dith = sum(int(r["cd_dithiol"]) for r in csv_only_rows)
        sfs = Counter(str(r["subfamily"]) for r in csv_only_rows)
        print(
            f"n={len(csv_only_rows)} | subfamilies={dict(sfs)} | collar={ncol}/{len(csv_only_rows)} "
            f"| rossmann={ross}/{len(csv_only_rows)} | catch={ccatch}/{len(csv_only_rows)} "
            f"| bearing={cbear}/{len(csv_only_rows)} | dithiol={dith}/{len(csv_only_rows)}"
        )


if __name__ == "__main__":
    main()
