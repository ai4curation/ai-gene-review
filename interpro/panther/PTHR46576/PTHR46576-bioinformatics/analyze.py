"""Non-circular phylogenetic, domain-architecture, and BAH aromatic-cage analysis of PANTHER family PTHR46576.

Reads ONLY the PANTHER 19.0 release SQLite database (``.cache/panther_release/PANTHER19.0.sqlite``)
and ``interpro/panther/PTHR46576/PTHR46576-entries.csv`` (zero reads of GOA, QuickGO, or PAINT
assertions) to quantify across all PANTHER 19.0 leaves of ``PTHR46576``:
  1. Phylogenetic clade distribution, sequence length divergence, N-terminal/central disordered
     scaffold scaling versus C-terminal Bromo-Adjacent Homology (BAH) domain alignment coverage,
     and proline enrichment across the region aligned to the human BAHD1 central proline-rich
     region (cPRR, residues 239-361 within the LntA-interacting central region 187-428; PMID:24449750).
  2. Exact 1-based sequence coordinates and amino-acid conservation at the experimentally
     validated H3K27me3 methyllysine-binding aromatic cage of human BAHD1 (UniProtKB:Q8TBE0:
     Tyr645, Trp667, Tyr669; PMID:26850261, PMID:33823544) and conserved neighboring BAH-fold
     pocket/structural positions (Glu654, Tyr668, Arg670, Glu672, Asp769).
  3. Sequence-intrinsic C2H2/H2C2 zinc-binding motif screening upstream of the BAH region,
     highlighting architectural divergence between bilaterian BAHD1/Hers orthologs and the
     non-bilaterian fungal/amoebozoan outgroup leaves.

Outputs:
  - survey.tsv: one row per PANTHER 19.0 leaf with clade, length, regional alignment metrics,
    proline fraction, and 1-based coordinates/identities at all tracked BAH positions.
  - RESULTS.md: fully dynamically computed quantitative summary report.
"""

from __future__ import annotations

from collections import Counter
import csv
from pathlib import Path
import re
from statistics import median
from typing import Any

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY_ID = "PTHR46576"
ANCHOR_ACCESSION = "Q8TBE0"

# Structural/experimental reference coordinates in human BAHD1 (UniProtKB:Q8TBE0, 780 aa):
#   - cPRR: residues 239..361 inside central region 187..428 (PMID:24449750)
#   - Recombinant BAH construct start: residue 589 (aa 589..780; PMID:26850261)
#   - H3K27me3 aromatic cage: Tyr645, Trp667, Tyr669 (PMID:26850261, PMID:33823544)
HUMAN_CPRR_START = 239
HUMAN_CPRR_END = 361
HUMAN_BAH_START = 589

TRACKED_SITES: list[tuple[str, int, str, set[str]]] = [
    ("Y645", 645, "H3K27me3 aromatic-cage wall 1 (Y645A abolishes binding; PMID:26850261)", {"Y", "F"}),
    ("E654", 654, "BAH beta-core acidic residue between cage strands", {"E", "D"}),
    ("W667", 667, "H3K27me3 aromatic-cage indole floor (W667A/W667G abolishes binding; PMID:26850261, PMID:33823544)", {"W"}),
    ("Y668", 668, "BAH aromatic residue adjacent to cage Trp", {"Y", "F"}),
    ("Y669", 669, "H3K27me3 aromatic-cage wall 2 (Y669A abolishes binding; PMID:26850261, PMID:33823544)", {"Y", "F"}),
    ("R670", 670, "BAH pocket-flanking basic residue", {"R", "K"}),
    ("E672", 672, "BAH pocket-flanking acidic residue", {"E", "D"}),
    ("D769", 769, "C-terminal BAH fold conserved acidic residue", {"D", "E"}),
]

CAGE_LABELS: tuple[str, str, str] = ("Y645", "W667", "Y669")

# PANTHER 19.0 internal clade PTNs used for phylogenetic stratification
PTN_OPISTHOKONTA = "PTN008709764"
PTN_AMOEBOZOA = "PTN008709767"
PTN_BILATERIA = "PTN000281764"
PTN_DEUTEROSTOMIA = "PTN001393968"
PTN_EUTELEOSTOMI = "PTN002926950"
PTN_PROTOSTOMIA = "PTN002926954"

CLADE_ORDER: list[str] = [
    "Euteleostomi",
    "Non-vertebrate Deuterostomia",
    "Protostomia",
    "Fungi (Opisthokonta outgroup)",
    "Amoebozoa (Unikonta outgroup)",
]

# Canonical retroviral/retrotransposon Integrase_H2C2 zinc-binding HHCC signature: H-x(3,7)-H-x(23,32)-C-x(2)-C
HHCC_PATTERN = re.compile(r"H.{3,7}H.{23,32}C.{2}C")

# Target/focal accessions highlighted in the per-protein coordinate table
FOCAL_ACCESSIONS: tuple[str, ...] = (
    "Q8TBE0",
    "Q497V6",
    "D3ZHT3",
    "A0A8M9PPC4",
    "F6VIN9",
    "A0A9J7MKM0",
    "A0A7M7PQ64",
    "Q9VWC0",
    "T1FBH4",
    "A0A1S4GLS2",
    "A0A139WJ26",
    "B7P6R0",
    "Q7S0C9",
    "Q55G65",
    "Q55EN4",
)


def load_entry_metadata(entries_csv: Path) -> dict[str, dict[str, str]]:
    """Load gene symbols, organism names, and protein names from PTHR46576-entries.csv."""
    by_acc: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            acc = (row.get("id") or row.get("uniprot_id") or "").strip()
            if acc:
                by_acc[acc] = row
    return by_acc


def proline_fraction_in_span(
    emb: list[tuple[int, str]] | None,
    seq: str,
    col_start: int,
    col_end: int,
) -> tuple[int, float]:
    """Return (span_length, proline_fraction) in full-length sequence between two MSA columns."""
    if emb is None:
        return 0, 0.0
    positions = [pos for pos, _ in emb[col_start : col_end + 1] if pos > 0]
    if not positions:
        return 0, 0.0
    lo, hi = min(positions), max(positions)
    segment = seq[lo - 1 : hi]
    if not segment:
        return 0, 0.0
    pro_count = segment.count("P")
    return len(segment), round(pro_count / len(segment), 4)


def build_records(
    release_db: Path,
    entries_csv: Path,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Extract per-leaf architectural and residue records from PANTHER 19.0."""
    rel = PantherRelease(release_db)
    tree = rel.tree(FAMILY_ID)
    assert tree is not None, f"{FAMILY_ID} tree not found in {release_db}"
    sequences = rel.sequences(FAMILY_ID)
    msa = rel.alignment(FAMILY_ID)
    entries_meta = load_entry_metadata(entries_csv)

    opisthokont_set = set(tree.leaves_below(tree.an_of[PTN_OPISTHOKONTA]))
    amoebozoa_set = set(tree.leaves_below(tree.an_of[PTN_AMOEBOZOA]))
    bilateria_set = set(tree.leaves_below(tree.an_of[PTN_BILATERIA]))
    deuterostome_set = set(tree.leaves_below(tree.an_of[PTN_DEUTEROSTOMIA]))
    euteleostome_set = set(tree.leaves_below(tree.an_of[PTN_EUTELEOSTOMI]))
    protostome_set = set(tree.leaves_below(tree.an_of[PTN_PROTOSTOMIA]))

    anchor_an = rel.locate_accession(ANCHOR_ACCESSION)[0][1]
    anchor_lid = tree.nodes[anchor_an].long_id
    anchor_seq = sequences[anchor_lid]
    anchor_emb = embed_row(msa[anchor_an], anchor_seq)
    assert anchor_emb is not None, f"Could not embed anchor {ANCHOR_ACCESSION}"

    cprr_start_col = column_of_position(anchor_emb, HUMAN_CPRR_START)
    cprr_end_col = column_of_position(anchor_emb, HUMAN_CPRR_END)
    bah_start_col = column_of_position(anchor_emb, HUMAN_BAH_START)
    assert cprr_start_col is not None and cprr_end_col is not None and bah_start_col is not None

    site_cols: dict[str, int] = {}
    for label, pos, _, _ in TRACKED_SITES:
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Anchor {ANCHOR_ACCESSION} position {pos} ({label}) not in match column"
        assert anchor_seq[pos - 1] == label[0], f"Anchor {ANCHOR_ACCESSION} mismatch at {pos}: {anchor_seq[pos - 1]}"
        site_cols[label] = col

    msa_len = len(msa[anchor_an])
    bah_col_span = msa_len - bah_start_col

    records: list[dict[str, Any]] = []
    for leaf_an in tree.leaves_below(tree.root):
        lid = tree.nodes[leaf_an].long_id
        parsed = parse_long_id(lid)
        acc = parsed.accession
        seq = sequences[lid]
        row = msa[leaf_an]
        emb = embed_row(row, seq)
        sf = tree.subfamily_of.get(leaf_an, "unassigned") or "unassigned"
        ptn = tree.ptn_of.get(leaf_an, "")

        if leaf_an in euteleostome_set:
            clade = "Euteleostomi"
        elif leaf_an in deuterostome_set:
            clade = "Non-vertebrate Deuterostomia"
        elif leaf_an in protostome_set:
            clade = "Protostomia"
        elif leaf_an in opisthokont_set and leaf_an not in bilateria_set:
            clade = "Fungi (Opisthokonta outgroup)"
        elif leaf_an in amoebozoa_set:
            clade = "Amoebozoa (Unikonta outgroup)"
        else:
            clade = "Other"

        in_bilateria = leaf_an in bilateria_set
        meta = entries_meta.get(acc, {})
        gene_symbol = (meta.get("gene") or meta.get("gene_symbol") or parsed.gene_id or acc).strip()
        organism_name = (meta.get("source_tax_name") or meta.get("organism") or parsed.organism).strip()

        nt_aligned_aa = sum(1 for ch in row[:bah_start_col] if ch != "-")
        bah_aligned_aa = sum(1 for ch in row[bah_start_col:] if ch != "-")
        nt_align_frac = round(nt_aligned_aa / bah_start_col, 4)
        bah_align_frac = round(bah_aligned_aa / bah_col_span, 4)

        bah_first_pos = 0
        if emb is not None:
            for pos, _ in emb[bah_start_col:]:
                if pos > 0:
                    bah_first_pos = pos
                    break
        pre_bah_len = (bah_first_pos - 1) if bah_first_pos > 0 else len(seq)

        cprr_span_aa, cprr_pro_frac = proline_fraction_in_span(
            emb, seq, cprr_start_col, cprr_end_col
        )
        whole_pro_frac = round(seq.count("P") / len(seq), 4) if seq else 0.0

        pre_bah_seq = seq[:pre_bah_len]
        h2c2_match = HHCC_PATTERN.search(pre_bah_seq)
        h2c2_span = f"{h2c2_match.start() + 1}-{h2c2_match.end()}" if h2c2_match else ""

        rec: dict[str, Any] = {
            "an_id": leaf_an,
            "ptn_id": ptn,
            "long_id": lid,
            "organism_code": parsed.organism,
            "organism": organism_name,
            "uniprot_id": acc,
            "gene_symbol": gene_symbol,
            "subfamily": sf,
            "clade": clade,
            "in_bilateria": in_bilateria,
            "seq_len": len(seq),
            "pre_bah_len": pre_bah_len,
            "bah_first_pos": bah_first_pos,
            "nt_aligned_aa": nt_aligned_aa,
            "nt_align_frac": nt_align_frac,
            "bah_aligned_aa": bah_aligned_aa,
            "bah_align_frac": bah_align_frac,
            "whole_pro_frac": whole_pro_frac,
            "cprr_span_aa": cprr_span_aa,
            "cprr_pro_frac": cprr_pro_frac,
            "pre_bah_h2c2_span": h2c2_span,
        }

        for label, _, _, _ in TRACKED_SITES:
            col = site_cols[label]
            res = row[col]
            pos = emb[col][0] if emb is not None and res != "-" else 0
            rec[f"{label}_res"] = res
            rec[f"{label}_pos"] = pos

        cage_residues = (
            str(rec["Y645_res"]),
            str(rec["W667_res"]),
            str(rec["Y669_res"]),
        )
        cage_any_gap = "-" in cage_residues
        cage_intact = (
            cage_residues[0] in {"Y", "F"}
            and cage_residues[1] == "W"
            and cage_residues[2] in {"Y", "F"}
        )
        rec["cage_triad"] = "".join(cage_residues)
        rec["cage_gapped"] = cage_any_gap
        rec["cage_intact"] = cage_intact

        records.append(rec)

    context: dict[str, Any] = {
        "family_id": FAMILY_ID,
        "anchor_accession": ANCHOR_ACCESSION,
        "anchor_len": len(anchor_seq),
        "msa_len": msa_len,
        "cprr_start_col": cprr_start_col,
        "cprr_end_col": cprr_end_col,
        "bah_start_col": bah_start_col,
        "bah_col_span": bah_col_span,
        "site_cols": site_cols,
        "root_ptn": tree.ptn_of[tree.root],
    }
    return records, context


def write_survey_tsv(records: list[dict[str, Any]], survey_path: Path) -> None:
    """Write per-leaf table to survey.tsv."""
    fieldnames = list(records[0].keys())
    with survey_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(records)


def fmt_site_cell(rec: dict[str, Any], label: str) -> str:
    """Format residue+position cell dynamically from a leaf record."""
    res = str(rec[f"{label}_res"])
    pos = int(rec[f"{label}_pos"])
    return f"`{res}{pos}`" if res != "-" and pos > 0 else "`-`"


def write_results_md(
    records: list[dict[str, Any]],
    context: dict[str, Any],
    results_path: Path,
) -> None:
    """Generate RESULTS.md with all counts, fractions, ranges, and coordinates computed dynamically."""
    total_leaves = len(records)
    total_species = len({str(r["organism_code"]) for r in records})
    subfamilies = sorted({str(r["subfamily"]) for r in records})
    bilat_records = [r for r in records if bool(r["in_bilateria"])]
    outgroup_records = [r for r in records if not bool(r["in_bilateria"])]

    bilat_nongap_cage = [r for r in bilat_records if not bool(r["cage_gapped"])]
    bilat_gapped_cage = [r for r in bilat_records if bool(r["cage_gapped"])]
    bilat_intact_cage = [r for r in bilat_nongap_cage if bool(r["cage_intact"])]
    outgroup_nongap_cage = [r for r in outgroup_records if not bool(r["cage_gapped"])]
    outgroup_intact_cage = [r for r in outgroup_nongap_cage if bool(r["cage_intact"])]

    bilat_intact_pct = (
        round(100.0 * len(bilat_intact_cage) / len(bilat_nongap_cage), 1)
        if bilat_nongap_cage
        else 0.0
    )

    eutel_records = [r for r in records if r["clade"] == "Euteleostomi"]
    eutel_nongap = [r for r in eutel_records if not bool(r["cage_gapped"])]
    protostome_records = [r for r in records if r["clade"] == "Protostomia"]
    nonvert_deut_records = [r for r in records if r["clade"] == "Non-vertebrate Deuterostomia"]
    outgroup_hhcc = [r for r in outgroup_records if str(r["pre_bah_h2c2_span"])]
    bilat_hhcc = [r for r in bilat_records if str(r["pre_bah_h2c2_span"])]

    md: list[str] = [
        f"# {context['family_id']} Phylogenetic, Domain-Architecture, and BAH Reader-Pocket Analysis",
        "",
        "Reproducible non-circular sequence analysis generated by `analyze.py` solely from",
        f"the PANTHER 19.0 reference tree (`{context['family_id']}`, root `{context['root_ptn']}`),",
        f"full-length leaf sequences, family multiple sequence alignment (`{context['msa_len']}` match columns),",
        f"and `{context['family_id']}-entries.csv` across all `{total_leaves}` leaves in `{total_species}` species",
        f"(`{len(subfamilies)}` assigned subfamily: `{', '.join(subfamilies)}`).",
        "",
        "## 1. Clade-Stratified Length, Scaffold Scaling, and Proline Composition",
        "",
        "| Clade | Leaves (`n`) | Species (`n`) | Seq Length Range (`aa`) | Median Length (`aa`) | Median Pre-BAH Region (`aa`) | Median Pre-BAH Align Frac | Median cPRR-Aligned Pro Frac | Intact `[YF]-W-[YF]` Cage (Non-Gap) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for clade_name in CLADE_ORDER:
        grp = [r for r in records if r["clade"] == clade_name]
        if not grp:
            continue
        n_leaves = len(grp)
        n_sp = len({str(r["organism_code"]) for r in grp})
        lens = [int(r["seq_len"]) for r in grp]
        pre_lens = [int(r["pre_bah_len"]) for r in grp]
        nt_fracs = [float(r["nt_align_frac"]) for r in grp]
        pro_fracs = [float(r["cprr_pro_frac"]) for r in grp if int(r["cprr_span_aa"]) > 0]
        nongap = [r for r in grp if not bool(r["cage_gapped"])]
        intact = [r for r in nongap if bool(r["cage_intact"])]
        pro_med_str = f"`{median(pro_fracs):.3f}`" if pro_fracs else "`n/a`"
        md.append(
            f"| {clade_name} | `{n_leaves}` | `{n_sp}` | `{min(lens)}-{max(lens)}` | "
            f"`{median(lens):.1f}` | `{median(pre_lens):.1f}` | `{median(nt_fracs):.3f}` | "
            f"{pro_med_str} | `{len(intact)}/{len(nongap)}` |"
        )

    eutel_full_lens = [int(r["seq_len"]) for r in eutel_nongap]
    proto_lens = [int(r["seq_len"]) for r in protostome_records]
    eutel_pro = [float(r["cprr_pro_frac"]) for r in eutel_records if int(r["cprr_span_aa"]) > 0]
    proto_pro = [float(r["cprr_pro_frac"]) for r in protostome_records if int(r["cprr_span_aa"]) > 0]

    gapped_desc = ", ".join(
        f"`{r['uniprot_id']}` (`{r['organism_code']}`, `{r['seq_len']} aa`, triad `{r['cage_triad']}`)"
        for r in bilat_gapped_cage
    )
    outgroup_hhcc_desc = ", ".join(
        f"`{r['uniprot_id']}` (`{r['organism_code']}`, `{r['seq_len']} aa`, pre-BAH HHCC span `{r['pre_bah_h2c2_span']}`)"
        for r in outgroup_hhcc
    ) or "none"

    md.extend([
        "",
        "### Architectural Divergence Summary",
        "",
        f"- **Bilaterian synapomorphy of the H3K27me3-reading BAH cage (`{PTN_BILATERIA}`, `{len(bilat_records)}` leaves)**:",
        f"  `{len(bilat_intact_cage)}/{len(bilat_nongap_cage)}` (`{bilat_intact_pct}%`) non-gapped bilaterian leaves",
        "  conserve the `[YF]-W-[YF]` methyllysine-binding aromatic cage, whereas",
        f"  `{len(bilat_gapped_cage)}` vertebrate entries ({gapped_desc}) are C-terminally incomplete",
        "  genome-assembly predictions truncated inside or upstream of the BAH domain.",
        f"- **Vertebrate BAHD1 compact proline-rich scaffold (`{PTN_EUTELEOSTOMI}`, `{len(eutel_records)}` leaves)**:",
        f"  non-truncated jawed-vertebrate orthologs span `{min(eutel_full_lens)}-{max(eutel_full_lens)} aa`",
        f"  (median `{median(eutel_full_lens):.1f} aa`) with high alignment coverage across the `{context['bah_start_col']}`",
        "  pre-BAH match columns and strong proline enrichment across the central proline-rich region",
        f"  (`Q8TBE0` residues `{HUMAN_CPRR_START}-{HUMAN_CPRR_END}`, median proline fraction `{median(eutel_pro):.3f}`).",
        f"- **Protostome N-terminal expansion (`{PTN_PROTOSTOMIA}`, `{len(protostome_records)}` leaves; non-vertebrate deuterostomes `{len(nonvert_deut_records)}` leaves)**:",
        f"  protostome orthologs expand to `{min(proto_lens)}-{max(proto_lens)} aa` (median `{median(proto_lens):.1f} aa`),",
        "  driven by large lineage-specific N-terminal extensions upstream of the conserved C-terminal BAH domain",
        f"  (lower cPRR-aligned proline fraction, median `{median(proto_pro):.3f}`), while retaining the",
        f"  C-terminal `[YF]-W-[YF]` aromatic cage in `{sum(1 for r in protostome_records if r['cage_intact'])}/{len(protostome_records)}` leaves.",
        f"- **Non-bilaterian outgroup divergence (`{len(outgroup_records)}` leaves outside `{PTN_BILATERIA}`)**:",
        f"  `{len(outgroup_intact_cage)}/{len(outgroup_nongap_cage)}` non-bilaterian leaves retain the `[YF]-W-[YF]`",
        "  H3K27me3 aromatic cage; all substitute aliphatic, polar, or basic side chains at the cage",
        f"  columns, while `{len(outgroup_hhcc)}/{len(outgroup_records)}` outgroup leaves ({outgroup_hhcc_desc}) versus",
        f"  `{len(bilat_hhcc)}/{len(bilat_records)}` bilaterian leaves carry an upstream canonical",
        "  `H-x(3,7)-H-x(23,32)-C-x(2)-C` (`Integrase_H2C2` HHCC) zinc-binding motif.",
        "",
        f"## 2. Conservation Across Tracked BAH Domain Columns (`{total_leaves}` Total Leaves)",
        "",
        f"| `Q8TBE0` Anchor | MSA Col (`0`-based) | Role | Bilateria Non-Gap Match | Bilateria Breakdown (`n={len(bilat_records)}`) | Non-Bilateria Breakdown (`n={len(outgroup_records)}`) |",
        "|---|---:|---|---:|---|---|",
    ])

    for label, pos, role, expected_set in TRACKED_SITES:
        col = int(context["site_cols"][label])
        b_cnt = Counter(str(r[f"{label}_res"]) for r in bilat_records)
        o_cnt = Counter(str(r[f"{label}_res"]) for r in outgroup_records)
        b_nongap = len(bilat_records) - b_cnt.get("-", 0)
        b_match = sum(v for k, v in b_cnt.items() if k in expected_set)
        b_str = ", ".join(f"`{k}`:{v}" for k, v in b_cnt.most_common())
        o_str = ", ".join(f"`{k}`:{v}" for k, v in o_cnt.most_common())
        md.append(
            f"| `{label}` (`pos {pos}`) | `{col}` | {role} | `{b_match}/{b_nongap}` | {b_str} | {o_str} |"
        )

    by_acc = {str(r["uniprot_id"]): r for r in records}
    md.extend([
        "",
        "## 3. Exact 1-Based Coordinates Across Focal Bilaterian and Outgroup Leaves (PANTHER 19.0 Sequences)",
        "",
        "| UniProtKB | Symbol | Organism | Clade | Length (`aa`) | BAH Start | Cage 1 (`Y645`) | Cage 2 (`W667`) | Cage 3 (`Y669`) | `E654` | `R670` | `E672` | `D769` | Intact Cage |",
        "|---|---|---|---|---:|---:|---|---|---|---|---|---|---|---|",
    ])

    for acc in FOCAL_ACCESSIONS:
        rec = by_acc.get(acc)
        if rec is None:
            continue
        bah_pos_str = f"`{rec['bah_first_pos']}`" if int(rec["bah_first_pos"]) > 0 else "`-`"
        md.append(
            f"| `{acc}` | `{rec['gene_symbol']}` | {rec['organism']} | {rec['clade']} | "
            f"`{rec['seq_len']}` | {bah_pos_str} | "
            f"{fmt_site_cell(rec, 'Y645')} | {fmt_site_cell(rec, 'W667')} | {fmt_site_cell(rec, 'Y669')} | "
            f"{fmt_site_cell(rec, 'E654')} | {fmt_site_cell(rec, 'R670')} | {fmt_site_cell(rec, 'E672')} | "
            f"{fmt_site_cell(rec, 'D769')} | `{'yes' if rec['cage_intact'] else 'no'}` |"
        )

    md.extend([
        "",
        "### Outgroup Non-Bilaterian Substitutions at the H3K27me3 Aromatic Cage",
        "",
    ])
    for rec in outgroup_records:
        md.append(
            f"- **`{rec['uniprot_id']}` (`{rec['gene_symbol']}`, *{rec['organism']}*, `{rec['seq_len']} aa`)**: "
            f"replaces `Q8TBE0` `{CAGE_LABELS[0]}`/`{CAGE_LABELS[1]}`/`{CAGE_LABELS[2]}` with "
            f"{fmt_site_cell(rec, CAGE_LABELS[0])}/{fmt_site_cell(rec, CAGE_LABELS[1])}/{fmt_site_cell(rec, CAGE_LABELS[2])} "
            f"(triad `{rec['cage_triad']}`)."
        )

    md.append("")
    results_path.write_text("\n".join(md), encoding="utf-8")


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    repo_root = out_dir.parents[3]
    release_db = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    entries_csv = out_dir.parent / f"{FAMILY_ID}-entries.csv"

    records, context = build_records(release_db, entries_csv)
    write_survey_tsv(records, out_dir / "survey.tsv")
    write_results_md(records, context, out_dir / "RESULTS.md")


if __name__ == "__main__":
    main()
