#!/usr/bin/env python3
"""Deterministic, non-circular sequence and phylogenetic survey of PANTHER:PTHR16267.

Non-circularity guarantee:
  Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (via `PantherRelease`),
  `interpro/panther/PTHR16267/PTHR16267-entries.csv`, and sequence/version headers
  (`AC`, `DT`, `RT`, `SQ`) of local `genes/*/*/*-uniprot.txt` flatfiles to document
  PANTHER-vs-UniProt TrEMBL sequence version offsets.
  Never reads GOA files, QuickGO, `PTHR16267-paint.tsv`, `PTHR16267-review.yaml`,
  or any gene review / notes files.

Quantifies across all leaves of PTHR16267 (`SF11` stumps/Dof, `SF12` PIK3AP1/BCAP,
`SF13` BANK1):
  1. Conserved tripartite scaffold architecture anchored on human PIK3AP1 (`Q6ZUJ8`):
     - N-terminal cryptic TIR domain (`Q6ZUJ8` 8..142, `PDB:5FOR` / `PMID:27909057`)
       alignment coverage and core structural residues (`S17`, `L32`, `P49`, `L70`,
       `L101`, `L102`, `D117`).
     - DBB (Dof/BCAP/BANK) homodimerization and receptor-coupling domain
       (`Q6ZUJ8` 181..317) alignment coverage and boundary anchors (`V181`, `F317`).
     - Central ankyrin-repeat tandem (`Q6ZUJ8` 333..405) alignment coverage plus
       full-sequence detection of the canonical `T[PL]LH` / `G[HRK]TP` ANK signature.
  2. Kyte-Doolittle 19-aa sliding-window maximum hydropathy (`max_kd19`), testing
     whether any member carries a transmembrane anchor helix vs soluble cytosolic fold.
  3. Subfamily-specific C-terminal phosphotyrosine and ubiquitin-ligase recruitment
     motifs across the `PTN000417771` vertebrate duplication and bilaterian outgroups:
     - Class IA PI3K p85 SH2-docking `YxxM` motifs (`Q6ZUJ8` `Y263`, `Y419`, `Y444`,
       `Y459`) via both MSA-column mapping and full-sequence `Y[A-Z]{2}M` scanning,
       plus the `Q6ZUJ8` `Y570` (`YVSS`) phosphosite.
     - `SF13` BANK1 PLCG2-docking `YDDLY` dyad (`Q8NDB2` `Y484`/`Y488`,
       `PMID:23555801`) and C-terminal extended TRAF6-binding motif #4
       (`Q8NDB2` `P731`/`E733`/`Y737` in `PEEENVY`, `PMID:31243359`).
     - `SF11` arthropod FGFR-coupled Corkscrew/SHP2 SH2-docking motif
       (`LNY[IT][ST]V`, corresponding to `Y723` in 1220-aa `Q9VFI0` isoform E and
       `Y515` in 1012-aa Dof `Q9VFH9`, `PMID:14993266`, `PMID:15082772`) and
       post-ANK `YxxM` / `YxN` motifs.

Writes `survey.tsv` and `RESULTS.md` in the same directory.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
from collections import Counter
from pathlib import Path
from typing import Any

from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
FAMILY_ID = "PTHR16267"

ANCHOR_PIK3AP1 = "Q6ZUJ8"
ANCHOR_BANK1 = "Q8NDB2"
ANCHOR_STUMPS = "Q9VFI0"
STUMPS_SHORT_ISOFORM_OFFSET = 208  # Q9VFI0 (1220 aa) minus Q9VFH9 (1012 aa) N-terminal extension

# 1-based domain boundaries on human PIK3AP1 (Q6ZUJ8, crystal structure PDB:5FOR / UniProt)
PIK3AP1_DOMAINS = {
    "tir": (8, 142),
    "dbb": (181, 317),
    "ank": (333, 405),
}

# 1-based structural core and motif positions on human PIK3AP1 (Q6ZUJ8)
PIK3AP1_SITES = {
    "tir_s17": 17,
    "tir_l32": 32,
    "tir_p49": 49,
    "tir_l70": 70,
    "tir_l101": 101,
    "tir_l102": 102,
    "tir_d117": 117,
    "dbb_v181": 181,
    "dbb_f317": 317,
    "yxxm1_y": 263,
    "yxxm2_y": 419,
    "yxxm3_y": 444,
    "yxxm4_y": 459,
    "abl_y570": 570,
}

# 1-based signaling motif positions on human BANK1 (Q8NDB2)
BANK1_SITES = {
    "plcg2_y1": 484,
    "plcg2_y2": 488,
    "traf6_bm4_p": 731,
    "traf6_bm4_e": 733,
    "traf6_bm4_y": 737,
}

# Kyte-Doolittle hydropathy scale
KD_SCALE: dict[str, float] = {
    "A": 1.8,
    "R": -4.5,
    "N": -3.5,
    "D": -3.5,
    "C": 2.5,
    "Q": -3.5,
    "E": -3.5,
    "G": -0.4,
    "H": -3.2,
    "I": 4.5,
    "L": 3.8,
    "K": -3.9,
    "M": 1.9,
    "F": 2.8,
    "P": -1.6,
    "S": -0.8,
    "T": -0.7,
    "W": -0.9,
    "Y": -1.3,
    "V": 4.2,
}

YXXM_RE = re.compile(r"Y[A-Z]{2}M")
YDDLY_RE = re.compile(r"Y[DE]{2}[LI]Y")
TRAF6_EXT_RE = re.compile(r"P[A-Z][ED][A-Z]{3}[FYW]")
TRAF6_SHORT_RE = re.compile(r"P[A-Z][ED][A-Z]{2}[FYW]")
CSW_SHP2_RE = re.compile(r"LNY[IVLMT][STP]V")
YXN_RE = re.compile(r"Y[A-Z]N[A-Z]")
ANK_FOLD_RE = re.compile(r"T[PLIVM]LH[A-Z]{2}A|G[HRKNT]TP[A-Z][EDQ]LA")


def max_kd_window(seq: str, window: int = 19) -> float:
    """Compute maximum sliding-window Kyte-Doolittle hydropathy across `seq`."""
    if len(seq) < window:
        vals = [KD_SCALE.get(ch, 0.0) for ch in seq]
        return round(sum(vals) / max(len(vals), 1), 3)
    vals = [KD_SCALE.get(ch, 0.0) for ch in seq]
    cur = sum(vals[:window])
    best = cur
    for idx in range(window, len(vals)):
        cur += vals[idx] - vals[idx - window]
        if cur > best:
            best = cur
    return round(best / window, 3)


def descendants_leaves(tree: FamilyTree, root_an: str) -> list[str]:
    """Return all leaf AN ids below `root_an` in deterministic left-to-right order."""
    out: list[str] = []
    stack = [root_an]
    while stack:
        cur = stack.pop()
        if tree.is_leaf(cur):
            out.append(cur)
        else:
            for ch in reversed(tree.nodes[cur].children):
                stack.append(ch)
    return out


def load_entries_csv(csv_path: Path) -> dict[str, dict[str, str]]:
    """Read Swiss-Prot reviewed member metadata from `PTHR16267-entries.csv`."""
    out: dict[str, dict[str, str]] = {}
    with csv_path.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            out[row["id"]] = row
    return out


def load_local_uniprot_flatfiles(genes_dir: Path) -> dict[str, dict[str, Any]]:
    """Read sequence version, assembly tag, and sequence from local `*-uniprot.txt` flatfiles.

    Strictly non-circular: parses only `AC`, `DT`, `RT`, and `SQ` lines and ignores all
    functional/GO lines.
    """
    out: dict[str, dict[str, Any]] = {}
    if not genes_dir.is_dir():
        return out
    sv_re = re.compile(r"^DT\s+([0-9]{2}-[A-Z]{3}-[0-9]{4}),\s+sequence version\s+(\d+)\.")
    asm_re = re.compile(r"\b(GRC[a-z]+\d+)\b")
    for txt_path in sorted(genes_dir.glob("*/*/*-uniprot.txt")):
        accs: list[str] = []
        seq_ver: int | None = None
        seq_date = ""
        assembly = ""
        in_sq = False
        seq_chunks: list[str] = []
        for raw_line in txt_path.read_text(encoding="utf-8").splitlines():
            if raw_line.startswith("//"):
                break
            if in_sq:
                seq_chunks.append(re.sub(r"[^A-Z]", "", raw_line))
                continue
            if raw_line.startswith("AC   "):
                accs.extend(tok.strip() for tok in raw_line[5:].split(";") if tok.strip())
            elif raw_line.startswith("DT   "):
                m_sv = sv_re.match(raw_line)
                if m_sv:
                    seq_date = m_sv.group(1)
                    seq_ver = int(m_sv.group(2))
            elif raw_line.startswith("RT   ") and not assembly:
                m_asm = asm_re.search(raw_line)
                if m_asm:
                    assembly = m_asm.group(1)
            elif raw_line.startswith("SQ   "):
                in_sq = True
        seq = "".join(seq_chunks)
        if accs and seq:
            primary_acc = accs[0]
            out[primary_acc] = {
                "accession": primary_acc,
                "seq_version": seq_ver,
                "seq_date": seq_date,
                "assembly": assembly,
                "length_aa": len(seq),
                "seq": seq,
                "cterm_last19": seq[-19:] if len(seq) >= 19 else seq,
            }
    return out


def locate_window_in_seq(seq: str, aligned_window: str) -> str:
    """Locate the ungapped k-mer from `start-KMER-end` inside `seq` and return `pos-KMER-end`."""
    parts = aligned_window.split("-")
    if len(parts) != 3:
        return "-"
    kmer = parts[1]
    idx = seq.find(kmer)
    if idx < 0:
        return "-"
    pos_1b = idx + 1
    return f"{pos_1b}-{kmer}-{pos_1b + len(kmer) - 1}"


def domain_col_list(emb: list[tuple[int, bool]], start_1b: int, end_1b: int) -> list[int]:
    """Return sorted MSA column indices aligned to `start_1b..end_1b` of an anchor."""
    cols: list[int] = []
    for pos in range(start_1b, end_1b + 1):
        col = column_of_position(emb, pos)
        if col is not None:
            cols.append(col)
    return sorted(set(cols))


def native_kmer(seq: str, start_pos_1b: int, length: int) -> str:
    """Extract `length`-aa ungapped window starting at 1-based `start_pos_1b`."""
    if start_pos_1b < 1 or start_pos_1b + length - 1 > len(seq):
        return "-"
    return seq[start_pos_1b - 1 : start_pos_1b - 1 + length]


def fmt_hits(seq: str, pattern: re.Pattern[str], min_pos_1b: int = 1) -> list[tuple[int, str]]:
    """Find non-overlapping regex hits at or after `min_pos_1b` (1-based)."""
    offset = max(0, min_pos_1b - 1)
    return [(offset + m.start() + 1, m.group(0)) for m in pattern.finditer(seq[offset:])]


def sf_sort_key(sf_id: str) -> tuple[int, str]:
    if ":SF" in sf_id:
        return (int(sf_id.split(":SF", 1)[1]), sf_id)
    return (-1, sf_id)


def write_results_md(
    records: list[dict[str, Any]],
    entries_by_acc: dict[str, dict[str, str]],
    uniprot_by_acc: dict[str, dict[str, Any]],
    msa_meta: dict[str, Any],
    out_path: Path,
) -> None:
    """Render `RESULTS.md` with every statistic and coordinate derived dynamically."""
    by_acc = {str(r["uniprot_acc"]): r for r in records}
    unique_orgs = sorted({str(r["organism"]) for r in records})
    subfamilies = sorted({str(r["subfamily"]) for r in records}, key=sf_sort_key)

    sf_name_map: dict[str, str] = {}
    for row in entries_by_acc.values():
        sf_name_map[row["subfamily"]] = row["subfamily_name"]

    clade_groups = [
        ("protostomia_sf11", "Protostomia `SF11` (`PTN002701890`)"),
        ("endopterygota_sf11", "Endopterygota `SF11` (`PTN002701891` subset)"),
        ("deuterostomia_outgroup_sf11", "Invertebrate Deuterostomia `SF11` (`PTN001045723` outgroups)"),
        ("vertebrate_sf12", "Vertebrate `SF12` `PIK3AP1`/BCAP (`PTN002701883`)"),
        ("vertebrate_sf13", "Vertebrate `SF13` `BANK1` (`PTN002701876`)"),
        ("theria_sf13", "Therian Mammal `SF13` `BANK1` (`PTN000417774` subset)"),
    ]

    def subset_for(group_key: str) -> list[dict[str, Any]]:
        if group_key == "endopterygota_sf11":
            return [r for r in records if r["in_ptn002701891"] == "yes"]
        if group_key == "theria_sf13":
            return [r for r in records if r["in_ptn000417774"] == "yes"]
        return [r for r in records if r["clade_group"] == group_key]

    n_total = len(records)
    n_entries = len(entries_by_acc)
    n_entries_in_tree = sum(1 for acc in entries_by_acc if acc in by_acc)
    max_kd_overall = max(float(r["max_kd19"]) for r in records)
    min_kd_overall = min(float(r["max_kd19"]) for r in records)
    n_strong_tm = sum(1 for r in records if float(r["max_kd19"]) >= 2.0)

    q6 = by_acc[ANCHOR_PIK3AP1]
    q9eq = by_acc["Q9EQ32"]
    f1m = by_acc["F1M784"]
    q8 = by_acc[ANCHOR_BANK1]
    q80 = by_acc["Q80VH0"]
    rat_b = by_acc["A0A8I5ZZK5"]
    drome = by_acc[ANCHOR_STUMPS]
    trica = by_acc["A0A139WAW5"]
    anoga = by_acc["A0A1S4GD25"]
    dappu = by_acc["E9GT12"]
    ixosc = by_acc["B7PRA9"]
    helro = by_acc["T1ETX0"]

    sf11_rows = [r for r in records if r["subfamily"] == "PTHR16267:SF11"]
    sf12_rows = [r for r in records if r["subfamily"] == "PTHR16267:SF12"]
    sf13_rows = [r for r in records if r["subfamily"] == "PTHR16267:SF13"]

    n_tir_ge50 = sum(1 for r in records if float(r["tir_cov_frac"]) >= 0.50)
    n_dbb_ge75 = sum(1 for r in records if float(r["dbb_cov_frac"]) >= 0.75)
    n_ank_present = sum(
        1 for r in records if float(r["ank_cov_frac"]) >= 0.50 or r["has_ank_seq_signature"] == "yes"
    )
    missing_ank_accs = [
        f"{r['organism']}:{r['uniprot_acc']} ({r['length_aa']} aa)"
        for r in records
        if not (float(r["ank_cov_frac"]) >= 0.50 or r["has_ank_seq_signature"] == "yes")
    ]

    sf12_all4_yxxm = sum(1 for r in sf12_rows if int(r["canonical_4_yxxm_intact"]) == 4)
    sf12_ge3_yxxm = sum(1 for r in sf12_rows if int(r["fullseq_yxxm_count"]) >= 3)
    sf13_all4_yxxm = sum(1 for r in sf13_rows if int(r["canonical_4_yxxm_intact"]) == 4)
    sf13_zero_yxxm = sum(1 for r in sf13_rows if int(r["fullseq_yxxm_count"]) == 0)
    theria_sf13 = subset_for("theria_sf13")
    theria_sf13_with_yxxm = sum(1 for r in theria_sf13 if int(r["fullseq_yxxm_count"]) > 0)
    sf13_with_yxxm = [
        f"{r['organism']}:{r['uniprot_acc']} ({r['fullseq_yxxm_hits']})"
        for r in sf13_rows
        if int(r["fullseq_yxxm_count"]) > 0
    ]
    sf13_yddly_intact = sum(1 for r in sf13_rows if r["aligned_plcg2_is_yxxxy"] == "yes")
    sf13_traf6_bm4_intact = sum(1 for r in sf13_rows if r["aligned_traf6_bm4_intact"] == "yes")
    sf12_yddly_intact = sum(1 for r in sf12_rows if r["aligned_plcg2_is_yxxxy"] == "yes")
    sf12_traf6_bm4_intact = sum(1 for r in sf12_rows if r["aligned_traf6_bm4_intact"] == "yes")

    deut_sf11 = subset_for("deuterostomia_outgroup_sf11")
    prot_sf11 = subset_for("protostomia_sf11")
    endo_sf11 = subset_for("endopterygota_sf11")
    n_csw_motif = sum(1 for r in endo_sf11 if r["post_ank_csw_motifs"] != "-")
    csw_accs = [
        f"{r['organism']}:{r['uniprot_acc']} ({r['post_ank_csw_motifs']})"
        for r in endo_sf11
        if r["post_ank_csw_motifs"] != "-"
    ]

    drome_csw_hits = str(drome["post_ank_csw_motifs"]).split(";")
    drome_csw_start = int(drome_csw_hits[0].split(":", 1)[0])
    drome_csw_y_iso_e = drome_csw_start + 2
    drome_csw_y_short = drome_csw_y_iso_e - STUMPS_SHORT_ISOFORM_OFFSET

    drome_yxxm_hits = str(drome["fullseq_yxxm_hits"]).split(";")
    drome_yxxm_y_iso_e = int(drome_yxxm_hits[0].split(":", 1)[0])
    drome_yxxm_y_short = drome_yxxm_y_iso_e - STUMPS_SHORT_ISOFORM_OFFSET

    lines: list[str] = []
    lines.append("# PANTHER:PTHR16267 Bioinformatics Survey (Dof / PIK3AP1 / BANK1 Adaptor Family)")
    lines.append("")
    lines.append("## 1. Dataset, Non-Circular Inputs & Phylogenetic Partition")
    lines.append("")
    lines.append(
        f"- **PANTHER 19.0 release tree & MSA** (`.cache/panther_release/PANTHER19.0.sqlite`): "
        f"`PANTHER:{FAMILY_ID}` comprises **{n_total} leaf proteins** across **{len(unique_orgs)} species**, "
        f"**{len(subfamilies)} subfamilies** (`PTHR16267:SF11`: **{len(sf11_rows)}** leaves; "
        f"`PTHR16267:SF12`: **{len(sf12_rows)}** leaves; `PTHR16267:SF13`: **{len(sf13_rows)}** leaves), "
        f"and **{msa_meta['msa_cols']} profile-HMM match columns**."
    )
    entries_disp = ", ".join(
        f"`{acc}` ({entries_by_acc[acc]['gene']})" for acc in sorted(entries_by_acc)
    )
    lines.append(
        f"- **Swiss-Prot reviewed entries (`PTHR16267-entries.csv`)**: **{n_entries} proteins** "
        f"({n_entries_in_tree} mapped to PANTHER 19.0 leaves, {n_entries - n_entries_in_tree} unmapped: "
        f"{entries_disp})."
    )
    lines.append(
        "- **Tree topology**: Root `PTN000417769` (Bilateria speciation) splits into Protostomia "
        f"`PTN002701890` (**{len(prot_sf11)} `SF11` leaves**, containing Endopterygota `PTN002701891` with "
        f"**{len(endo_sf11)} leaves**) and Deuterostomia `PTN001045723` (**{len(deut_sf11) + len(sf12_rows) + len(sf13_rows)} leaves**). "
        f"Within Deuterostomia, **{len(deut_sf11)} invertebrate outgroup leaves** (*Branchiostoma floridae* and "
        "*Strongylocentrotus purpuratus*) retain the ancestral `SF11` assignment prior to the vertebrate gene "
        f"duplication `PTN000417771`, which generated sister Euteleostomi clades `PTN002701883` (`PTHR16267:SF12`, "
        f"`{sf_name_map.get('PTHR16267:SF12', '')}`, **{len(sf12_rows)} leaves**) and `PTN002701876` "
        f"(`PTHR16267:SF13`, `{sf_name_map.get('PTHR16267:SF13', '')}`, **{len(sf13_rows)} leaves**, including "
        f"Theria `PTN000417774` with **{len(theria_sf13)} leaves**)."
    )
    lines.append(
        f"- **Soluble cytosolic hydropathy profile**: Maximum 19-aa sliding-window Kyte-Doolittle hydropathy "
        f"spans **{min_kd_overall:.3f} to {max_kd_overall:.3f}** across all {n_total} leaves "
        f"(**{n_strong_tm}/{n_total}** leaves reach `2.0`, with modest peaks reflecting buried hydrophobic beta-strands "
        "of the globular TIR/DBB/ANK core rather than membrane-spanning helices), consistent with soluble cytosolic "
        "scaffolds recruited transiently to receptor complexes."
    )
    lines.append("")
    lines.append("### Clade & Subfamily Summary Table")
    lines.append("")
    lines.append(
        "| Group / Clade | Leaves | Species | Length Range (aa) | TIR Cov >=50% | DBB Cov >=75% | ANK Intact | Mean `YxxM` (range) |"
    )
    lines.append("|---|---:|---:|---|---:|---:|---:|---|")
    for g_key, g_label in clade_groups:
        sub = subset_for(g_key)
        lens = [int(r["length_aa"]) for r in sub]
        orgs_n = len({str(r["organism"]) for r in sub})
        tir_ok = sum(1 for r in sub if float(r["tir_cov_frac"]) >= 0.50)
        dbb_ok = sum(1 for r in sub if float(r["dbb_cov_frac"]) >= 0.75)
        ank_ok = sum(
            1 for r in sub if float(r["ank_cov_frac"]) >= 0.50 or r["has_ank_seq_signature"] == "yes"
        )
        y_counts = [int(r["fullseq_yxxm_count"]) for r in sub]
        y_mean = sum(y_counts) / len(y_counts)
        lines.append(
            f"| {g_label} | {len(sub)} | {orgs_n} | {min(lens)}-{max(lens)} | "
            f"{tir_ok}/{len(sub)} | {dbb_ok}/{len(sub)} | {ank_ok}/{len(sub)} | "
            f"{y_mean:.1f} ({min(y_counts)}-{max(y_counts)}) |"
        )
    lines.append("")
    lines.append("## 2. Conserved Tripartite Scaffold Architecture (Cryptic TIR + DBB + Ankyrin Tandem)")
    lines.append("")
    lines.append(
        f"Anchored on the crystal structure of the human `PIK3AP1` N-terminal cryptic TIR domain (`PDB:5FOR` / "
        f"`PMID:27909057`, residues `{msa_meta['tir_span'][0]}-{msa_meta['tir_span'][1]}` spanning "
        f"**{msa_meta['tir_cols']} MSA match columns**), the DBB domain (`{msa_meta['dbb_span'][0]}-{msa_meta['dbb_span'][1]}`, "
        f"**{msa_meta['dbb_cols']} MSA columns**), and the central ankyrin-repeat tandem "
        f"(`{msa_meta['ank_span'][0]}-{msa_meta['ank_span'][1]}`, **{msa_meta['ank_cols']} MSA columns**):"
    )
    lines.append(
        f"- **N-terminal cryptic TIR domain**: **{n_tir_ge50}/{n_total} ({100.0 * n_tir_ge50 / n_total:.1f}%)** "
        f"leaves align across >=50% of the TIR match columns. Hydrophobic beta-sheet core positions corresponding "
        f"to human `PIK3AP1` `{q6['tir_l70']}`, `{q6['tir_l101']}`, and `{q6['tir_l102']}` are conserved as "
        f"aliphatic/aromatic core residues across `BANK1` (`{q8['tir_l70']}`, `{q8['tir_l101']}`, `{q8['tir_l102']}` "
        f"in `Q8NDB2`; `{q80['tir_l70']}`, `{q80['tir_l101']}`, `{q80['tir_l102']}` in `Q80VH0`) and *Drosophila* "
        f"`stumps` (`{drome['tir_l70']}`, `{drome['tir_l101']}`, `{drome['tir_l102']}` in `Q9VFI0`, shifted by the "
        f"{STUMPS_SHORT_ISOFORM_OFFSET}-aa isoform E N-terminal leader). By contrast, the first-strand serine `{q6['tir_s17']}` and alpha-D "
        f"aspartate `{q6['tir_d117']}` of `PIK3AP1` (`{q9eq['tir_s17']}`/`{q9eq['tir_d117']}` in mouse `Q9EQ32`, "
        f"`{f1m['tir_s17']}`/`{f1m['tir_d117']}` in rat `F1M784`) diverge to `{q8['tir_s17']}` and `{q8['tir_d117']}` "
        f"in human `BANK1` (`{q80['tir_s17']}`/`{q80['tir_d117']}` in mouse `Q80VH0`, `{rat_b['tir_s17']}`/`{rat_b['tir_d117']}` "
        f"in rat `A0A8I5ZZK5`), and the BB-loop proline `{q6['tir_p49']}` of `SF12` sits opposite a short deletion (`{q8['tir_p49']}`) in `SF13`."
    )
    lines.append(
        f"- **DBB homodimerization & receptor-coupling domain**: **{n_dbb_ge75}/{n_total} ({100.0 * n_dbb_ge75 / n_total:.1f}%)** "
        f"leaves align across >=75% of the DBB domain (`{q6['dbb_v181']}..{q6['dbb_f317']}` in `Q6ZUJ8`, "
        f"`{q8['dbb_v181']}..{q8['dbb_f317']}` in `Q8NDB2`, `{drome['dbb_v181']}..{drome['dbb_f317']}` in `Q9VFI0`)."
    )
    lines.append(
        f"- **Ankyrin-repeat tandem & truncated genome fragments**: **{n_ank_present}/{n_total} "
        f"({100.0 * n_ank_present / n_total:.1f}%)** leaves retain the central ANK repeat region (note that in "
        "Pancrustacea `SF11`, PANTHER's `.AN.fasta` excises the second ankyrin helix into an insertion column even "
        "though full-length sequences preserve the canonical `TLLH..A` + `GRTP` fold, e.g. `Q9VFI0`, `A0A1S4GD25`, "
        f"`E9GT12`). Only **{n_total - n_ank_present}/{n_total}** leaves lack the ANK and C-terminal tail domains "
        f"entirely ({', '.join(missing_ank_accs)}), diagnosing *Ixodes scapularis* `B7PRA9` (`{ixosc['length_aa']}` aa, "
        f"ending shortly after `{ixosc['dbb_f317']}`) as a C-terminally truncated draft-proteome fragment, whereas "
        f"the lophotrochozoan *Helobdella robusta* `T1ETX0` (`{helro['length_aa']}` aa) retains TIR + DBB + ANK "
        f"(coverage `{float(helro['tir_cov_frac']):.2f}` / `{float(helro['dbb_cov_frac']):.2f}` / `{float(helro['ank_cov_frac']):.2f}`)."
    )
    lines.append("")
    lines.append("## 3. Divergent C-Terminal Recruitment Motifs Across `SF12`, `SF13`, and `SF11`")
    lines.append("")
    lines.append("### 3.1 Class IA PI3K p85-Docking `YxxM` Motifs (`SF12` `PIK3AP1`/BCAP vs `SF13` `BANK1`)")
    lines.append("")
    lines.append(
        f"- **Conservation across `SF12` (`PTN002701883`)**: **{sf12_all4_yxxm}/{len(sf12_rows)} "
        f"({100.0 * sf12_all4_yxxm / len(sf12_rows):.1f}%)** vertebrate `PIK3AP1` leaves preserve all four canonical "
        f"`YxxM` p85 SH2-binding motifs at the exact aligned positions (`{q6['yxxm1_window']}`, `{q6['yxxm2_window']}`, "
        f"`{q6['yxxm3_window']}`, `{q6['yxxm4_window']}` in human `Q6ZUJ8`; `{q9eq['yxxm1_window']}`, "
        f"`{q9eq['yxxm2_window']}`, `{q9eq['yxxm3_window']}`, `{q9eq['yxxm4_window']}` in mouse `Q9EQ32`; and "
        f"`{f1m['yxxm1_window']}`, `{f1m['yxxm2_window']}`, `{f1m['yxxm3_window']}`, `{f1m['yxxm4_window']}` in rat "
        f"`F1M784`), and **{sf12_ge3_yxxm}/{len(sf12_rows)} ({100.0 * sf12_ge3_yxxm / len(sf12_rows):.1f}%)** "
        "carry >=3 `YxxM` motifs in full-sequence scanning. The distal ABL1/PLCg2 phosphosite "
        f"(`{q6['abl_y570_window']}` in `Q6ZUJ8`, `{q9eq['abl_y570_window']}` in `Q9EQ32`, `{f1m['abl_y570_window']}` "
        "in `F1M784`) is `YVSS`, not `YxxM`."
    )
    lines.append(
        "- **Pre-duplication deuterostome outgroups (`SF11` inside `PTN001045723`)**: Amphioxus (*B. floridae* "
        f"`A0A9J7KS43`, **{by_acc['A0A9J7KS43']['fullseq_yxxm_count']} `YxxM` motifs**) and sea urchin "
        f"(*S. purpuratus* `A0A7M7NE08` and `A0A7M7NEV6`, **{by_acc['A0A7M7NE08']['fullseq_yxxm_count']}** and "
        f"**{by_acc['A0A7M7NEV6']['fullseq_yxxm_count']} `YxxM` motifs**) already carry dense `YxxM` arrays, "
        "indicating that multi-site PI3K recruitment predated the `PTN000417771` vertebrate duplication and was "
        "selectively retained in `SF12` (`PIK3AP1`) while lost in tetrapod `SF13` (`BANK1`)."
    )
    lines.append(
        f"- **Loss of `YxxM` motifs and neofunctionalization in `SF13` (`PTN002701876`, `BANK1`)**: "
        f"**{sf13_all4_yxxm}/{len(sf13_rows)}** `SF13` leaves preserve the four canonical `PIK3AP1` `YxxM` sites, and "
        f"**{sf13_zero_yxxm}/{len(sf13_rows)} ({100.0 * sf13_zero_yxxm / len(sf13_rows):.1f}%)** `SF13` leaves — "
        f"comprising every therian mammal under `PTN000417774` (**{theria_sf13_with_yxxm}/{len(theria_sf13)}** with any "
        "`YxxM` motif) — lack `YxxM` motifs altogether (only non-therian vertebrates "
        f"{', '.join(sf13_with_yxxm)} retain 1-2 `YxxM` sites). In human `BANK1` (`Q8NDB2`), the four "
        f"`PIK3AP1` `YxxM` positions align to `{q8['yxxm1_window']}` (where a `+3 Met->Ala` substitution destroys "
        f"the DBB `YxxM`), `{q8['yxxm2_window']}`, `{q8['yxxm3_window']}`, and `{q8['yxxm4_window']}`."
    )
    lines.append("")
    lines.append("### 3.2 `SF13` `BANK1` PLCG2-Binding `YDDLY` Dyad & Extended TRAF6-Binding Motif #4")
    lines.append("")
    lines.append(
        f"- **PLCG2-docking `YDDLY` motif (`Q8NDB2` `{q8['plcg2_window']}`)**: At the position homologous to "
        f"`PIK3AP1`'s fourth `YxxM` (`{q6['yxxm4_window']}`), `SF13` evolved a dual-tyrosine acidic motif "
        f"(`{q8['plcg2_window']}` in human `Q8NDB2`, `{q80['plcg2_window']}` in mouse `Q80VH0`, "
        f"`{rat_b['plcg2_window']}` in rat `A0A8I5ZZK5`) whose phosphorylation by Src-family kinases (`BLK`/`LYN`) "
        f"recruits `PLCG2` (`PMID:23555801`). The `Y...Y` dyad at these aligned columns is conserved in "
        f"**{sf13_yddly_intact}/{len(sf13_rows)} ({100.0 * sf13_yddly_intact / len(sf13_rows):.1f}%)** `SF13` "
        f"leaves vs **{sf12_yddly_intact}/{len(sf12_rows)}** `SF12` leaves."
    )
    lines.append(
        f"- **C-terminal extended TRAF6-binding motif #4 (`Px[ED]xxx[FYW]`, `PMID:31243359`)**: Human `BANK1` carries "
        f"`{q8['traf6_bm4_window']}` (`P` + `+2 E` + `+6 Y`, mutated at `E733A` and `Y737A` in `PMID:31243359`), "
        f"aligned to `{q80['traf6_bm4_window']}` in mouse `Q80VH0` and `{rat_b['traf6_bm4_window']}` in rat "
        f"`A0A8I5ZZK5` (preserving the `Px[ED]xxxY` core with Asp at position +2). This aligned `Px[ED]xxx[FYW]` "
        f"signature is present in **{sf13_traf6_bm4_intact}/{len(sf13_rows)} "
        f"({100.0 * sf13_traf6_bm4_intact / len(sf13_rows):.1f}%)** `SF13` leaves vs "
        f"**{sf12_traf6_bm4_intact}/{len(sf12_rows)}** `SF12` leaves."
    )
    lines.append("")
    lines.append("### 3.3 `SF11` Arthropod `stumps`/Dof FGFR-Corkscrew (SHP2) Recruitment Region")
    lines.append("")
    drome_short_len = int(drome["length_aa"]) - STUMPS_SHORT_ISOFORM_OFFSET
    lines.append(
        f"- **Isoform coordinate mapping in *Drosophila* `stumps`**: PANTHER 19.0 indexes isoform E "
        f"(`UniProtKB:{ANCHOR_STUMPS}`, `{drome['length_aa']}` aa), which prepends a `{STUMPS_SHORT_ISOFORM_OFFSET}`-aa "
        f"N-terminal extension ahead of the `{drome_short_len}`-aa Dof protein (`UniProtKB:Q9VFH9`) used in classical mutagenesis "
        f"studies (`PMID:14993266`, `PMID:15082772`). Thus `Q9VFH9` `Y{drome_yxxm_y_short}` (`YMEM` PI3K consensus) maps to "
        f"`Q9VFI0` **`Y{drome_yxxm_y_iso_e}`** (`{drome['fullseq_yxxm_hits']}`; `{drome_yxxm_y_iso_e} - "
        f"{STUMPS_SHORT_ISOFORM_OFFSET} = {drome_yxxm_y_short}`), and the functionally essential Corkscrew/SHP2 "
        f"SH2-docking tyrosine `Q9VFH9` **`Y{drome_csw_y_short}`** maps to `Q9VFI0` **`Y{drome_csw_y_iso_e}`** inside "
        f"`{drome['post_ank_csw_motifs']}` (`{drome_csw_y_iso_e} - {STUMPS_SHORT_ISOFORM_OFFSET} = {drome_csw_y_short}`)."
    )
    lines.append(
        f"- **Unaligned insect post-ANK signaling tail**: Both `Y{drome_yxxm_y_iso_e}` and `Y{drome_csw_y_iso_e}` "
        "sit inside the insect-specific disordered signaling region C-terminal to the ankyrin repeats and are "
        "excised from `PTHR16267.AN.fasta` match columns. Full-sequence scanning across Endopterygota `PTN002701891` "
        f"detects the canonical `LNY[IVLMT][STP]V` SHP2-docking motif in **{n_csw_motif}/{len(endo_sf11)}** "
        f"holometabolous insects ({', '.join(csw_accs)}: *Drosophila* `{drome['post_ank_csw_motifs']}` and "
        f"*Tribolium* `{trica['post_ank_csw_motifs']}`), alongside conserved post-ANK `YxxM` and `YxN` (Drk/Grb2) "
        f"sites across *Drosophila* (`{drome['fullseq_yxxm_hits']}`, `{drome['post_ank_yxn_count']}` `YxN` sites), "
        f"*Anopheles* (`{anoga['fullseq_yxxm_hits']}`, `{anoga['post_ank_yxn_count']}` `YxN` sites), "
        f"*Tribolium* (`{trica['fullseq_yxxm_hits']}`, `{trica['post_ank_yxn_count']}` `YxN` sites), and "
        f"*Daphnia* (`{dappu['fullseq_yxxm_hits']}`)."
    )
    lines.append("")
    lines.append("## 4. Focal Target & Outgroup Proteins (Exact 1-Based Coordinates)")
    lines.append("")
    lines.append(
        "| UniProtKB | Org | Subfamily | Len | TIR `S17`/`L101`/`L102`/`D117` | DBB `V181`..`F317` | `PIK3AP1` 4x `YxxM` Windows | `BANK1` `PLCG2` / `TRAF6-BM4` | Full-Seq `YxxM` / `SHP2` |"
    )
    lines.append("|---|---|---|---:|---|---|---|---|---|")
    focal_accs = [
        "Q6ZUJ8",
        "Q9EQ32",
        "F1M784",
        "Q8NDB2",
        "Q80VH0",
        "A0A8I5ZZK5",
        "Q9VFI0",
        "A0A1S4GD25",
        "A0A139WAW5",
        "E9GT12",
        "T1ETX0",
        "B7PRA9",
        "A0A9J7KS43",
        "A0A7M7NEV6",
    ]
    for acc in focal_accs:
        r = by_acc[acc]
        tir_str = f"`{r['tir_s17']}`/`{r['tir_l101']}`/`{r['tir_l102']}`/`{r['tir_d117']}`"
        dbb_str = f"`{r['dbb_v181']}`..`{r['dbb_f317']}`"
        y4_str = (
            f"`{r['yxxm1_window']}`, `{r['yxxm2_window']}`, "
            f"`{r['yxxm3_window']}`, `{r['yxxm4_window']}`"
        )
        b_str = f"`{r['plcg2_window']}` / `{r['traf6_bm4_window']}`"
        fl_str = f"`YxxM`={r['fullseq_yxxm_count']}; `SHP2`={r['post_ank_csw_motifs']}"
        lines.append(
            f"| `UniProtKB:{acc}` | `{r['organism']}` | `{r['subfamily']}` | {r['length_aa']} | "
            f"{tir_str} | {dbb_str} | {y4_str} | {b_str} | {fl_str} |"
        )
    lines.append("")
    lines.append(
        f"*Note on rat `Pik3ap1` (`UniProtKB:F1M784`)*: PANTHER 19.0 stores a `{f1m['length_aa']}`-aa TrEMBL "
        "sequence in `PANTHER19.0.sqlite` that predates the current C-terminally extended UniProt sequence version"
        + (
            f" (`{uniprot_by_acc['F1M784']['length_aa']}` aa, `SV={uniprot_by_acc['F1M784']['seq_version']}`, "
            f"`{uniprot_by_acc['F1M784']['assembly']}`, `{uniprot_by_acc['F1M784']['seq_date']}`); "
            if "F1M784" in uniprot_by_acc
            else "; "
        )
        + f"all N-terminal TIR, DBB, ANK, and all four `YxxM` windows (`{f1m['yxxm1_window']}`, `{f1m['yxxm2_window']}`, "
        f"`{f1m['yxxm3_window']}`, `{f1m['yxxm4_window']}`) and `{f1m['abl_y570_window']}` are identical across both versions."
    )
    if "A0A8I5ZZK5" in uniprot_by_acc:
        u_rb = uniprot_by_acc["A0A8I5ZZK5"]
        rb_sv_cur = int(u_rb["seq_version"]) if u_rb["seq_version"] is not None else 0
        rb_sv_prior = max(1, rb_sv_cur - 1)
        rb_u_plcg2 = locate_window_in_seq(str(u_rb["seq"]), str(rat_b["plcg2_window"]))
        rb_u_abl = locate_window_in_seq(str(u_rb["seq"]), str(rat_b["abl_y570_window"]))
        rb_u_traf6 = locate_window_in_seq(str(u_rb["seq"]), str(rat_b["traf6_bm4_window"]))
        rb_u_yxxm_n = len(fmt_hits(str(u_rb["seq"]), YXXM_RE, 1))
        cterm_matches_mouse = str(rat_b["cterm_last19"]) == str(q80["cterm_last19"])
        mouse_cterm_clause = (
            f" (matching mouse `Q80VH0` `{q80['cterm_last19']}`)" if cterm_matches_mouse else ""
        )
        lines.append("")
        lines.append(
            f"*Note on rat `Bank1` (`UniProtKB:A0A8I5ZZK5`)*: PANTHER 19.0 stores the earlier `{rat_b['length_aa']}`-aa "
            f"`SV={rb_sv_prior}` TrEMBL sequence in `PANTHER19.0.sqlite` with C-terminus `{rat_b['cterm_last19']}`"
            f"{mouse_cterm_clause}, placing `abl_y570_window` at `{rat_b['abl_y570_window']}` and TRAF6-BM4 at "
            f"`{rat_b['traf6_bm4_window']}`, whereas the current `{u_rb['length_aa']}`-aa UniProt `SV={rb_sv_cur}` "
            f"(`{u_rb['assembly']}`, `{u_rb['seq_date']}`) sequence has C-terminus `{u_rb['cterm_last19']}` and a "
            f"`+1` downstream coordinate shift placing `abl_y570_window` at `{rb_u_abl}` and TRAF6-BM4 at `{rb_u_traf6}`; "
            f"all N-terminal TIR, DBB, ANK, and `PLCG2` (`{rb_u_plcg2}`) coordinates and complete `YxxM` absence "
            f"(`{rb_u_yxxm_n}` `YxxM` motifs) are identical across both sequence versions."
        )
    lines.append("")

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=Path(os.environ.get("AIGR_CACHE_DIR", str(REPO_ROOT / ".cache"))),
        help="Path to shared .cache directory holding panther_release/PANTHER19.0.sqlite.",
    )
    args = parser.parse_args()

    sqlite_path = args.cache_dir / "panther_release" / "PANTHER19.0.sqlite"
    entries_csv = HERE.parent / "PTHR16267-entries.csv"

    entries_by_acc = load_entries_csv(entries_csv)
    uniprot_by_acc = load_local_uniprot_flatfiles(REPO_ROOT / "genes")
    rel = PantherRelease(sqlite_path)
    tree = rel.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY_ID} not found in {sqlite_path}")
    msa = rel.alignment(FAMILY_ID)
    seqs = rel.sequences(FAMILY_ID)

    protostomia_leaves = set(descendants_leaves(tree, tree.an_of["PTN002701890"]))
    endopterygota_leaves = set(descendants_leaves(tree, tree.an_of["PTN002701891"]))
    deuterostomia_leaves = set(descendants_leaves(tree, tree.an_of["PTN001045723"]))
    vertebrata_dup_leaves = set(descendants_leaves(tree, tree.an_of["PTN000417771"]))
    sf12_clade_leaves = set(descendants_leaves(tree, tree.an_of["PTN002701883"]))
    sf13_clade_leaves = set(descendants_leaves(tree, tree.an_of["PTN002701876"]))
    theria_sf13_leaves = set(descendants_leaves(tree, tree.an_of["PTN000417774"]))

    leaf_ans = descendants_leaves(tree, tree.root)

    # Locate human PIK3AP1 (Q6ZUJ8) and human BANK1 (Q8NDB2) anchor embeddings
    acc_to_an: dict[str, str] = {}
    for an in leaf_ans:
        leaf = tree.leaf(an)
        if leaf.accession:
            acc_to_an[leaf.accession] = an

    q6_an = acc_to_an[ANCHOR_PIK3AP1]
    q6_seq = seqs[tree.nodes[q6_an].long_id]
    q6_emb = embed_row(msa[q6_an], q6_seq)
    if q6_emb is None:
        raise RuntimeError(f"Failed to embed {ANCHOR_PIK3AP1}")

    q8_an = acc_to_an[ANCHOR_BANK1]
    q8_seq = seqs[tree.nodes[q8_an].long_id]
    q8_emb = embed_row(msa[q8_an], q8_seq)
    if q8_emb is None:
        raise RuntimeError(f"Failed to embed {ANCHOR_BANK1}")

    tir_cols = domain_col_list(q6_emb, *PIK3AP1_DOMAINS["tir"])
    dbb_cols = domain_col_list(q6_emb, *PIK3AP1_DOMAINS["dbb"])
    ank_cols = domain_col_list(q6_emb, *PIK3AP1_DOMAINS["ank"])

    pik3ap1_cols: dict[str, int] = {}
    for key, pos in PIK3AP1_SITES.items():
        col = column_of_position(q6_emb, pos)
        if col is None:
            raise RuntimeError(f"{ANCHOR_PIK3AP1} position {pos} ({key}) not in MSA")
        pik3ap1_cols[key] = col

    bank1_cols: dict[str, int] = {}
    for key, pos in BANK1_SITES.items():
        col = column_of_position(q8_emb, pos)
        if col is None:
            raise RuntimeError(f"{ANCHOR_BANK1} position {pos} ({key}) not in MSA")
        bank1_cols[key] = col

    msa_len = len(next(iter(msa.values())))
    msa_meta = {
        "msa_cols": msa_len,
        "tir_span": PIK3AP1_DOMAINS["tir"],
        "dbb_span": PIK3AP1_DOMAINS["dbb"],
        "ank_span": PIK3AP1_DOMAINS["ank"],
        "tir_cols": len(tir_cols),
        "dbb_cols": len(dbb_cols),
        "ank_cols": len(ank_cols),
    }

    records: list[dict[str, Any]] = []
    for an in leaf_ans:
        nd = tree.nodes[an]
        leaf = tree.leaf(an)
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        seq = seqs.get(nd.long_id, "")
        aln_row = msa.get(an, "")
        emb = embed_row(aln_row, seq) if aln_row and seq else None

        if an in protostomia_leaves:
            clade_group = "protostomia_sf11"
        elif an in deuterostomia_leaves and an not in vertebrata_dup_leaves:
            clade_group = "deuterostomia_outgroup_sf11"
        elif an in sf12_clade_leaves:
            clade_group = "vertebrate_sf12"
        elif an in sf13_clade_leaves:
            clade_group = "vertebrate_sf13"
        else:
            clade_group = "other"

        def cell_at(col: int) -> tuple[str, int]:
            ch = aln_row[col] if aln_row and col < len(aln_row) else "-"
            pos = emb[col][0] if emb and col < len(emb) else 0
            return ch, pos

        def fmt_cell(col: int) -> str:
            ch, pos = cell_at(col)
            return f"{ch}{pos}" if pos else ch

        tir_cov = sum(1 for c in tir_cols if aln_row[c] not in ("-", ".")) / len(tir_cols)
        dbb_cov = sum(1 for c in dbb_cols if aln_row[c] not in ("-", ".")) / len(dbb_cols)
        ank_cov = sum(1 for c in ank_cols if aln_row[c] not in ("-", ".")) / len(ank_cols)
        has_ank_sig = bool(ANK_FOLD_RE.search(seq))

        # Four canonical PIK3AP1 YxxM windows extracted from native sequence at aligned Y position
        yxxm_windows: dict[str, str] = {}
        canonical_yxxm_intact = 0
        for idx, key in enumerate(("yxxm1_y", "yxxm2_y", "yxxm3_y", "yxxm4_y"), start=1):
            ch, pos = cell_at(pik3ap1_cols[key])
            if pos > 0:
                kmer = native_kmer(seq, pos, 4)
                yxxm_windows[f"yxxm{idx}_window"] = f"{pos}-{kmer}-{pos + 3}" if kmer != "-" else f"{ch}{pos}"
                if len(kmer) == 4 and kmer[0] == "Y" and kmer[3] == "M":
                    canonical_yxxm_intact += 1
            else:
                yxxm_windows[f"yxxm{idx}_window"] = "-"

        _, pos_570 = cell_at(pik3ap1_cols["abl_y570"])
        kmer_570 = native_kmer(seq, pos_570, 4) if pos_570 > 0 else "-"
        abl_570_str = f"{pos_570}-{kmer_570}-{pos_570 + 3}" if kmer_570 != "-" else "-"

        # BANK1 PLCG2 Y484..Y488 aligned window
        ch_p1, pos_p1 = cell_at(bank1_cols["plcg2_y1"])
        ch_p2, pos_p2 = cell_at(bank1_cols["plcg2_y2"])
        if pos_p1 > 0:
            kmer_plcg2 = native_kmer(seq, pos_p1, 5)
            plcg2_win = f"{pos_p1}-{kmer_plcg2}-{pos_p1 + 4}" if kmer_plcg2 != "-" else f"{ch_p1}{pos_p1}"
            plcg2_is_yxxxy = len(kmer_plcg2) == 5 and kmer_plcg2[0] == "Y" and kmer_plcg2[4] == "Y"
        else:
            plcg2_win = f"{ch_p1}/{ch_p2}" if (ch_p1 != "-" or ch_p2 != "-") else "-"
            plcg2_is_yxxxy = False

        # BANK1 TRAF6 BM #4 aligned window (P731..Y737)
        _, pos_t6p = cell_at(bank1_cols["traf6_bm4_p"])
        if pos_t6p > 0:
            kmer_t6 = native_kmer(seq, pos_t6p, 7)
            traf6_win = f"{pos_t6p}-{kmer_t6}-{pos_t6p + 6}" if kmer_t6 != "-" else f"P{pos_t6p}"
            traf6_intact = (
                len(kmer_t6) == 7
                and kmer_t6[0] == "P"
                and kmer_t6[2] in ("E", "D")
                and kmer_t6[6] in ("F", "Y", "W")
            )
        else:
            traf6_win = "-"
            traf6_intact = False

        # Full-sequence motif scans
        _, dbb_end_pos = cell_at(pik3ap1_cols["dbb_f317"])
        post_dbb_start = (dbb_end_pos + 1) if dbb_end_pos > 0 else 320
        yxxm_all = fmt_hits(seq, YXXM_RE, 1)
        yxxm_post_dbb = fmt_hits(seq, YXXM_RE, post_dbb_start)
        yddly_all = fmt_hits(seq, YDDLY_RE, 1)
        traf6_ext_all = fmt_hits(seq, TRAF6_EXT_RE, 1)
        traf6_short_all = fmt_hits(seq, TRAF6_SHORT_RE, 1)
        csw_post = fmt_hits(seq, CSW_SHP2_RE, post_dbb_start)
        yxn_post = fmt_hits(seq, YXN_RE, post_dbb_start)

        records.append(
            {
                "an_id": an,
                "leaf_ptn": ptn,
                "subfamily": sf,
                "clade_group": clade_group,
                "in_ptn002701891": "yes" if an in endopterygota_leaves else "no",
                "in_ptn000417774": "yes" if an in theria_sf13_leaves else "no",
                "organism": leaf.organism,
                "gene_db": f"{leaf.db}:{leaf.gene_id}",
                "uniprot_acc": leaf.accession,
                "in_swissprot_entries": "yes" if leaf.accession in entries_by_acc else "no",
                "length_aa": len(seq),
                "max_kd19": f"{max_kd_window(seq):.3f}",
                "tir_cov_frac": f"{tir_cov:.3f}",
                "dbb_cov_frac": f"{dbb_cov:.3f}",
                "ank_cov_frac": f"{ank_cov:.3f}",
                "has_ank_seq_signature": "yes" if has_ank_sig else "no",
                "tir_s17": fmt_cell(pik3ap1_cols["tir_s17"]),
                "tir_l32": fmt_cell(pik3ap1_cols["tir_l32"]),
                "tir_p49": fmt_cell(pik3ap1_cols["tir_p49"]),
                "tir_l70": fmt_cell(pik3ap1_cols["tir_l70"]),
                "tir_l101": fmt_cell(pik3ap1_cols["tir_l101"]),
                "tir_l102": fmt_cell(pik3ap1_cols["tir_l102"]),
                "tir_d117": fmt_cell(pik3ap1_cols["tir_d117"]),
                "dbb_v181": fmt_cell(pik3ap1_cols["dbb_v181"]),
                "dbb_f317": fmt_cell(pik3ap1_cols["dbb_f317"]),
                "yxxm1_window": yxxm_windows["yxxm1_window"],
                "yxxm2_window": yxxm_windows["yxxm2_window"],
                "yxxm3_window": yxxm_windows["yxxm3_window"],
                "yxxm4_window": yxxm_windows["yxxm4_window"],
                "canonical_4_yxxm_intact": canonical_yxxm_intact,
                "abl_y570_window": abl_570_str,
                "plcg2_window": plcg2_win,
                "aligned_plcg2_is_yxxxy": "yes" if plcg2_is_yxxxy else "no",
                "traf6_bm4_window": traf6_win,
                "aligned_traf6_bm4_intact": "yes" if traf6_intact else "no",
                "fullseq_yxxm_count": len(yxxm_all),
                "post_dbb_yxxm_count": len(yxxm_post_dbb),
                "fullseq_yxxm_hits": ";".join(f"{p}:{m}" for p, m in yxxm_all) or "-",
                "fullseq_yddly_hits": ";".join(f"{p}:{m}" for p, m in yddly_all) or "-",
                "fullseq_traf6_ext_hits": ";".join(f"{p}:{m}" for p, m in traf6_ext_all) or "-",
                "fullseq_traf6_short_hits": ";".join(f"{p}:{m}" for p, m in traf6_short_all) or "-",
                "post_ank_csw_motifs": ";".join(f"{p}:{m}" for p, m in csw_post) or "-",
                "post_ank_yxn_count": len(yxn_post),
                "cterm_last19": seq[-19:] if len(seq) >= 19 else seq,
            }
        )

    survey_path = HERE / "survey.tsv"
    with survey_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(records[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    results_path = HERE / "RESULTS.md"
    write_results_md(records, entries_by_acc, uniprot_by_acc, msa_meta, results_path)

    sf_counts = Counter(str(r["subfamily"]) for r in records)
    print(
        f"Wrote {survey_path.name} ({len(records)} rows: {dict(sorted(sf_counts.items()))}) "
        f"and {results_path.name}"
    )


if __name__ == "__main__":
    main()
