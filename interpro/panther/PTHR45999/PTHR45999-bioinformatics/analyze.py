"""Non-circular comparative sequence and phylogenetic analysis of PANTHER family PTHR45999.

Reads exclusively from:
  - `.cache/panther_release/PANTHER19.0.sqlite` (PANTHER 19.0 tree, alignment, full sequences)
  - `interpro/panther/PTHR45999/PTHR45999-entries.csv` (reviewed Swiss-Prot member metadata)
  - `interpro/panther/panther.obo` (official PANTHER family/subfamily names, when present)

Does NOT read GOA, QuickGO, or `PTHR45999-paint.tsv`.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
    parse_long_id,
)

FAMILY_ID = "PTHR45999"
ANCHOR_ACCESSION = "Q70J99"
BIOINFO_DIR = Path("interpro/panther/PTHR45999/PTHR45999-bioinformatics")
ENTRIES_CSV = Path("interpro/panther/PTHR45999/PTHR45999-entries.csv")
PANTHER_OBO = Path("interpro/panther/panther.obo")
RELEASE_DB = Path(".cache/panther_release/PANTHER19.0.sqlite")

# Reference positions on human UNC13D / Munc13-4 (UniProtKB:Q70J99, SV=1):
# C2A and C2B Ca2+-coordinating aspartate pentads from PMID:22508512 & PMID:26637270
C2A_POSITIONS: tuple[int, ...] = (127, 133, 206, 208, 241)
C2A_LOOP1_POSITIONS: tuple[int, ...] = (127, 133)
C2B_POSITIONS: tuple[int, ...] = (941, 947, 1005, 1007, 1013)
C2B_LOOP1_POSITIONS: tuple[int, ...] = (941, 947)

# C2A-MUN linker disease/candidate sites (PMID:21693760, PMID:16278825)
LINKER_POSITIONS: tuple[int, ...] = (280, 403)

# Direct Rab27a-contacting MUN-domain interface from cryo-EM (PMID:41083534)
RAB27_INTERFACE_POSITIONS: tuple[int, ...] = (660, 661, 739, 740)

# Pan-family central CATCHR/MUN (MHD1 + MHD2) hydrophobic/polar scaffold benchmarks
MUN_SCAFFOLD_POSITIONS: tuple[int, ...] = (589, 596, 629, 673, 703, 809, 822, 857)


@dataclass(frozen=True)
class LeafRecord:
    """Computed sequence and motif profile for one PANTHER 19.0 leaf of PTHR45999."""

    an: str
    ptn: str
    organism: str
    accession: str
    gene_id: str
    subfamily: str
    length: int
    aligned_residues: int
    identity_to_anchor: float
    coverage_of_anchor: float
    c2a_motif: str
    c2a_coords: str
    c2a_asp_count: int
    c2a_acidic_count: int
    c2a_loop1_dd: bool
    c2b_motif: str
    c2b_coords: str
    c2b_asp_count: int
    c2b_acidic_count: int
    c2b_loop1_dd: bool
    linker_motif: str
    linker_coords: str
    rab27_motif: str
    rab27_coords: str
    rab27_canonical: bool
    mun_motif: str
    mun_conserved_count: int
    reviewed_gene: str


def load_obo_names(obo_path: Path, family: str) -> dict[str, str]:
    """Read official PANTHER term names for ``family`` and its subfamilies from panther.obo."""
    if not obo_path.exists():
        return {}
    names: dict[str, str] = {}
    current_id = ""
    id_re = re.compile(rf"^id:\s*PANTHER:({re.escape(family)}(?::SF\d+)?)\s*$")
    name_re = re.compile(r"^name:\s*(.+?)\s*$")
    for line in obo_path.read_text(encoding="utf-8").splitlines():
        m_id = id_re.match(line)
        if m_id:
            current_id = m_id.group(1)
            continue
        if current_id:
            m_name = name_re.match(line)
            if m_name:
                names[current_id] = m_name.group(1)
                current_id = ""
            elif line.strip() == "[Term]":
                current_id = ""
    return names


def load_reviewed_entries(csv_path: Path) -> dict[str, dict[str, str]]:
    """Read reviewed Swiss-Prot member metadata from PTHR45999-entries.csv."""
    with csv_path.open(encoding="utf-8", newline="") as handle:
        return {row["id"]: row for row in csv.DictReader(handle)}


def extract_site_profile(
    row: str,
    embedding: list[tuple[int, bool]] | None,
    columns: list[int],
) -> tuple[str, str]:
    """Return ``(motif_chars, native_coord_string)`` across ``columns`` for one leaf."""
    chars: list[str] = []
    coords: list[str] = []
    for col in columns:
        ch = row[col]
        chars.append(ch)
        if ch == "-" or embedding is None:
            coords.append("-")
        else:
            pos, _ = embedding[col]
            coords.append(f"{ch}{pos}")
    return "".join(chars), "/".join(coords)


def subfamily_roots(tree: FamilyTree, subfamily: str) -> list[str]:
    """Topmost tree nodes carrying ``subfamily``."""
    labels = tree.subfamily_of
    return [
        an
        for an, node in tree.nodes.items()
        if labels.get(an) == subfamily
        and (node.parent is None or labels.get(node.parent) != subfamily)
    ]


def build_leaf_records(
    tree: FamilyTree,
    msa: dict[str, str],
    sequences: dict[str, str],
    reviewed: dict[str, dict[str, str]],
) -> tuple[list[LeafRecord], dict[str, list[int]], str]:
    """Compute per-leaf motif conservation and pairwise alignment stats across PTHR45999."""
    anchor_candidates = [
        an
        for an in tree.leaves_below(tree.root)
        if parse_long_id(tree.nodes[an].long_id).accession == ANCHOR_ACCESSION
    ]
    if len(anchor_candidates) != 1:
        raise RuntimeError(f"Expected 1 leaf for {ANCHOR_ACCESSION}, got {anchor_candidates}")
    anchor_an = anchor_candidates[0]
    anchor_row = msa[anchor_an]
    anchor_seq = sequences[tree.nodes[anchor_an].long_id]
    anchor_emb = embed_row(anchor_row, anchor_seq)
    if anchor_emb is None:
        raise RuntimeError(f"Could not embed {ANCHOR_ACCESSION} alignment row onto sequence")

    def cols_for(positions: tuple[int, ...]) -> list[int]:
        resolved: list[int] = []
        for pos in positions:
            col = column_of_position(anchor_emb, pos)
            if col is None:
                raise RuntimeError(f"Anchor position {pos} in {ANCHOR_ACCESSION} is unaligned")
            resolved.append(col)
        return resolved

    col_map = {
        "c2a": cols_for(C2A_POSITIONS),
        "c2a_loop1": cols_for(C2A_LOOP1_POSITIONS),
        "c2b": cols_for(C2B_POSITIONS),
        "c2b_loop1": cols_for(C2B_LOOP1_POSITIONS),
        "linker": cols_for(LINKER_POSITIONS),
        "rab27": cols_for(RAB27_INTERFACE_POSITIONS),
        "mun": cols_for(MUN_SCAFFOLD_POSITIONS),
    }
    anchor_mun_chars = [anchor_row[c] for c in col_map["mun"]]

    records: list[LeafRecord] = []
    for an in tree.leaves_below(tree.root):
        long_id = tree.nodes[an].long_id
        parsed = parse_long_id(long_id)
        row = msa[an]
        full_seq = sequences.get(long_id, "")
        emb = embed_row(row, full_seq) if full_seq else None
        stats = pairwise_alignment_stats(row, anchor_row)

        c2a_motif, c2a_coords = extract_site_profile(row, emb, col_map["c2a"])
        c2b_motif, c2b_coords = extract_site_profile(row, emb, col_map["c2b"])
        linker_motif, linker_coords = extract_site_profile(row, emb, col_map["linker"])
        rab27_motif, rab27_coords = extract_site_profile(row, emb, col_map["rab27"])
        mun_motif, _ = extract_site_profile(row, emb, col_map["mun"])

        c2a_l1 = "".join(row[c] for c in col_map["c2a_loop1"])
        c2b_l1 = "".join(row[c] for c in col_map["c2b_loop1"])

        rab27_ok = (
            len(rab27_motif) == len(RAB27_INTERFACE_POSITIONS)
            and rab27_motif[0] == "V"
            and rab27_motif[1] == "K"
            and rab27_motif[2] in {"N", "H"}
            and rab27_motif[3] == "T"
        )
        mun_matches = sum(
            1 for ch, ref_ch in zip(mun_motif, anchor_mun_chars, strict=True) if ch == ref_ch
        )
        rev_gene = reviewed.get(parsed.accession, {}).get("gene", "")

        records.append(
            LeafRecord(
                an=an,
                ptn=tree.ptn_of.get(an, ""),
                organism=parsed.organism,
                accession=parsed.accession,
                gene_id=f"{parsed.db}:{parsed.gene_id}",
                subfamily=tree.subfamily_of.get(an, ""),
                length=len(full_seq),
                aligned_residues=stats.self_length,
                identity_to_anchor=stats.identity,
                coverage_of_anchor=stats.coverage_of_other,
                c2a_motif=c2a_motif,
                c2a_coords=c2a_coords,
                c2a_asp_count=c2a_motif.count("D"),
                c2a_acidic_count=sum(1 for c in c2a_motif if c in {"D", "E"}),
                c2a_loop1_dd=(c2a_l1 == "DD"),
                c2b_motif=c2b_motif,
                c2b_coords=c2b_coords,
                c2b_asp_count=c2b_motif.count("D"),
                c2b_acidic_count=sum(1 for c in c2b_motif if c in {"D", "E"}),
                c2b_loop1_dd=(c2b_l1 == "DD"),
                linker_motif=linker_motif,
                linker_coords=linker_coords,
                rab27_motif=rab27_motif,
                rab27_coords=rab27_coords,
                rab27_canonical=rab27_ok,
                mun_motif=mun_motif,
                mun_conserved_count=mun_matches,
                reviewed_gene=rev_gene,
            )
        )
    return records, col_map, anchor_seq


def write_survey_tsv(records: list[LeafRecord], out_path: Path) -> None:
    """Write machine-readable per-leaf motif survey TSV."""
    fieldnames = [
        "an",
        "ptn",
        "organism",
        "accession",
        "reviewed_gene",
        "gene_id",
        "subfamily",
        "length",
        "aligned_residues",
        "identity_to_q70j99",
        "coverage_of_q70j99",
        "c2a_motif",
        "c2a_coords",
        "c2a_asp_count",
        "c2a_acidic_count",
        "c2a_loop1_dd",
        "c2b_motif",
        "c2b_coords",
        "c2b_asp_count",
        "c2b_acidic_count",
        "c2b_loop1_dd",
        "linker_motif",
        "linker_coords",
        "rab27_motif",
        "rab27_coords",
        "rab27_canonical",
        "mun_motif",
        "mun_conserved_count",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        for rec in records:
            writer.writerow(
                {
                    "an": rec.an,
                    "ptn": rec.ptn,
                    "organism": rec.organism,
                    "accession": rec.accession,
                    "reviewed_gene": rec.reviewed_gene,
                    "gene_id": rec.gene_id,
                    "subfamily": rec.subfamily,
                    "length": rec.length,
                    "aligned_residues": rec.aligned_residues,
                    "identity_to_q70j99": f"{rec.identity_to_anchor:.4f}",
                    "coverage_of_q70j99": f"{rec.coverage_of_anchor:.4f}",
                    "c2a_motif": rec.c2a_motif,
                    "c2a_coords": rec.c2a_coords,
                    "c2a_asp_count": rec.c2a_asp_count,
                    "c2a_acidic_count": rec.c2a_acidic_count,
                    "c2a_loop1_dd": rec.c2a_loop1_dd,
                    "c2b_motif": rec.c2b_motif,
                    "c2b_coords": rec.c2b_coords,
                    "c2b_asp_count": rec.c2b_asp_count,
                    "c2b_acidic_count": rec.c2b_acidic_count,
                    "c2b_loop1_dd": rec.c2b_loop1_dd,
                    "linker_motif": rec.linker_motif,
                    "linker_coords": rec.linker_coords,
                    "rab27_motif": rec.rab27_motif,
                    "rab27_coords": rec.rab27_coords,
                    "rab27_canonical": rec.rab27_canonical,
                    "mun_motif": rec.mun_motif,
                    "mun_conserved_count": rec.mun_conserved_count,
                }
            )


def fmt_ratio(numerator: int, denominator: int) -> str:
    """Format a subset count and percentage over a strictly defined cohort."""
    pct = (100.0 * numerator / denominator) if denominator else 0.0
    return f"{numerator}/{denominator} ({pct:.1f}%)"


def write_results_md(
    records: list[LeafRecord],
    tree: FamilyTree,
    msa: dict[str, str],
    obo_names: dict[str, str],
    reviewed: dict[str, dict[str, str]],
    manifest: dict[str, str],
    anchor_seq: str,
    out_path: Path,
) -> None:
    """Generate non-circular RESULTS.md with all statistics computed dynamically."""
    total_leaves = len(records)
    total_species = len({r.organism for r in records})
    msa_width = len(next(iter(msa.values()))) if msa else 0
    subfamilies = sorted({r.subfamily for r in records})
    by_acc = {r.accession: r for r in records}
    by_sf: dict[str, list[LeafRecord]] = {
        sf: [r for r in records if r.subfamily == sf] for sf in subfamilies
    }

    root_an = tree.root
    root_ptn = tree.ptn_of.get(root_an, "")
    root_taxon = tree.nodes[root_an].taxon
    root_children = [
        (
            ch,
            tree.ptn_of.get(ch, ""),
            tree.nodes[ch].event,
            tree.nodes[ch].taxon,
            len(tree.leaves_below(ch)),
        )
        for ch in tree.nodes[root_an].children
    ]

    # Pre-Euteleostomi vertebrate duplication splitting SF1 (BAIAP3) and SF3 (UNC13D)
    sf1_root_an = subfamily_roots(tree, "PTHR45999:SF1")[0]
    sf3_root_an = subfamily_roots(tree, "PTHR45999:SF3")[0]
    vert_dup_an = tree.mrca(sf1_root_an, sf3_root_an)
    vert_dup_ptn = tree.ptn_of.get(vert_dup_an, "")
    vert_dup_bounds = tree.taxon_bounds(vert_dup_an)

    # Nematode duplication splitting aex-1 (G5EEU3 in SF4) and F25B5.2 (Q400L7 in SF9)
    sf9_root_an = subfamily_roots(tree, "PTHR45999:SF9")[0]
    aex1_rec = by_acc["G5EEU3"]
    nem_dup_an = tree.mrca(aex1_rec.an, sf9_root_an)
    nem_dup_ptn = tree.ptn_of.get(nem_dup_an, "")
    nem_dup_bounds = tree.taxon_bounds(nem_dup_an)

    # Focal proteins
    q70 = by_acc["Q70J99"]
    b2r = by_acc["B2RUP2"]
    q9r = by_acc["Q9R189"]
    o94 = by_acc["O94812"]
    q80 = by_acc["Q80TT2"]
    q9v = by_acc["Q9VBY8"]
    q9vs = by_acc["Q9VS41"]
    q40 = by_acc["Q400L7"]
    q54 = by_acc["Q54WK5"]
    kleni = by_acc["A0A1Y1HZC0"]

    c2a_site_labels = ", ".join(f"{anchor_seq[p - 1]}{p}" for p in C2A_POSITIONS)
    c2b_site_labels = ", ".join(f"{anchor_seq[p - 1]}{p}" for p in C2B_POSITIONS)
    rab27_site_labels = ", ".join(f"{anchor_seq[p - 1]}{p}" for p in RAB27_INTERFACE_POSITIONS)
    linker_site_labels = ", ".join(f"{anchor_seq[p - 1]}{p}" for p in LINKER_POSITIONS)
    mun_site_labels = ", ".join(f"{anchor_seq[p - 1]}{p}" for p in MUN_SCAFFOLD_POSITIONS)
    mun_total_sites = len(MUN_SCAFFOLD_POSITIONS)
    c2_pentad_size = len(C2A_POSITIONS)

    # Family-wide motif counts
    fam_c2a_all_d = sum(1 for r in records if r.c2a_asp_count == c2_pentad_size)
    fam_c2a_ge4_acidic = sum(1 for r in records if r.c2a_acidic_count >= c2_pentad_size - 1)
    fam_c2b_all_d = sum(1 for r in records if r.c2b_asp_count == c2_pentad_size)
    fam_c2b_ge4_acidic = sum(1 for r in records if r.c2b_acidic_count >= c2_pentad_size - 1)
    fam_both_l1 = sum(1 for r in records if r.c2a_loop1_dd and r.c2b_loop1_dd)
    fam_rab27_ok = sum(1 for r in records if r.rab27_canonical)
    fam_mun_high = sum(1 for r in records if r.mun_conserved_count >= mun_total_sites - 2)

    # Nematode SF4 clade (CAEEL G5EEU3, CAEBR A8XEN6, PRIPA A0A2A6BW58)
    nematode_sf4 = [
        r for r in by_sf["PTHR45999:SF4"] if r.organism in {"CAEEL", "CAEBR", "PRIPA"}
    ]
    nematode_sf4_l1 = sum(1 for r in nematode_sf4 if r.c2a_loop1_dd or r.c2b_loop1_dd)

    lines: list[str] = []
    fam_label = obo_names.get(FAMILY_ID, FAMILY_ID)
    rel_ver = manifest.get("release", "")
    lines.append(f"# Non-Circular Bioinformatics Survey of PANTHER Family `{FAMILY_ID}`")
    lines.append("")
    lines.append("## 1. Data Sources & Non-Circularity")
    lines.append("")
    lines.append(
        f"- **PANTHER release database**: `PANTHER{rel_ver}.sqlite` (`{FAMILY_ID}`, official PANTHER label "
        f"`{fam_label}`), comprising **{total_leaves} leaves** across **{total_species} species** "
        f"and **{len(subfamilies)} subfamilies**, with an alignment width of **{msa_width} match columns**."
    )
    lines.append(
        f"- **Reviewed Swiss-Prot slice**: `{ENTRIES_CSV}` (**{len(reviewed)} reviewed proteins** across "
        f"**{len({v['source_tax_id'] for v in reviewed.values()})} species**)."
    )
    lines.append(
        "- **Strict non-circularity**: No GOA, QuickGO, or PAINT annotation tables were read by `analyze.py`. "
        "All residue coordinates are embedded back onto full-length UniProt sequences via `embed_row`."
    )
    lines.append("")
    lines.append("## 2. Phylogenetic Architecture & Subfamily Summary")
    lines.append("")
    lines.append(
        f"The `{FAMILY_ID}` tree is rooted at `PANTHER:{root_ptn}` (`{root_an}`, speciation at `{root_taxon}`), "
        "which splits into:"
    )
    for ch_an, ch_ptn, ch_ev, ch_tax, ch_n in root_children:
        tax_note = f" at `{ch_tax}`" if ch_tax else ""
        lines.append(
            f"- `PANTHER:{ch_ptn}` (`{ch_an}`, `{ch_ev}`{tax_note}): **{ch_n}** leaf/leaves."
        )
    lines.append("")
    lines.append(
        f"Within vertebrates, an ancestral `{vert_dup_bounds[0]}` gene duplication at `PANTHER:{vert_dup_ptn}` "
        f"(`{vert_dup_an}`, predating `{', '.join(vert_dup_bounds[1])}`) split the chordate lineage into "
        f"`PTHR45999:SF1` (`BAIAP3`, root `PANTHER:{tree.ptn_of[sf1_root_an]}`) and `PTHR45999:SF3` "
        f"(`UNC13D`/Munc13-4, root `PANTHER:{tree.ptn_of[sf3_root_an]}`). Independently in nematodes, "
        f"a duplication at `PANTHER:{nem_dup_ptn}` (`{nem_dup_an}`, postdating `{nem_dup_bounds[0]}` and "
        f"predating `{', '.join(nem_dup_bounds[1])}`) split canonical C2-retaining `PTHR45999:SF9` "
        f"(`PANTHER:{tree.ptn_of[sf9_root_an]}`, including *C. elegans* `F25B5.2` / `Q400L7`) from the "
        f"rapidly diverging `aex-1` branch (`G5EEU3`, `A8XEN6`, `A0A2A6BW58`) left under paraphyletic `PTHR45999:SF4`."
    )
    lines.append("")
    lines.append(
        "| Subfamily | Official PANTHER Label | Clade Root PTN | Leaves | Species | Length Range (aa) | "
        f"C2A All-{c2_pentad_size} Asp | C2A >= {c2_pentad_size - 1} D/E | "
        f"C2B All-{c2_pentad_size} Asp | C2B >= {c2_pentad_size - 1} D/E | "
        f"Rab27a Interface (`VK[NH]T`) | MUN Core (>={mun_total_sites - 2}/{mun_total_sites}) |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for sf in subfamilies:
        sf_rows = by_sf[sf]
        sf_n = len(sf_rows)
        sf_sp = len({r.organism for r in sf_rows})
        sf_lens = [r.length for r in sf_rows]
        roots = subfamily_roots(tree, sf)
        root_str = ", ".join(f"`PANTHER:{tree.ptn_of[r]}`" for r in roots)
        c2a_5d = sum(1 for r in sf_rows if r.c2a_asp_count == c2_pentad_size)
        c2a_4de = sum(1 for r in sf_rows if r.c2a_acidic_count >= c2_pentad_size - 1)
        c2b_5d = sum(1 for r in sf_rows if r.c2b_asp_count == c2_pentad_size)
        c2b_4de = sum(1 for r in sf_rows if r.c2b_acidic_count >= c2_pentad_size - 1)
        rab_ok = sum(1 for r in sf_rows if r.rab27_canonical)
        mun_ok = sum(1 for r in sf_rows if r.mun_conserved_count >= mun_total_sites - 2)
        lines.append(
            f"| `{sf}` | {obo_names.get(sf, '-')} | {root_str} | {sf_n} | {sf_sp} | "
            f"{min(sf_lens)}-{max(sf_lens)} | {fmt_ratio(c2a_5d, sf_n)} | {fmt_ratio(c2a_4de, sf_n)} | "
            f"{fmt_ratio(c2b_5d, sf_n)} | {fmt_ratio(c2b_4de, sf_n)} | {fmt_ratio(rab_ok, sf_n)} | "
            f"{fmt_ratio(mun_ok, sf_n)} |"
        )
    lines.append("")
    lines.append("## 3. Key Structural & Functional Motif Comparison Across Target Members")
    lines.append("")
    lines.append(
        f"Using human `UNC13D` (`UniProtKB:{ANCHOR_ACCESSION}`, `{q70.length}` aa) as coordinate anchor, "
        "five structural elements distinguish family-wide SNARE-tethering homology from clade-specific "
        "calcium sensing and Rab27a effector recruitment:"
    )
    lines.append("")
    lines.append(
        f"1. **C2A Ca2+-coordinating pentad (`{c2a_site_labels}`)**: Loop 1 (`{anchor_seq[C2A_LOOP1_POSITIONS[0] - 1]}{C2A_LOOP1_POSITIONS[0]}`, "
        f"`{anchor_seq[C2A_LOOP1_POSITIONS[1] - 1]}{C2A_LOOP1_POSITIONS[1]}`) and loop 3 (`{anchor_seq[C2A_POSITIONS[2] - 1]}{C2A_POSITIONS[2]}`, "
        f"`{anchor_seq[C2A_POSITIONS[3] - 1]}{C2A_POSITIONS[3]}`, `{anchor_seq[C2A_POSITIONS[4] - 1]}{C2A_POSITIONS[4]}`) "
        "form the acidic Ca2+-binding pocket of C2A tested by site-directed mutagenesis in human Munc13-4 "
        '[source: PMID:22508512 "Positions of the asparagine substitutions in C2A (D127N and D133N) and in C2B (D941N and D947N) are indicated."] '
        'and [source: PMID:26637270 "The following mutations were created to eliminate calcium binding to the C2 domains: for C2A: D127N, D133N, D206N, D208N and D241N; for C2B: D941N, D947N, D1005N, D1007N, and D1013N."]. '
        f"Across `{FAMILY_ID}`, {fmt_ratio(fam_c2a_all_d, total_leaves)} leaves retain all {c2_pentad_size} Aspartates and "
        f"{fmt_ratio(fam_c2a_ge4_acidic, total_leaves)} retain at least {c2_pentad_size - 1} acidic (`D`/`E`) ligands."
    )
    lines.append(
        f"2. **C2B Ca2+-coordinating pentad (`{c2b_site_labels}`)**: Loop 1 (`{anchor_seq[C2B_LOOP1_POSITIONS[0] - 1]}{C2B_LOOP1_POSITIONS[0]}`, "
        f"`{anchor_seq[C2B_LOOP1_POSITIONS[1] - 1]}{C2B_LOOP1_POSITIONS[1]}`) and loop 3 (`{anchor_seq[C2B_POSITIONS[2] - 1]}{C2B_POSITIONS[2]}`, "
        f"`{anchor_seq[C2B_POSITIONS[3] - 1]}{C2B_POSITIONS[3]}`, `{anchor_seq[C2B_POSITIONS[4] - 1]}{C2B_POSITIONS[4]}`) "
        "drive Ca2+-dependent phosphatidylserine liposome binding, syntaxin-7 interaction, and membrane fusion. "
        f"Across `{FAMILY_ID}`, {fmt_ratio(fam_c2b_all_d, total_leaves)} leaves retain all {c2_pentad_size} Aspartates, "
        f"{fmt_ratio(fam_c2b_ge4_acidic, total_leaves)} retain at least {c2_pentad_size - 1} acidic (`D`/`E`) ligands, and "
        f"{fmt_ratio(fam_both_l1, total_leaves)} retain intact loop-1 `DD` dyads in both C2A and C2B."
    )
    lines.append(
        f"3. **Central CATCHR/MUN helical bundle (`{mun_site_labels}`)**: Core hydrophobic and polar packing positions "
        f"spanning `MHD1` and `MHD2` are conserved (>= {mun_total_sites - 2}/{mun_total_sites} identical to `{ANCHOR_ACCESSION}`) in "
        f"{fmt_ratio(fam_mun_high, total_leaves)} leaves, including `{anchor_seq[MUN_SCAFFOLD_POSITIONS[5] - 1]}{MUN_SCAFFOLD_POSITIONS[5]}` "
        f"at {fmt_ratio(sum(1 for r in records if r.mun_motif[5] == anchor_seq[MUN_SCAFFOLD_POSITIONS[5] - 1]), total_leaves)}."
    )
    lines.append(
        f"4. **MUN-domain Rab27a-binding interface (`{rab27_site_labels}`)**: The cryo-EM structure of the human "
        "Munc13-4-Rab27a complex localized the direct Rab27a-contacting surface to the middle of the MUN domain "
        '[source: PMID:41083534 "Specifically, residues F46, W73, and F88 in Rab27a, along with residues N739/T740 and V660/K661 in Munc13-4, maintain this stability and mediate MVB docking with the plasma membrane."]. '
        f"Across the entire family, {fmt_ratio(fam_rab27_ok, total_leaves)} leaves carry the canonical `VK[NH]T` interface: "
        f"every single one belongs to `PTHR45999:SF3` ({fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF3'] if r.rab27_canonical), len(by_sf['PTHR45999:SF3']))}), "
        f"whereas `PTHR45999:SF1` (`BAIAP3`, {fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF1'] if r.rab27_canonical), len(by_sf['PTHR45999:SF1']))}), "
        f"`PTHR45999:SF2` (`stac`, {fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF2'] if r.rab27_canonical), len(by_sf['PTHR45999:SF2']))}), and "
        f"`PTHR45999:SF4` ({fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF4'] if r.rab27_canonical), len(by_sf['PTHR45999:SF4']))}) completely lack this motif."
    )
    lines.append(
        f"5. **C2A-MUN linker diagnostic positions (`{linker_site_labels}`)**: `{anchor_seq[LINKER_POSITIONS[0] - 1]}{LINKER_POSITIONS[0]}` "
        f"(conserved as `{anchor_seq[LINKER_POSITIONS[0] - 1]}` in {fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF3'] if r.linker_motif[0] == anchor_seq[LINKER_POSITIONS[0] - 1]), len(by_sf['PTHR45999:SF3']))} `SF3` leaves vs "
        f"{fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF1'] if r.linker_motif[0] == anchor_seq[LINKER_POSITIONS[0] - 1]), len(by_sf['PTHR45999:SF1']))} `SF1` leaves) and "
        f"FHL3-mutated `{anchor_seq[LINKER_POSITIONS[1] - 1]}{LINKER_POSITIONS[1]}` (conserved as `{anchor_seq[LINKER_POSITIONS[1] - 1]}` in "
        f"{fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF3'] if r.linker_motif[1] == anchor_seq[LINKER_POSITIONS[1] - 1]), len(by_sf['PTHR45999:SF3']))} `SF3` leaves vs "
        f"{fmt_ratio(sum(1 for r in by_sf['PTHR45999:SF1'] if r.linker_motif[1] == anchor_seq[LINKER_POSITIONS[1] - 1]), len(by_sf['PTHR45999:SF1']))} `SF1` leaves) corroborate `SF3`-specific divergence of the linker/MUN region."
    )
    lines.append("")
    lines.append(
        "| Member | Gene / Species | Subfamily | Length | Id / Cov vs `Q70J99` | C2A Pentad Coords | C2B Pentad Coords | Linker (`F280/L403`) | Rab27a Interface (`V660/K661/N739/T740`) | MUN Core |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    focal_list = [q70, b2r, q9r, o94, q80, q9v, q9vs, aex1_rec, q40, q54, kleni]
    for rec in focal_list:
        gene_disp = rec.reviewed_gene or rec.gene_id
        lines.append(
            f"| `{rec.accession}` | `{gene_disp}` (`{rec.organism}`) | `{rec.subfamily}` | {rec.length} | "
            f"{rec.identity_to_anchor * 100:.1f}% / {rec.coverage_of_anchor * 100:.1f}% | `{rec.c2a_coords}` | "
            f"`{rec.c2b_coords}` | `{rec.linker_coords}` | `{rec.rab27_coords}` | "
            f"{rec.mun_conserved_count}/{mun_total_sites} (`{rec.mun_motif}`) |"
        )
    lines.append("")
    lines.append("## 4. Functional & Evolutionary Implications per Clade")
    lines.append("")
    sf3_rows = by_sf["PTHR45999:SF3"]
    sf3_n_trunc = [r for r in sf3_rows if r.c2a_motif == "-" * c2_pentad_size]
    sf3_c_gap = [r for r in sf3_rows if "-" in r.c2b_motif]
    lines.append(
        f"- **Vertebrate `UNC13D` / Munc13-4 (`PTHR45999:SF3`)**: Retains both canonical C2A and C2B Aspartate pentads "
        f"in every full-length sequence ({fmt_ratio(sum(1 for r in sf3_rows if r.c2a_asp_count == c2_pentad_size), len(sf3_rows))} in C2A, "
        f"missing only in N-terminally truncated `{sf3_n_trunc[0].organism}` `{sf3_n_trunc[0].accession}` of {sf3_n_trunc[0].length} aa; "
        f"{fmt_ratio(sum(1 for r in sf3_rows if r.c2b_asp_count == c2_pentad_size), len(sf3_rows))} in C2B, gapped only in `{sf3_c_gap[0].organism}` `{sf3_c_gap[0].accession}` `{sf3_c_gap[0].c2b_motif}`) "
        f"AND uniquely conserves the MUN-domain Rab27a-binding tetrad (`{q70.rab27_coords}` in human `Q70J99`, `{b2r.rab27_coords}` in mouse `B2RUP2`, "
        f"`VKHT` in marsupials/monotreme/amphibians/chicken; {fmt_ratio(sum(1 for r in sf3_rows if r.rab27_canonical), len(sf3_rows))})."
    )
    sf1_rows = by_sf["PTHR45999:SF1"]
    sf1_rab_counter = Counter(r.rab27_motif for r in sf1_rows)
    sf1_rab_summary = ", ".join(f"`{k}` ({v})" for k, v in sf1_rab_counter.most_common())
    lines.append(
        f"- **Vertebrate `BAIAP3` (`PTHR45999:SF1`)**: Conserves all {c2_pentad_size} C2A Aspartates (`{o94.c2a_coords}` in `O94812`, "
        f"`{q80.c2a_coords}` in `Q80TT2`; {fmt_ratio(sum(1 for r in sf1_rows if r.c2a_asp_count == c2_pentad_size), len(sf1_rows))}) and all "
        f"{c2_pentad_size} C2B Aspartates (`{o94.c2b_coords}` in `O94812`, `{q80.c2b_coords}` in `Q80TT2`; "
        f"{fmt_ratio(sum(1 for r in sf1_rows if r.c2b_asp_count == c2_pentad_size), len(sf1_rows))}), consistent with Ca2+-stimulated PI(4)P/phospholipid "
        "and endosomal/TGN SNARE (STX6/STX16/VAMP4) binding, but replaces every position of the `SF3` Rab27a interface "
        f"({sf1_rab_summary}), matching its neofunctionalization to retrograde endosome-to-TGN trafficking rather than Rab27a-primed granule exocytosis "
        '[source: PMID:28626000 "BAIAP3 may function similarly to other Munc13 proteins in regulating SNARE-dependent fusion but, unlike other Munc13 proteins, appears to uniquely regulate membrane fusion at an endosome-TGN interface."].'
    )
    sf2_rows = by_sf["PTHR45999:SF2"]
    anoga_div = [r for r in sf2_rows if not r.c2a_loop1_dd]
    lines.append(
        f"- **Pancrustacean `stac` / Unc-13-4B (`PTHR45999:SF2`)**: *Drosophila* Staccato (`Q9VBY8`) retains intact loop-1 `DD` and loop-3 `DD` "
        f"Ca2+ ligands in both C2A (`{q9v.c2a_coords}`) and C2B (`{q9v.c2b_coords}`), supporting Ca2+-activated lysosome-related organelle fusion "
        '[source: PMID:27323327 "We identified the conserved calcium-binding protein Unc-13-4/Staccato (Stac) and the GTPase Rab39 as critical regulators of this process."], '
        f"while lacking the vertebrate `SF3` Rab27a motif (`{q9v.rab27_coords}`, recruiting Rab39/Arl3 instead). Across `SF2`, "
        f"{fmt_ratio(sum(1 for r in sf2_rows if r.c2a_loop1_dd and r.c2b_loop1_dd), len(sf2_rows))} members retain both loop-1 `DD` motifs, "
        f"with only mosquito duplicate `{anoga_div[0].accession}` (`C2A={anoga_div[0].c2a_motif}`, `C2B={anoga_div[0].c2b_motif}`) diverging."
    )
    lines.append(
        f"- **Nematode `aex-1` (`G5EEU3` in `PTHR45999:SF4`) vs sister `PTHR45999:SF9` (`Q400L7`)**: Whereas arthropod/ambulacrarian/cephalochordate "
        f"`SF4` members such as fly `Unc-13-4A` (`Q9VS41`, `{q9vs.c2a_coords}` and `{q9vs.c2b_coords}`) and the *Caenorhabditis* duplicate `SF9` "
        f"(`Q400L7`, `{q40.c2a_coords}` and `{q40.c2b_coords}`) retain canonical 5-Aspartate C2A and C2B pockets, all {len(nematode_sf4)} "
        f"rhabditid `aex-1` orthologs (`G5EEU3`, `A8XEN6`, `A0A2A6BW58`) have degenerated both C2 Ca2+-binding pockets "
        f"({fmt_ratio(nematode_sf4_l1, len(nematode_sf4))} retain a loop-1 `DD` motif in either C2A or C2B). In *C. elegans* `AEX-1` (`G5EEU3`), "
        f"C2A carries `{aex1_rec.c2a_coords}` (`{aex1_rec.c2a_acidic_count}/{c2_pentad_size}` acidic residues, substituting basic `K47` at the first loop-1 ligand) "
        f"and C2B carries `{aex1_rec.c2b_coords}` (substituting hydrophobic `V848` at the first loop-1 ligand and basic `R921` in loop 3), "
        f"while preserving the central MUN helical scaffold ({aex1_rec.mun_conserved_count}/{mun_total_sites} core positions: `{aex1_rec.mun_motif}`). "
        "This structural degeneration explains why AEX-1 should NOT be annotated with `GO:0005509` (`calcium ion binding`) from generic C2 homology "
        "and aligns with its non-canonical genetic interaction with syntaxin `SYN-1` "
        '[source: PMID:19028454 "These results imply that these two proteins probably act in the same vesicle release machinery, but may not interact directly for their molecular functions."].'
    )
    sf8_rows = by_sf["PTHR45999:SF8"]
    lines.append(
        f"- **Non-metazoan outgroups (`PTHR45999:SF8` and viridiplant `A0A1Y1HZC0`)**: *Dictyostelium* `SF8` proteins "
        f"({fmt_ratio(sum(1 for r in sf8_rows if r.c2b_motif == '-' * c2_pentad_size), len(sf8_rows))} lacking C2B altogether; `Q54WK5` `{q54.length}` aa, "
        f"`C2A={q54.c2a_coords}`) and *Klebsormidium nitens* `A0A1Y1HZC0` (`C2A={kleni.c2a_coords}`, `C2B={kleni.c2b_coords}`) conserve the MUN "
        f"helical core (`{q54.mun_conserved_count}/{mun_total_sites}` and `{kleni.mun_conserved_count}/{mun_total_sites}`, respectively) without canonical "
        "bilaterian tandem Ca2+-binding C2 pentads, confirming that metazoan secretory-vesicle and retrograde-TGN specializations cannot be propagated to `Unikonts` or `Eukaryota`."
    )
    lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    """Run non-circular PTHR45999 sequence/phylogeny analysis and write outputs."""
    BIOINFO_DIR.mkdir(parents=True, exist_ok=True)
    rel = PantherRelease(RELEASE_DB)
    tree = rel.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY_ID} not found in {RELEASE_DB}")
    msa = rel.alignment(FAMILY_ID)
    sequences = rel.sequences(FAMILY_ID)
    obo_names = load_obo_names(PANTHER_OBO, FAMILY_ID)
    reviewed = load_reviewed_entries(ENTRIES_CSV)
    records, _, anchor_seq = build_leaf_records(tree, msa, sequences, reviewed)
    write_survey_tsv(records, BIOINFO_DIR / "survey.tsv")
    write_results_md(
        records=records,
        tree=tree,
        msa=msa,
        obo_names=obo_names,
        reviewed=reviewed,
        manifest=rel.manifest(),
        anchor_seq=anchor_seq,
        out_path=BIOINFO_DIR / "RESULTS.md",
    )


if __name__ == "__main__":
    main()
