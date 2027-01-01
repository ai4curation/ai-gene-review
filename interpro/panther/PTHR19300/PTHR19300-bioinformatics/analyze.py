#!/usr/bin/env python3
"""Non-circular sequence, motif, and phylogenetic analysis of PANTHER family PTHR19300.

Reads ONLY the PANTHER 19.0 release SQLite bundle (`.cache/panther_release/PANTHER19.0.sqlite`:
family tree, profile-HMM match-state alignment, and full-length leaf sequences) via
`ai_gene_review.etl.panther_release`. Never reads GOA, PAINT annotations, UniProt functional
text, or curated review files.

Outputs in the same directory:
  - `survey.tsv`: per-leaf alignment coverage, N-terminal transmembrane hydropathy, and
    exact 1-based positions/residues at the GT7 disulfide, metal/UDP-sugar binding (`DVD`),
    donor-sugar specificity gatekeeper (`Tyr285` column), catalytic loop (`WGGEDDD`), and
    Mn2+-coordinating histidine (`His343`) sites.
  - `RESULTS.md`: structured tables and findings for PTHR19300 family and gene reviews.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
    parse_long_id,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]

ANCHOR_ACC = "P15291"  # Human B4GALT1 (398 aa, SV 5)
ANCHOR_SITES: list[tuple[str, int, str]] = [
    ("C130", 130, "Disulfide 1 N-Cys"),
    ("C172", 172, "Disulfide 1 C-Cys"),
    ("C243", 243, "Disulfide 2 N-Cys"),
    ("D248", 248, "DVD motif Asp1"),
    ("V249", 249, "DVD motif Xaa"),
    ("D250", 250, "DVD motif Asp2 (Mn2+/UDP-sugar)"),
    ("C262", 262, "Disulfide 2 C-Cys"),
    ("Y285", 285, "Donor-sugar pocket gatekeeper"),
    ("W310", 310, "Catalytic flexible-loop Trp"),
    ("E313", 313, "WGGEDDD motif Glu"),
    ("D314", 314, "WGGEDDD catalytic base Asp1"),
    ("D315", 315, "WGGEDDD motif Asp2"),
    ("H343", 343, "Mn2+-coordinating His"),
]

REVIEWED_PANEL: list[tuple[str, str]] = [
    ("P15291", "HUMAN B4GALT1 (SF5)"),
    ("O60909", "HUMAN B4GALT2 (SF32)"),
    ("O60512", "HUMAN B4GALT3 (SF33)"),
    ("O60513", "HUMAN B4GALT4 (SF9)"),
    ("O43286", "HUMAN B4GALT5 (SF45)"),
    ("Q9UBX8", "HUMAN B4GALT6 (SF47)"),
    ("Q9UBV7", "HUMAN B4GALT7 (SF30)"),
    ("Q9GUM2", "CAEEL bre-4 (SF57)"),
]

EXTRA_ORTHOLOGS: list[tuple[str, str]] = [
    ("P08037", "BOVIN B4GALT1 (SF5)"),
    ("Q7KN92", "DROME beta4GalNAcTA (SF57)"),
    ("Q9VAQ8", "DROME beta4GalNAcTB (SF48)"),
    ("G5EGS9", "CAEEL W02B12.11 (SF46)"),
    ("P34548", "CAEEL sqv-3 (SF30)"),
    ("Q9VBZ9", "DROME beta4GalT7 (SF30)"),
    ("A9V6J1", "MONBE MONBRDRAFT_33681 (SF30 outgroup)"),
]

# Kyte-Doolittle hydropathy scale for N-terminal type II transmembrane helix check
KD_SCALE: dict[str, float] = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}

FULL_DVD_RE = re.compile(r"D[IVLMFA]D")
FULL_WGGED_RE = re.compile(r"WGGED[DE]")


def nterm_tm_window(seq: str, limit: int = 80, window: int = 19) -> tuple[float, int]:
    """Max mean Kyte-Doolittle hydropathy over a 19-aa window in the N-terminal `limit` residues."""
    region = seq[:limit]
    if len(region) < window:
        return (0.0, 0)
    best_score = -99.0
    best_start = 0
    for i in range(len(region) - window + 1):
        sub = region[i : i + window]
        score = sum(KD_SCALE.get(ch, 0.0) for ch in sub) / window
        if score > best_score:
            best_score = score
            best_start = i + 1
    return (round(best_score, 2), best_start)


def sf_sort_key(sf: str) -> tuple[int, str]:
    if ":SF" in sf:
        return (int(sf.split(":SF")[1]), sf)
    return (-1, sf)


def subfamily_roots(tree, sf: str) -> list[str]:
    """Topmost tree nodes labeled `sf` whose parent has a different subfamily label."""
    labels = tree.subfamily_of
    return [
        an
        for an, node in tree.nodes.items()
        if labels.get(an) == sf and (node.parent is None or labels.get(node.parent) != sf)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--db",
        type=Path,
        default=Path(
            os.environ.get(
                "PANTHER_RELEASE_DB",
                str(REPO_ROOT / ".cache/panther_release/PANTHER19.0.sqlite"),
            )
        ),
        help="Path to PANTHER19.0.sqlite.",
    )
    args = parser.parse_args()

    rel = PantherRelease(args.db)
    tree = rel.tree("PTHR19300")
    msa = rel.alignment("PTHR19300")
    seqs = rel.sequences("PTHR19300")

    leaves = tree.leaves_below(tree.root)
    msa_len = len(next(iter(msa.values())))

    acc_to_an: dict[str, str] = {}
    for an in leaves:
        lid = parse_long_id(tree.nodes[an].long_id)
        if lid.accession:
            acc_to_an[lid.accession] = an

    anchor_an = acc_to_an[ANCHOR_ACC]
    anchor_seq = seqs[tree.nodes[anchor_an].long_id]
    anchor_emb = embed_row(msa[anchor_an], anchor_seq)

    site_cols: dict[str, int] = {}
    for key, pos, _ in ANCHOR_SITES:
        col = column_of_position(anchor_emb, pos)
        if col is None:
            raise RuntimeError(f"Anchor {ANCHOR_ACC} pos {pos} ({key}) is unaligned")
        site_cols[key] = col

    # Collect per-leaf metrics
    leaf_rows: list[dict[str, object]] = []
    for an in leaves:
        node = tree.nodes[an]
        lid = parse_long_id(node.long_id)
        full_seq = seqs[node.long_id]
        aln_row = msa[an]
        emb = embed_row(aln_row, full_seq)
        aln_cols = sum(ch != "-" for ch in aln_row)
        kd_max, kd_pos = nterm_tm_window(full_seq)

        rec: dict[str, object] = {
            "an": an,
            "ptn": tree.ptn_of.get(an, ""),
            "organism": lid.organism,
            "db": lid.db,
            "gene_id": lid.gene_id,
            "accession": lid.accession,
            "subfamily": tree.subfamily_of.get(an, ""),
            "seq_len": len(full_seq),
            "aligned_cols": aln_cols,
            "aligned_frac": round(aln_cols / msa_len, 3),
            "nterm_kd19_max": kd_max,
            "nterm_kd19_start": kd_pos,
            "has_nterm_tm": kd_max >= 1.6,
            "full_has_dxd": bool(FULL_DVD_RE.search(full_seq)),
            "full_has_wgged": bool(FULL_WGGED_RE.search(full_seq)),
        }
        for key, _, _ in ANCHOR_SITES:
            col = site_cols[key]
            res = aln_row[col]
            pos = emb[col][0]
            rec[f"{key}_res"] = res
            rec[f"{key}_pos"] = pos if pos else ""
            rec[f"{key}_tok"] = f"{res}{pos}" if pos else "-"
        leaf_rows.append(rec)

    # Write survey.tsv
    survey_cols = [
        "an", "ptn", "subfamily", "organism", "accession", "gene_id",
        "seq_len", "aligned_cols", "aligned_frac", "nterm_kd19_max", "nterm_kd19_start",
        "C130_tok", "C172_tok", "C243_tok", "C262_tok",
        "D248_tok", "V249_tok", "D250_tok", "Y285_tok",
        "W310_tok", "E313_tok", "D314_tok", "D315_tok", "H343_tok",
        "full_has_dxd", "full_has_wgged",
    ]
    with (HERE / "survey.tsv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=survey_cols, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(leaf_rows)

    # Group by subfamily
    by_sf: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in leaf_rows:
        by_sf[str(r["subfamily"])].append(r)
    sfs = sorted(by_sf.keys(), key=sf_sort_key)
    all_orgs = sorted({str(r["organism"]) for r in leaf_rows})

    # Build RESULTS.md
    md: list[str] = []
    md.append("# PANTHER PTHR19300 Comparative Sequence, Motif, and Phylogenetic Analysis")
    md.append("")
    md.append("## 1. Dataset and Non-Circular Methodology")
    md.append("")
    md.append(
        "- **Source**: PANTHER 19.0 release database (`.cache/panther_release/PANTHER19.0.sqlite`), "
        "queried exclusively via `ai_gene_review.etl.panther_release` (`PantherRelease`, `embed_row`, "
        "`column_of_position`, `pairwise_alignment_stats`)."
    )
    md.append(
        "- **Strict non-circularity**: No GOA files, PAINT annotation tables, UniProt functional "
        "descriptions, or review YAML files are read by `analyze.py`."
    )
    md.append(
        f"- **Family size**: `PTHR19300` rooted at `{tree.root}` (`PANTHER:{tree.ptn_of[tree.root]}`) "
        f"contains **{len(leaves)} leaf sequences** across **{len(all_orgs)} species** and "
        f"**{len(sfs)} PANTHER subfamilies**, aligned across **{msa_len} profile-HMM match columns**."
    )
    md.append(
        f"- **Coordinate anchor**: Human `B4GALT1` (`UniProtKB:{ANCHOR_ACC}`, {len(anchor_seq)} aa, "
        f"{sum(c != '-' for c in msa[anchor_an])}/{msa_len} match columns aligned)."
    )
    md.append("")

    # Section 2: Tree backbone & subfamily clade roots
    md.append("## 2. Phylogenetic Architecture and Subfamily Clade Roots")
    md.append("")
    md.append(
        "At the root speciation node `PANTHER:PTN001061236` (`AN0`, *Metazoa-Choanoflagellida*, 270 leaves), "
        "the single choanoflagellate outgroup leaf `MONBE|UniProtKB=A9V6J1` (`PANTHER:PTN001061339`, 678 aa) "
        "diverges from the 269-leaf Eumetazoan duplication node `PANTHER:PTN000446817` (`AN1`). "
        "`PTN000446817` splits into two major Eumetazoan lineages:"
    )
    md.append(
        "1. **`PANTHER:PTN001061327` (`AN416`, *Eumetazoa*, 34 leaves, `PTHR19300:SF30`)**: the "
        "single-copy `B4GALT7` / `sqv-3` / `beta4GalT7` lineage lacking both canonical catalytic-domain "
        "disulfide bridges (`Cys243`/`Cys262` replaced by `Tyr`/`Phe`) and retaining an `[Y, F]` "
        "donor-sugar gatekeeper (`Tyr199` in human `Q9UBV7`, `Phe159` in *C. elegans* `P34548`, "
        "`Phe182` in *Drosophila* `Q9VBZ9`)."
    )
    md.append(
        "2. **`PANTHER:PTN001061237` (`AN2`, *Eumetazoa*, 235 leaves)**: the disulfide-stabilized "
        "lineage (`Cys130-Cys172` and `Cys243-Cys262`), which diversifies into:"
    )
    md.append(
        "   - **Chordate `B4GALT1`/`2`/`3`/`3l2` clade (`PANTHER:PTN008569013`, 85 leaves; sister to "
        "tunicate/nematode `SF61` inside `PANTHER:PTN009037526`, 96 leaves)**: vertebrate `SF32` (`B4GALT2`, "
        "`PTN002712030`), `SF33`+`SF63` (`B4GALT3`, `PTN002712036`), `SF34` (`b4galt3l2`, `PTN002712052`), "
        "and `SF5`+`SF60`+`SF62` (`B4GALT1`, `PTN002712056`)."
    )
    md.append(
        "   - **Deuterostome `SF38` + vertebrate `B4GALT5`/`B4GALT6` clade (`PANTHER:PTN000446820`, 63 leaves)**: "
        "echinoderm 19-paralog expansion `PTN001061273` (`STRPU`, `SF38`) sister to chordate `PTN001454589` "
        "(44 leaves), within which vertebrate duplication `PANTHER:PTN000446823` (42 leaves) separates "
        "`SF47` (`B4GALT6`, `PTN002712018`, 21 leaves) and `SF45` (`B4GALT5`, `PTN007670534`, 21 leaves), "
        "both carrying invariant `Phe` at the `Tyr285` gatekeeper (`Phe271` in `O43286`, `Phe265` in `Q9UBX8`)."
    )
    md.append(
        "   - **Chordate `B4GALT4` + `SF42` clade (`PANTHER:PTN009037583`, 38 leaves; vertebrate duplication "
        "`PANTHER:PTN009037584`, 26 leaves)**: `SF9` (`B4GALT4`, `PTN002712024`, 23 leaves) and `SF42` "
        "(`PTN007670543`, 3 non-mammalian vertebrate leaves)."
    )
    md.append(
        "   - **Protostomian `SF57`/`SF46`/`SF48` clade (`PANTHER:PTN002712064`, *Protostomia*, 36 leaves)**: "
        "ecdysozoan (`PTN000447030`, 29 leaves: nematode `SF57` `bre-4` + `SF46` `W02B12.11` under duplication "
        "`PTN002499591`, and arthropod `SF57` `beta4GalNAcTA` + `SF48` `beta4GalNAcTB` under `PTN001061310`) "
        "and lophotrochozoan (`PTN002712003`, 7 *Helobdella robusta* leaves) enzymes in which the ancestral "
        "aromatic `Tyr`/`Phe` gatekeeper switched predominantly to aliphatic `Ile`/`Leu`."
    )
    md.append("")
    md.append(
        "| Subfamily | Leaves (`S`) | Topmost Root (`AN` / `PTN`) | Root Event / Taxon | Clade Leaves (`R`) | Nested Non-`S` Leaves | Full-Cov (`>=250` cols) | Mean Len (aa) | N-term TM (`KD19>=1.6`) |"
    )
    md.append("|---|---:|---|---|---:|---:|---:|---:|---:|")
    for sf in sfs:
        rows = by_sf[sf]
        roots = subfamily_roots(tree, sf)
        r_an = roots[0]
        r_ptn = tree.ptn_of.get(r_an, r_an)
        r_node = tree.nodes[r_an]
        r_leaves = tree.leaves_below(r_an)
        nested = len(r_leaves) - len(rows)
        ev_tax = f"{r_node.event}" + (f" ({r_node.taxon})" if r_node.taxon else "")
        full_cov = sum(int(r["aligned_cols"]) >= 250 for r in rows)
        mean_len = sum(int(r["seq_len"]) for r in rows) / len(rows)
        tm_cnt = sum(bool(r["has_nterm_tm"]) for r in rows)
        md.append(
            f"| `PANTHER:{sf}` | {len(rows)} | `{r_an}` / `PANTHER:{r_ptn}` | {ev_tax} | "
            f"{len(r_leaves)} | {nested} | {full_cov}/{len(rows)} | {mean_len:.1f} | {tm_cnt}/{len(rows)} |"
        )
    md.append("")

    # Section 3: Exact 1-based positions across reviewed panel + orthologs
    md.append("## 3. Exact 1-Based Residue Mapping in Reviewed Proteins and Key Model Orthologs")
    md.append("")
    md.append(
        f"Alignment match columns anchored on human `B4GALT1` (`UniProtKB:P15291`, 398 aa): "
        + ", ".join(f"`{k}`=col {site_cols[k]+1} (0-based {site_cols[k]})" for k, _, _ in ANCHOR_SITES)
        + "."
    )
    md.append("")
    md.append(
        "| Protein | Group | Len | Aligned | Disulfide 1 (`C130-C172`) | Disulfide 2 (`C243-C262`) | `DVD` (`D248-V249-D250`) | Gatekeeper (`Y285`) | Catalytic Loop (`W310/E313/D314/D315`) | `Mn2+` Ligand (`H343`) |"
    )
    md.append("|---|---|---:|---:|---|---|---|---|---|---|")
    for acc, label in REVIEWED_PANEL + EXTRA_ORTHOLOGS:
        an = acc_to_an.get(acc)
        if not an:
            continue
        r = next(x for x in leaf_rows if x["an"] == an)
        ds1 = f"{r['C130_tok']} / {r['C172_tok']}"
        ds2 = f"{r['C243_tok']} / {r['C262_tok']}"
        dvd = f"{r['D248_tok']}-{r['V249_tok']}-{r['D250_tok']}"
        gate = f"**{r['Y285_tok']}**"
        wgg = f"{r['W310_tok']} / {r['E313_tok']} / {r['D314_tok']} / {r['D315_tok']}"
        his = f"{r['H343_tok']}"
        md.append(
            f"| `UniProtKB:{acc}` | {label} | {r['seq_len']} | {r['aligned_cols']}/{msa_len} | "
            f"{ds1} | {ds2} | {dvd} | {gate} | {wgg} | {his} |"
        )
    md.append("")

    # Section 4: Per-subfamily conservation of catalytic core & donor-pocket gatekeeper
    md.append("## 4. Subfamily Conservation of Catalytic Core, Disulfides, and Donor-Sugar Gatekeeper")
    md.append("")
    md.append(
        "To prevent alignment gaps on fragmented gene models from being misread as evolutionary losses, "
        "counts are shown both across **all leaves** and restricted to **full-coverage leaves (`>=250/351` "
        "aligned match columns)**."
    )
    md.append("")
    md.append(
        "| Subfamily | All / Full-Cov | `D248`=`D` (All / Full) | `D250`=`D` (All / Full) | Gatekeeper `Y285` Col Distribution (All) | `W310`=`W` (All / Full) | `E313-D314-D315`=`EDD` (All / Full) | `H343`=`H` (All / Full) | `C243-C262`=`CC` (All / Full) |"
    )
    md.append("|---|---|---:|---:|---|---:|---:|---:|---:|")

    total_full = [r for r in leaf_rows if int(r["aligned_cols"]) >= 250]
    for sf in sfs:
        rows = by_sf[sf]
        frows = [r for r in rows if int(r["aligned_cols"]) >= 250]
        n_all, n_full = len(rows), len(frows)

        def fmt_cnt(pred) -> str:
            c_all = sum(pred(r) for r in rows)
            c_f = sum(pred(r) for r in frows)
            return f"{c_all}/{n_all} ({c_f}/{n_full})"

        gate_cnt = Counter(str(r["Y285_res"]) for r in rows)
        gate_str = ", ".join(f"`{k}`:{v}" for k, v in gate_cnt.most_common())
        md.append(
            f"| `PANTHER:{sf}` | {n_all} / {n_full} | "
            f"{fmt_cnt(lambda r: r['D248_res'] == 'D')} | "
            f"{fmt_cnt(lambda r: r['D250_res'] == 'D')} | "
            f"{gate_str} | "
            f"{fmt_cnt(lambda r: r['W310_res'] == 'W')} | "
            f"{fmt_cnt(lambda r: (r['E313_res'], r['D314_res'], r['D315_res']) == ('E', 'D', 'D'))} | "
            f"{fmt_cnt(lambda r: r['H343_res'] == 'H')} | "
            f"{fmt_cnt(lambda r: (r['C243_res'], r['C262_res']) == ('C', 'C'))} |"
        )

    # Family-wide summary row
    n_all, n_full = len(leaf_rows), len(total_full)
    gate_all = Counter(str(r["Y285_res"]) for r in leaf_rows)
    gate_all_str = ", ".join(f"`{k}`:{v}" for k, v in gate_all.most_common())
    md.append(
        f"| **Total `PTHR19300`** | **{n_all} / {n_full}** | "
        f"{sum(r['D248_res'] == 'D' for r in leaf_rows)}/{n_all} ({sum(r['D248_res'] == 'D' for r in total_full)}/{n_full}) | "
        f"{sum(r['D250_res'] == 'D' for r in leaf_rows)}/{n_all} ({sum(r['D250_res'] == 'D' for r in total_full)}/{n_full}) | "
        f"{gate_all_str} | "
        f"{sum(r['W310_res'] == 'W' for r in leaf_rows)}/{n_all} ({sum(r['W310_res'] == 'W' for r in total_full)}/{n_full}) | "
        f"{sum((r['E313_res'], r['D314_res'], r['D315_res']) == ('E', 'D', 'D') for r in leaf_rows)}/{n_all} "
        f"({sum((r['E313_res'], r['D314_res'], r['D315_res']) == ('E', 'D', 'D') for r in total_full)}/{n_full}) | "
        f"{sum(r['H343_res'] == 'H' for r in leaf_rows)}/{n_all} ({sum(r['H343_res'] == 'H' for r in total_full)}/{n_full}) | "
        f"{sum((r['C243_res'], r['C262_res']) == ('C', 'C') for r in leaf_rows)}/{n_all} "
        f"({sum((r['C243_res'], r['C262_res']) == ('C', 'C') for r in total_full)}/{n_full}) |"
    )
    md.append("")

    # Section 5: Donor-sugar gatekeeper partition & convergent switches
    md.append("## 5. Donor-Sugar Gatekeeper Partition (`Tyr285` Column)")
    md.append("")
    md.append(
        "Across `PTHR19300`, column 234 (1-based; 0-based 233, corresponding to `Tyr285` in human `P15291` "
        "and `Tyr289` in bovine `P08037`) cleanly partitions canonical `UDP-Gal`-utilizing clades from "
        "`UDP-GalNAc`-utilizing clades and reveals an independent amphibian `Tyr -> Ile` switch:"
    )
    md.append(
        "- **Vertebrate `B4GALT1` (`SF5`), `B4GALT2` (`SF32`), `B4GALT3` (`SF33`/`SF63`), `B4GALT4` (`SF9`), "
        "and Eumetazoan `B4GALT7` (`SF30`)**: dominated by aromatic **`Tyr` or `Phe`** (`SF5`: 18 `Y`, 2 `F`, "
        "1 `C` in `FELCA M3W6V0`; `SF32`: 20/20 `Y`; `SF33`: 23/23 `Y`; `SF63`: 3/3 `Y`; `SF9`: 22/22 aligned `Y`, "
        "1 N-terminally truncated gap `HORSE A0A9L0TB54`; `SF30`: 20 `Y`, 15 `F`)."
    )
    md.append(
        "- **Vertebrate `B4GALT5` (`SF45`) and `B4GALT6` (`SF47`) (`PANTHER:PTN000446823`, 42 leaves)**: "
        "100% invariant **`Phe`** (`21/21` `F` in `SF45` including `Phe271` in `O43286`; `21/21` `F` in `SF47` "
        "including `Phe265` in `Q9UBX8`), preserving the bulky aromatic ring while removing the phenolic hydroxyl."
    )
    md.append(
        "- **Protostomian `PANTHER:PTN002712064` (`SF57`, `SF46`, `SF48`, 36 leaves)**: predominantly aliphatic "
        "**`Ile` or `Leu`** across nematodes and insects (`SF46`: 3/3 `I` including `G5EGS9` `Ile267`; "
        "nematode `SF57` `PTN008363214`: 3/3 `I` including `Q9GUM2` `Ile257`; insect `SF48` `PTN008363234`: "
        "3/3 `L` including `Q9VAQ8` `Leu217`; insect `SF57` `PTN002712066`: 3/3 `I` including `Q7KN92` `Ile290`), "
        "with lineage-specific `His`/`Phe`/`Tyr`/`Met`/`Asn` variants restricted to multi-copy *Daphnia pulex*, "
        "*Ixodes scapularis*, and *Helobdella robusta* expansions."
    )
    sf62_desc = ", ".join(
        f"`{r['organism']} {r['accession']}` `{r['Y285_tok']}`"
        for r in by_sf["PTHR19300:SF62"]
    )
    md.append(
        f"- **Convergent *Xenopus* `SF62` switch (`PANTHER:PTN009037558`, 4 leaves nested inside `PTN002712056`)**: "
        f"all 4 full-coverage leaves ({sf62_desc}; `270-323/351` aligned cols) carry **`Ile`** "
        "at the `Tyr285` gatekeeper while retaining intact `DVD`, `WGGEDDD`, and `His` catalytic residues, "
        "whereas sister *Xenopus* `SF60` (`PTN009037554`, 3/3 `Tyr`) and `SF5` (`PTN009037564`, 3/3 `Tyr`) "
        "retain canonical `Tyr`."
    )
    md.append("")

    # Section 6: Audit of non-canonical catalytic leaves (genuine clade substitutions vs low-coverage gaps)
    md.append("## 6. Non-Canonical Catalytic-Site Audit: Clade Substitutions vs Truncated Models")
    md.append("")
    noncanon = [
        r
        for r in leaf_rows
        if (
            r["D248_res"],
            r["D250_res"],
            r["W310_res"],
            r["E313_res"],
            r["D314_res"],
            r["D315_res"],
            r["H343_res"],
        )
        != ("D", "D", "W", "E", "D", "D", "H")
    ]
    high_cov_subs = [r for r in noncanon if int(r["aligned_cols"]) >= 250]
    low_cov_or_gap = [r for r in noncanon if int(r["aligned_cols"]) < 250]
    acc_row = {str(r["accession"]): r for r in leaf_rows}
    r_pig = acc_row["A0A287AN73"]
    r_hor = acc_row["A0A9L0S6M6"]
    r_dog = acc_row["A0A8I3NA46"]
    r_chk = acc_row["A0A1L1RXH4"]
    r_ano = acc_row["G1KCZ0"]
    md.append(
        f"Across all {len(leaves)} leaves, **{len(leaves) - len(noncanon)}/{len(leaves)} (87.4%)** preserve "
        f"the complete 7-position catalytic signature (`D248=D`, `D250=D`, `W310=W`, `E313=E`, `D314=D`, "
        f"`D315=D`, `H343=H`). Of the **{len(noncanon)}** remaining leaves:"
    )
    md.append(
        f"- **{len(low_cov_or_gap)} leaves** have `<250/{msa_len}` aligned match columns (mostly N- or "
        "C-terminally truncated draft gene models with `-` gaps at unsequenced exons, plus the divergent "
        "choanoflagellate outgroup `MONBE A9V6J1` at `237/351` cols, which carries `218-DVD-220` and "
        "`274-YWGWGRVGEQY-284` in place of `WGGEDDD` followed by C-terminal `CVCV` repeats, and placozoan "
        "`TRIAD B3SB15` at `219/351` cols with `FNIPH` aligned to `WEDDH`)."
    )
    md.append(
        f"- **{len(high_cov_subs)} full-coverage leaves (`>=250/{msa_len}` aligned cols)** carry genuine "
        "non-gap amino-acid substitutions at one or more catalytic columns, including two coherent "
        "non-human vertebrate clades with coordinated multi-site active-site degeneration:"
    )
    md.append(
        f"  1. **Laurasiatherian `SF34` clade (`PANTHER:PTN001454622`, 3/3 leaves)**: "
        f"`PIG A0A287AN73` ({r_pig['seq_len']} aa, {r_pig['aligned_cols']} cols: "
        f"`{r_pig['D248_tok']}-{r_pig['V249_tok']}-{r_pig['D250_tok']}`, "
        f"`{r_pig['W310_tok']}/{r_pig['E313_tok']}/{r_pig['D314_tok']}/{r_pig['D315_tok']}`, `{r_pig['H343_tok']}`), "
        f"`HORSE A0A9L0S6M6` ({r_hor['seq_len']} aa, {r_hor['aligned_cols']} cols: "
        f"`{r_hor['D248_tok']}-{r_hor['V249_tok']}-{r_hor['D250_tok']}`, `{r_hor['H343_tok']}`), and "
        f"`CANLF A0A8I3NA46` ({r_dog['seq_len']} aa, {r_dog['aligned_cols']} cols: "
        f"`{r_dog['D248_tok']}-{r_dog['V249_tok']}-{r_dog['D250_tok']}`, `{r_dog['D315_tok']}`, `{r_dog['H343_tok']}`) "
        "all lost both `Mn2+` ligands (`DVD -> DVN` and `His -> Glu/Gly`), whereas non-placental `SF34` "
        "(`ORNAN`, `ANOCA`, `XENLA`, `XENTR`, `ORYLA`, `DANRE`, `LEPOC`, 8/8 leaves) retain canonical `DVD/Y/WEDD/H`."
    )
    md.append(
        f"  2. **Saurian `SF42` clade (`PANTHER:PTN001454618`, 2/2 leaves)**: "
        f"`CHICK A0A1L1RXH4` ({r_chk['seq_len']} aa, {r_chk['aligned_cols']} cols: "
        f"`{r_chk['D248_tok']}-{r_chk['V249_tok']}-{r_chk['D250_tok']}`, "
        f"`{r_chk['W310_tok']}/{r_chk['E313_tok']}/{r_chk['D314_tok']}/{r_chk['D315_tok']}`, `{r_chk['H343_tok']}`) and "
        f"`ANOCA G1KCZ0` ({r_ano['seq_len']} aa, {r_ano['aligned_cols']} cols: "
        f"`{r_ano['D248_tok']}-{r_ano['V249_tok']}-{r_ano['D250_tok']}`, "
        f"`{r_ano['W310_tok']}/{r_ano['E313_tok']}/{r_ano['D314_tok']}/{r_ano['D315_tok']}`, `{r_ano['H343_tok']}`) "
        "lost `DVD`, `Trp310`, and `His343`, whereas basal actinopterygian `LEPOC W5M4N6` (380 aa, 323 cols) "
        "retains intact `DID/Y/WEDD/H`."
    )
    md.append("")
    md.append(
        "| Subfamily | Organism | Accession | Len | Aligned | `D248/V249/D250` | Gate (`Y285`) | `W310/E313/D314/D315` | `H343` | Full-Seq `DxD` / `WGGED` |"
    )
    md.append("|---|---|---|---:|---:|---|---|---|---|---|")
    for r in high_cov_subs:
        md.append(
            f"| `PANTHER:{r['subfamily']}` | `{r['organism']}` | `UniProtKB:{r['accession']}` | "
            f"{r['seq_len']} | {r['aligned_cols']}/{msa_len} | "
            f"`{r['D248_tok']}/{r['V249_tok']}/{r['D250_tok']}` | `{r['Y285_tok']}` | "
            f"`{r['W310_tok']}/{r['E313_tok']}/{r['D314_tok']}/{r['D315_tok']}` | `{r['H343_tok']}` | "
            f"{r['full_has_dxd']} / {r['full_has_wgged']} |"
        )
    md.append("")

    # Section 7: Pairwise alignment identity & coverage across the 8 reviewed proteins
    md.append("## 7. Pairwise Match-Column Identity Across the 8 Reviewed Proteins")
    md.append("")
    short_names = [
        ("P15291", "B4GALT1"),
        ("O60909", "B4GALT2"),
        ("O60512", "B4GALT3"),
        ("O60513", "B4GALT4"),
        ("O43286", "B4GALT5"),
        ("Q9UBX8", "B4GALT6"),
        ("Q9UBV7", "B4GALT7"),
        ("Q9GUM2", "bre-4"),
    ]
    header = "| Protein | " + " | ".join(f"`{sym}` (`{acc}`)" for acc, sym in short_names) + " |"
    sep = "|---|" + "|".join("---:" for _ in short_names) + "|"
    md.append(header)
    md.append(sep)
    for acc_a, sym_a in short_names:
        row_a = msa[acc_to_an[acc_a]]
        cells: list[str] = []
        for acc_b, _ in short_names:
            if acc_a == acc_b:
                cells.append("100.0% (`" + str(sum(c != "-" for c in row_a)) + "`)")
            else:
                row_b = msa[acc_to_an[acc_b]]
                st = pairwise_alignment_stats(row_a, row_b)
                cells.append(f"{st.identity * 100:.1f}% (`{st.aligned}`)")
        md.append(f"| **`{sym_a}` (`{acc_a}`)** | " + " | ".join(cells) + " |")
    md.append("")

    (HERE / "RESULTS.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Wrote {HERE / 'survey.tsv'} ({len(leaf_rows)} rows) and {HERE / 'RESULTS.md'}.")


if __name__ == "__main__":
    main()
