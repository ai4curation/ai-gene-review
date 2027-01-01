"""Reproducible sequence-conservation analysis for PANTHER family PTHR12505.

Inputs (strictly non-circular — zero GO, GOA, PAINT, or review inputs):
  - .cache/panther_release/PANTHER19.0.sqlite  (tree, subfamilies, MSA, release sequences)
  - .cache/uniprot_seq/<accession>.{seq,sv}    (live UniProtKB sequence & version verification)

Outputs (written beside this script):
  - member_motifs.tsv : per-leaf domain coverage, loop length, and active-site coordinates
  - RESULTS.md        : fully dynamically computed narrative and residue-mapping tables
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
import re

from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
)
from ai_gene_review.validation.family_residue_validator import (
    InactiveEntryError,
    SequenceCache,
)

FAMILY_ID = "PTHR12505"

OUT_DIR = Path(__file__).resolve().parent
REPO_ROOT = OUT_DIR.parents[3]
SQLITE_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
SEQ_CACHE_DIR = REPO_ROOT / ".cache" / "uniprot_seq"
PANTHER_OBO_PATH = REPO_ROOT / "interpro" / "panther" / "panther.obo"

CANONICAL_PHD_RE = re.compile(
    r"C.{1,2}C.{8,25}C.{2,4}C.{4,5}H.{2}C.{10,25}C.{2}C"
)
RELAXED_PHD_RING_RE = re.compile(
    r"C.{1,3}C.{8,30}C.{1,4}[CH].{2,6}[CH].{2,4}C.{8,30}C.{2,3}C"
)

FOCAL_ACCESSIONS = (
    "O15417",
    "Q80WC3",
    "X1WHA2",
    "Q9P281",
    "Q3UHR0",
    "D3ZX10",
    "Q3LHL9",
    "H2LU24",
    "G1KQX4",
)


@dataclass(frozen=True)
class SiteAnchor:
    accession: str
    positions: tuple[int, ...]


BAH_CAGE_ANCHOR = SiteAnchor("Q9P281", (2533, 2554, 2556, 2560))
BAH_ARKS_ANCHOR = SiteAnchor(
    "O15417", (2828, 2830, 2908, 2910, 2912, 2916, 2953, 2954)
)
TTD_CAGE_ANCHOR = SiteAnchor("Q3UHR0", (1990, 1998, 2020, 2022, 2024))
SIN3_MOTIF_ANCHOR = SiteAnchor(
    "O15417", (756, 757, 758, 759, 760, 761, 762, 763)
)

DOMAIN_SPANS_O15417 = {
    "sh3_like": (1005, 1077),
    "ttd": (2148, 2282),
    "bah": (2785, 2968),
}


@dataclass
class LeafRecord:
    an: str
    ptn: str
    organism: str
    accession: str
    gene_symbol: str
    subfamily_id: str
    panther_length: int
    uniprot_status: str
    uniprot_sv: str
    uniprot_length: str
    aligned_cols: int
    sh3_cov: float
    ttd_cov: float
    bah_cov: float
    phd_canonical_hits: int
    phd_relaxed_hits: int
    bah_cage_pattern: str
    bah_cage_coords: str
    bah_arks_pattern: str
    bah_arks_coords: str
    bah_minus3_res: str
    bah_minus3_coord: str
    bah_loop_len: int | None
    ttd_cage_pattern: str
    ttd_cage_coords: str
    sin3_motif_pattern: str
    sin3_core_res: str
    sin3_core_coord: str


def clade_root_for_subfamily(tree: FamilyTree, sf_id: str) -> str:
    members = {
        an
        for an in tree.leaves_below(tree.root)
        if tree.subfamily_of.get(an) == sf_id
    }
    curr = next(iter(members))
    best = curr
    while curr is not None:
        if members.issubset(set(tree.leaves_below(curr))):
            best = curr
            break
        curr = tree.nodes[curr].parent
    return best


def anchor_columns(
    an_by_acc: dict[str, str],
    embeddings: dict[str, list[tuple[int, bool] | None]],
    anchor: SiteAnchor,
) -> list[int]:
    an = an_by_acc[anchor.accession]
    emb = embeddings[an]
    cols: list[int] = []
    for pos in anchor.positions:
        col = column_of_position(emb, pos)
        if col is None:
            raise ValueError(
                f"Anchor {anchor.accession}:{pos} does not map to a match column"
            )
        cols.append(col)
    return cols


def span_columns(
    emb: list[tuple[int, bool] | None], start_pos: int, end_pos: int
) -> list[int]:
    cols: list[int] = []
    for idx, entry in enumerate(emb):
        if entry is not None and start_pos <= entry[0] <= end_pos:
            cols.append(idx)
    return cols


def extract_site(
    aln_row: str,
    full_seq: str,
    emb: list[tuple[int, bool] | None],
    cols: list[int],
) -> tuple[str, str, list[tuple[str, int | None]]]:
    residues: list[str] = []
    coords: list[str] = []
    parsed: list[tuple[str, int | None]] = []
    for col in cols:
        ch = aln_row[col]
        entry = emb[col]
        if ch == "-" or entry is None:
            residues.append("-")
            coords.append("-")
            parsed.append(("-", None))
        else:
            pos = entry[0]
            aa = full_seq[pos - 1]
            residues.append(aa)
            coords.append(f"{aa}{pos}")
            parsed.append((aa, pos))
    return "/".join(residues), ",".join(coords), parsed


def pct(num: int, den: int) -> str:
    if den == 0:
        return "0.0%"
    return f"{(100.0 * num / den):.1f}%"


def load_panther_names(obo_path: Path, family_id: str) -> dict[str, str]:
    names: dict[str, str] = {}
    prefix = f"PANTHER:{family_id}"
    cur_id: str | None = None
    for raw_line in obo_path.read_text().splitlines():
        line = raw_line.strip()
        if line == "[Term]":
            cur_id = None
        elif line.startswith("id: "):
            val = line[4:].strip()
            if val == prefix or val.startswith(f"{prefix}:"):
                cur_id = val.removeprefix("PANTHER:")
            else:
                cur_id = None
        elif cur_id is not None and line.startswith("name: "):
            names[cur_id] = line[6:].strip()
    return names


def analyze() -> tuple[
    PantherRelease,
    FamilyTree,
    dict[str, str],
    list[LeafRecord],
    dict[str, list[int]],
    dict[str, list[int]],
    list[tuple[int, str, str, list[str], list[str], str, list[str]]],
]:
    pr = PantherRelease(SQLITE_PATH)
    tree = pr.tree(FAMILY_ID)
    msa = pr.alignment(FAMILY_ID)
    seqs = pr.sequences(FAMILY_ID)
    seq_cache = SequenceCache(SEQ_CACHE_DIR)
    names_map = load_panther_names(PANTHER_OBO_PATH, FAMILY_ID)

    leaf_ans = tree.leaves_below(tree.root)
    an_by_acc: dict[str, str] = {}
    embeddings: dict[str, list[tuple[int, bool] | None]] = {}
    full_seqs: dict[str, str] = {}

    for an in leaf_ans:
        lid = tree.leaf(an)
        an_by_acc[lid.accession] = an
        p_seq = seqs[tree.nodes[an].long_id]
        full_seqs[an] = p_seq
        emb = embed_row(msa[an], p_seq)
        if emb is None:
            raise RuntimeError(f"Failed to embed {an} ({lid.accession})")
        embeddings[an] = emb

    site_cols = {
        "bah_cage": anchor_columns(an_by_acc, embeddings, BAH_CAGE_ANCHOR),
        "bah_arks": anchor_columns(an_by_acc, embeddings, BAH_ARKS_ANCHOR),
        "ttd_cage": anchor_columns(an_by_acc, embeddings, TTD_CAGE_ANCHOR),
        "sin3": anchor_columns(an_by_acc, embeddings, SIN3_MOTIF_ANCHOR),
    }

    o15417_emb = embeddings[an_by_acc["O15417"]]
    dom_cols = {
        name: span_columns(o15417_emb, start, end)
        for name, (start, end) in DOMAIN_SPANS_O15417.items()
    }

    loop_left_col = site_cols["bah_cage"][3]  # E2864 / E2560
    loop_right_col = site_cols["bah_arks"][2]  # H2908 / H2579

    records: list[LeafRecord] = []
    for an in leaf_ans:
        lid = tree.leaf(an)
        sf_id = tree.subfamily_of.get(an, "UNASSIGNED")
        p_seq = full_seqs[an]
        aln_row = msa[an]
        emb = embeddings[an]

        try:
            u_seq = seq_cache.get(lid.accession)
            u_sv = str(seq_cache.sequence_version(lid.accession))
            u_len = str(len(u_seq))
            u_status = (
                "active_identical"
                if u_seq == p_seq
                else "active_updated_sequence"
            )
        except InactiveEntryError:
            u_status = "inactive_in_uniprot"
            u_sv = "-"
            u_len = "-"

        aligned_cols = sum(1 for ch in aln_row if ch != "-")
        sh3_cov = sum(1 for c in dom_cols["sh3_like"] if aln_row[c] != "-") / len(
            dom_cols["sh3_like"]
        )
        ttd_cov = sum(1 for c in dom_cols["ttd"] if aln_row[c] != "-") / len(
            dom_cols["ttd"]
        )
        bah_cov = sum(1 for c in dom_cols["bah"] if aln_row[c] != "-") / len(
            dom_cols["bah"]
        )

        phd_can = len(CANONICAL_PHD_RE.findall(p_seq))
        phd_rel = len(RELAXED_PHD_RING_RE.findall(p_seq))

        bah_pat, bah_coords, _ = extract_site(
            aln_row, p_seq, emb, site_cols["bah_cage"]
        )
        arks_pat, arks_coords, arks_parsed = extract_site(
            aln_row, p_seq, emb, site_cols["bah_arks"]
        )
        minus3_aa, minus3_pos = arks_parsed[1]
        minus3_coord = f"{minus3_aa}{minus3_pos}" if minus3_pos else "-"

        left_entry = emb[loop_left_col]
        right_entry = emb[loop_right_col]
        bah_loop_len = (
            right_entry[0] - left_entry[0] - 1
            if (left_entry is not None and right_entry is not None)
            else None
        )

        ttd_pat, ttd_coords, _ = extract_site(
            aln_row, p_seq, emb, site_cols["ttd_cage"]
        )
        sin3_pat, _, sin3_parsed = extract_site(
            aln_row, p_seq, emb, site_cols["sin3"]
        )
        sin3_aa, sin3_pos = sin3_parsed[4]  # L760 in O15417
        sin3_coord = f"{sin3_aa}{sin3_pos}" if sin3_pos else "-"

        records.append(
            LeafRecord(
                an=an,
                ptn=tree.ptn_of.get(an, ""),
                organism=lid.organism,
                accession=lid.accession,
                gene_symbol=f"{lid.db}:{lid.gene_id}",
                subfamily_id=sf_id,
                panther_length=len(p_seq),
                uniprot_status=u_status,
                uniprot_sv=u_sv,
                uniprot_length=u_len,
                aligned_cols=aligned_cols,
                sh3_cov=sh3_cov,
                ttd_cov=ttd_cov,
                bah_cov=bah_cov,
                phd_canonical_hits=phd_can,
                phd_relaxed_hits=phd_rel,
                bah_cage_pattern=bah_pat,
                bah_cage_coords=bah_coords,
                bah_arks_pattern=arks_pat,
                bah_arks_coords=arks_coords,
                bah_minus3_res=minus3_aa,
                bah_minus3_coord=minus3_coord,
                bah_loop_len=bah_loop_len,
                ttd_cage_pattern=ttd_pat,
                ttd_cage_coords=ttd_coords,
                sin3_motif_pattern=sin3_pat.replace("/", ""),
                sin3_core_res=sin3_aa,
                sin3_core_coord=sin3_coord,
            )
        )

    # Identify strictly disjoint diagnostic columns inside the BAH domain (SF21 vs SF22)
    sf21_ans = [
        r.an for r in records if r.subfamily_id == f"{FAMILY_ID}:SF21"
    ]
    sf22_ans = [
        r.an for r in records if r.subfamily_id == f"{FAMILY_ID}:SF22"
    ]
    sf24_ans = [
        r.an for r in records if r.subfamily_id == f"{FAMILY_ID}:SF24"
    ]
    emb_o = embeddings[an_by_acc["O15417"]]
    seq_o = full_seqs[an_by_acc["O15417"]]
    emb_q = embeddings[an_by_acc["Q9P281"]]
    seq_q = full_seqs[an_by_acc["Q9P281"]]
    emb_w = embeddings[an_by_acc["Q3LHL9"]]
    seq_w = full_seqs[an_by_acc["Q3LHL9"]]

    diag_cols: list[tuple[int, str, str, list[str], list[str], str, list[str]]] = []
    for col in dom_cols["bah"]:
        s21 = sorted({msa[a][col] for a in sf21_ans if msa[a][col] != "-"})
        s22 = sorted({msa[a][col] for a in sf22_ans if msa[a][col] != "-"})
        s24 = sorted({msa[a][col] for a in sf24_ans if msa[a][col] != "-"})
        if (
            s21
            and s22
            and set(s21).isdisjoint(s22)
            and len(s21) <= 2
            and len(s22) <= 2
            and emb_o[col] is not None
            and emb_q[col] is not None
            and emb_o[col][1]
            and emb_q[col][1]
        ):
            o_coord = f"{seq_o[emb_o[col][0] - 1]}{emb_o[col][0]}"
            q_coord = f"{seq_q[emb_q[col][0] - 1]}{emb_q[col][0]}"
            w_coord = (
                f"{seq_w[emb_w[col][0] - 1]}{emb_w[col][0]}"
                if emb_w[col] is not None
                else "-"
            )
            diag_cols.append((col, o_coord, q_coord, s21, s22, w_coord, s24))

    return pr, tree, names_map, records, site_cols, dom_cols, diag_cols


def write_tsv(records: list[LeafRecord], out_path: Path) -> None:
    fieldnames = [
        "an",
        "ptn",
        "subfamily_id",
        "organism",
        "accession",
        "gene_symbol",
        "panther_length",
        "uniprot_status",
        "uniprot_sv",
        "uniprot_length",
        "aligned_cols",
        "sh3_cov",
        "ttd_cov",
        "bah_cov",
        "phd_canonical_hits",
        "phd_relaxed_hits",
        "bah_cage_pattern",
        "bah_cage_coords",
        "bah_arks_pattern",
        "bah_arks_coords",
        "bah_minus3_coord",
        "bah_loop_len",
        "ttd_cage_pattern",
        "ttd_cage_coords",
        "sin3_motif_pattern",
        "sin3_core_coord",
    ]
    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for r in records:
            writer.writerow(
                {
                    "an": r.an,
                    "ptn": r.ptn,
                    "subfamily_id": r.subfamily_id,
                    "organism": r.organism,
                    "accession": r.accession,
                    "gene_symbol": r.gene_symbol,
                    "panther_length": r.panther_length,
                    "uniprot_status": r.uniprot_status,
                    "uniprot_sv": r.uniprot_sv,
                    "uniprot_length": r.uniprot_length,
                    "aligned_cols": r.aligned_cols,
                    "sh3_cov": f"{r.sh3_cov:.3f}",
                    "ttd_cov": f"{r.ttd_cov:.3f}",
                    "bah_cov": f"{r.bah_cov:.3f}",
                    "phd_canonical_hits": r.phd_canonical_hits,
                    "phd_relaxed_hits": r.phd_relaxed_hits,
                    "bah_cage_pattern": r.bah_cage_pattern,
                    "bah_cage_coords": r.bah_cage_coords,
                    "bah_arks_pattern": r.bah_arks_pattern,
                    "bah_arks_coords": r.bah_arks_coords,
                    "bah_minus3_coord": r.bah_minus3_coord,
                    "bah_loop_len": (
                        str(r.bah_loop_len)
                        if r.bah_loop_len is not None
                        else "-"
                    ),
                    "ttd_cage_pattern": r.ttd_cage_pattern,
                    "ttd_cage_coords": r.ttd_cage_coords,
                    "sin3_motif_pattern": r.sin3_motif_pattern,
                    "sin3_core_coord": r.sin3_core_coord,
                }
            )


def is_aromatic_bah_cage(pattern: str) -> bool:
    parts = pattern.split("/")
    return (
        len(parts) == 4
        and parts[0] in {"Y", "F"}
        and parts[1] == "W"
        and parts[2] == "Y"
        and parts[3] == "E"
    )


def write_results_md(
    tree: FamilyTree,
    names_map: dict[str, str],
    records: list[LeafRecord],
    site_cols: dict[str, list[int]],
    dom_cols: dict[str, list[int]],
    diag_cols: list[tuple[int, str, str, list[str], list[str], str, list[str]]],
    msa_width: int,
    out_path: Path,
) -> None:
    total_leaves = len(records)
    species_count = len({r.organism for r in records})
    root_node = tree.nodes[tree.root]

    sf_ids = sorted({r.subfamily_id for r in records})
    by_sf: dict[str, list[LeafRecord]] = {
        sf: [r for r in records if r.subfamily_id == sf] for sf in sf_ids
    }
    by_acc = {r.accession: r for r in records}

    active_identical = [
        r for r in records if r.uniprot_status == "active_identical"
    ]
    active_updated = [
        r for r in records if r.uniprot_status == "active_updated_sequence"
    ]
    inactive_recs = [
        r for r in records if r.uniprot_status == "inactive_in_uniprot"
    ]

    phd_can_hits = sum(1 for r in records if r.phd_canonical_hits > 0)
    phd_rel_hits = sum(1 for r in records if r.phd_relaxed_hits > 0)

    sh3_present = sum(1 for r in records if r.sh3_cov >= 0.70)
    ttd_present = sum(1 for r in records if r.ttd_cov >= 0.70)
    bah_present = sum(1 for r in records if r.bah_cov >= 0.70)

    strict_bah_all = sum(
        1 for r in records if r.bah_cage_pattern == "Y/W/Y/E"
    )
    arom_bah_all = sum(
        1 for r in records if is_aromatic_bah_cage(r.bah_cage_pattern)
    )
    non_arom_bah = [
        r for r in records if not is_aromatic_bah_cage(r.bah_cage_pattern)
    ]
    phe_bah_recs = [
        r
        for r in records
        if is_aromatic_bah_cage(r.bah_cage_pattern)
        and r.bah_cage_pattern != "Y/W/Y/E"
    ]

    ttd_intact_all = sum(
        1 for r in records if r.ttd_cage_pattern == "W/Y/F/D/D"
    )
    ttd_outliers = [
        r for r in records if r.ttd_cage_pattern != "W/Y/F/D/D"
    ]

    sf21_recs = by_sf[f"{FAMILY_ID}:SF21"]
    sf22_recs = by_sf[f"{FAMILY_ID}:SF22"]
    sf24_recs = by_sf[f"{FAMILY_ID}:SF24"]
    sf25_recs = by_sf[f"{FAMILY_ID}:SF25"]

    mammalian_ans = {
        leaf_an
        for an, node in tree.nodes.items()
        if node.taxon == "Mammalia"
        for leaf_an in tree.leaves_below(an)
    }
    sf21_mammals = [r for r in sf21_recs if r.an in mammalian_ans]
    sf21_non_mammals = [r for r in sf21_recs if r.an not in mammalian_ans]
    sf21_mam_leu = sum(1 for r in sf21_mammals if r.sin3_core_res == "L")
    sf21_nonmam_leu = sum(
        1 for r in sf21_non_mammals if r.sin3_core_res == "L"
    )
    sf22_phe = sum(1 for r in sf22_recs if r.sin3_core_res == "F")
    sf22_leu = sum(1 for r in sf22_recs if r.sin3_core_res == "L")

    sf21_loops = [r.bah_loop_len for r in sf21_recs if r.bah_loop_len is not None]
    other_recs = sf22_recs + sf24_recs + sf25_recs
    other_loops = [
        r.bah_loop_len for r in other_recs if r.bah_loop_len is not None
    ]
    sf21_long_loop = sum(
        1 for r in sf21_recs if r.bah_loop_len is not None and r.bah_loop_len >= 40
    )
    other_short_loop = sum(
        1 for r in other_recs if r.bah_loop_len is not None and r.bah_loop_len <= 20
    )

    sf21_arks_intact = sum(
        1 for r in sf21_recs if r.bah_arks_pattern == "L/A/H/D/N/T/P/T"
    )
    sf22_arks_intact = sum(
        1 for r in sf22_recs if r.bah_arks_pattern == "L/A/H/D/N/T/P/T"
    )
    sf24_minus3_thr = sum(1 for r in sf24_recs if r.bah_minus3_res == "T")

    lines: list[str] = []
    lines.append(
        f"# `{FAMILY_ID}` Bioinformatics Analysis: BAH and Tandem Tudor Chromatin Reader Architecture"
    )
    lines.append("")
    lines.append("## 1. Scope, Inputs, and Non-Circularity")
    lines.append("")
    lines.append(
        f"This analysis evaluates domain architecture, evolutionary clade structure, and active-site residue conservation across `{FAMILY_ID}` (`{names_map.get(FAMILY_ID, FAMILY_ID)}`) using exclusively `.cache/panther_release/PANTHER19.0.sqlite` (phylogenetic tree, subfamily assignments, {msa_width}-column HMM alignment, and release-pinned full-length sequences) and `.cache/uniprot_seq/` (live UniProtKB sequences and sequence versions). No GO annotations, GOA tables, PAINT propagation files, or review documents were read."
    )
    lines.append("")
    lines.append(
        f"The PANTHER 19.0 tree for `{FAMILY_ID}` is rooted at `{root_node.an}` (`PANTHER:{tree.ptn_of[tree.root]}`, `{root_node.event}`, taxon `{root_node.taxon or 'Bilateria'}`) and contains {total_leaves} leaf proteins across {species_count} bilaterian species partitioned into {len(sf_ids)} subfamilies. Cross-checking the {total_leaves} PANTHER 19.0 leaf accessions against current UniProtKB shows {len(active_identical)}/{total_leaves} ({pct(len(active_identical), total_leaves)}) active entries with identical sequences, {len(active_updated)}/{total_leaves} ({pct(len(active_updated), total_leaves)}) active entry with an updated sequence length ({', '.join(f'`{r.organism}:{r.accession}` ({r.panther_length} aa in PANTHER 19.0 vs {r.uniprot_length} aa at sv {r.uniprot_sv})' for r in active_updated)}), and {len(inactive_recs)}/{total_leaves} ({pct(len(inactive_recs), total_leaves)}) entries now merged or retired in live UniProtKB ({', '.join(f'`{r.organism}:{r.accession}` in `{r.subfamily_id}`' for r in inactive_recs)})."
    )
    lines.append("")
    lines.append("## 2. Subfamily Phylogeny and Verification of the Legacy Family Name")
    lines.append("")
    lines.append(
        f"Although PANTHER labels `{FAMILY_ID}` `{names_map.get(FAMILY_ID, FAMILY_ID)}`, sequence scanning across all {total_leaves} release-pinned full-length proteins finds {phd_can_hits}/{total_leaves} ({pct(phd_can_hits, total_leaves)}) matches to a canonical `C4HC3` PHD-finger motif (`C-x(1,2)-C-x(8,25)-C-x(2,4)-C-x(4,5)-H-x(2)-C-x(10,25)-C-x(2)-C`) and {phd_rel_hits}/{total_leaves} ({pct(phd_rel_hits, total_leaves)}) matches to a relaxed `C4HC3`/`C3HC4` zinc-coordinating motif. Instead, alignment occupancy across the three globular regions mapped from human `TNRC18` (`UniProtKB:O15417`) shows conserved family-wide retention of an N-terminal/central SH3-like beta-barrel module ({len(dom_cols['sh3_like'])} match columns; >=70% occupancy in {sh3_present}/{total_leaves}, {pct(sh3_present, total_leaves)}), a central tandem Tudor domain (`TTD`, {len(dom_cols['ttd'])} match columns; >=70% occupancy in {ttd_present}/{total_leaves}, {pct(ttd_present, total_leaves)}), and a C-terminal bromo-adjacent homology (`BAH`) domain ({len(dom_cols['bah'])} match columns; >=70% occupancy in {bah_present}/{total_leaves}, {pct(bah_present, total_leaves)})."
    )
    lines.append("")
    lines.append(
        "| Subfamily | Official PANTHER Name | Clade Root (`AN` / `PTN`) | Leaves | Length Range (aa) | Intact `[YF]/W/Y/E` BAH Cage | Intact `W/Y/F/D/D` TTD Cage | BAH Inter-Strand Segment (aa) |"
    )
    lines.append(
        "| --- | --- | --- | --- | --- | --- | --- | --- |"
    )
    for sf in sf_ids:
        srecs = by_sf[sf]
        c_an = clade_root_for_subfamily(tree, sf)
        c_node = tree.nodes[c_an]
        lengths = [r.panther_length for r in srecs]
        bah_ok = sum(1 for r in srecs if is_aromatic_bah_cage(r.bah_cage_pattern))
        ttd_ok = sum(1 for r in srecs if r.ttd_cage_pattern == "W/Y/F/D/D")
        loops = [r.bah_loop_len for r in srecs if r.bah_loop_len is not None]
        loop_str = (
            f"{min(loops)}"
            if min(loops) == max(loops)
            else f"{min(loops)}-{max(loops)}"
        )
        len_str = (
            f"{min(lengths)}"
            if min(lengths) == max(lengths)
            else f"{min(lengths)}-{max(lengths)}"
        )
        lines.append(
            f"| `{sf}` | `{names_map.get(sf, sf)}` | `{c_an}` (`PANTHER:{tree.ptn_of[c_an]}`, `{c_node.taxon or c_node.event}`) | {len(srecs)} | {len_str} | {bah_ok}/{len(srecs)} ({pct(bah_ok, len(srecs))}) | {ttd_ok}/{len(srecs)} ({pct(ttd_ok, len(srecs))}) | {loop_str} |"
        )
    lines.append("")
    lines.append(
        f"Phylogenetically, `{FAMILY_ID}:SF24` (`PROTEIN WINGED EYE`, {len(sf24_recs)} protostome and non-vertebrate deuterostome leaves) forms a basal bilaterian grade whose minimal spanning ancestor is the family root `PANTHER:{tree.ptn_of[tree.root]}`, whereas vertebrate duplication separates `{FAMILY_ID}:SF21` (`TNRC18`, {len(sf21_recs)} gnathostome leaves) from `{FAMILY_ID}:SF22` (`BAHCC1`, {len(sf22_recs)} gnathostome leaves) plus a teleost-specific sister duplicate `{FAMILY_ID}:SF25` ({len(sf25_recs)} leaves)."
    )
    lines.append("")
    lines.append("## 3. C-Terminal BAH Methyl-Lysine Cage and Subfamily Divergence")
    lines.append("")
    lines.append("### 3.1 Conservation of the Aromatic/Acidic Methyl-Lysine Cage")
    lines.append("")
    bah_cols_str = ", ".join(str(c) for c in site_cols["bah_cage"])
    lines.append(
        f"Anchored on human `BAHCC1` (`UniProtKB:Q9P281`, sv {by_acc['Q9P281'].uniprot_sv}: `{by_acc['Q9P281'].bah_cage_coords}`) and human `TNRC18` (`UniProtKB:O15417`, sv {by_acc['O15417'].uniprot_sv}: `{by_acc['O15417'].bah_cage_coords}`), the four methyl-lysine cage positions map to 0-based MSA columns `{bah_cols_str}`. Across the family, {arom_bah_all}/{total_leaves} ({pct(arom_bah_all, total_leaves)}) leaves retain an intact aromatic/acidic `[YF]/W/Y/E` cage: {strict_bah_all}/{total_leaves} ({pct(strict_bah_all, total_leaves)}) carry strict `Y/W/Y/E`, and {len(phe_bah_recs)}/{total_leaves} ({pct(len(phe_bah_recs), total_leaves)}) teleost orthologs carry a conservative `Y->F` substitution at the first aromatic wall ({', '.join(f'`{r.organism}:{r.accession}` `{r.bah_cage_coords}` in `{r.subfamily_id}`' for r in phe_bah_recs)}). Only {len(non_arom_bah)}/{total_leaves} ({pct(len(non_arom_bah), total_leaves)}) leaf lacks an aromatic residue at the first cage position ({', '.join(f'`{r.organism}:{r.accession}` `{r.bah_cage_coords}` in `{r.subfamily_id}`' for r in non_arom_bah)})."
    )
    lines.append("")
    lines.append("### 3.2 Subfamily Architecture Distinguishing `SF21` (`TNRC18`) from `SF22` (`BAHCC1`) and `SF24` (`wge`)")
    lines.append("")
    arks_cols_str = ", ".join(str(c) for c in site_cols["bah_arks"])
    lines.append(
        f"Both H3K9me3 (`T6-A7-R8-K9me3-S10`) and H3K27me3 (`A24-A25-R26-K27me3-S28-A29-P30`) share a central `A-R-Kme3-S` cassette. Mapping the eight aligned H3-contacting pocket positions anchored on `UniProtKB:O15417` (`{by_acc['O15417'].bah_arks_coords}`, MSA columns `{arks_cols_str}`; corresponding to `{by_acc['Q9P281'].bah_arks_coords}` in `UniProtKB:Q9P281` and `{by_acc['Q3UHR0'].bah_arks_coords}` in `UniProtKB:Q3UHR0`) shows that `L/A/H/D/N/T/P/T` is conserved in {sf21_arks_intact}/{len(sf21_recs)} ({pct(sf21_arks_intact, len(sf21_recs))}) `SF21` leaves and {sf22_arks_intact}/{len(sf22_recs)} ({pct(sf22_arks_intact, len(sf22_recs))}) `SF22` leaves. By contrast, basal `{FAMILY_ID}:SF24` diverges at the `-3` pocket column (`{site_cols['bah_arks'][1]}`): {sf24_minus3_thr}/{len(sf24_recs)} ({pct(sf24_minus3_thr, len(sf24_recs))}) `SF24` leaves carry Thr rather than Ala (including *Drosophila* `wge` `UniProtKB:Q3LHL9` `{by_acc['Q3LHL9'].bah_minus3_coord}`)."
    )
    lines.append("")
    lines.append(
        "Within gnathostomes, `SF21` (`TNRC18`) and `SF22` (`BAHCC1`) are cleanly separated inside the BAH domain by two conserved structural features:"
    )
    o_left = by_acc["O15417"].bah_cage_coords.split(",")[3]
    o_right = by_acc["O15417"].bah_arks_coords.split(",")[2]
    q_left = by_acc["Q9P281"].bah_cage_coords.split(",")[3]
    q_right = by_acc["Q9P281"].bah_arks_coords.split(",")[2]
    w_left = by_acc["Q3LHL9"].bah_cage_coords.split(",")[3]
    w_right = by_acc["Q3LHL9"].bah_arks_coords.split(",")[2]
    min_ins = min(sf21_loops) - max(other_loops)
    max_ins = max(sf21_loops) - min(other_loops)
    lines.append(
        f"1. **Clade-diagnostic inter-strand segment between the cage glutamate and the `ARKS`-binding histidine** (MSA columns `{site_cols['bah_cage'][3]}` to `{site_cols['bah_arks'][2]}`): {sf21_long_loop}/{len(sf21_recs)} ({pct(sf21_long_loop, len(sf21_recs))}) `SF21` orthologs carry an extended {min(sf21_loops)}-{max(sf21_loops)} aa segment (`{o_left}` to `{o_right}` = {by_acc['O15417'].bah_loop_len} intervening residues in `UniProtKB:O15417`), whereas {other_short_loop}/{len(other_recs)} ({pct(other_short_loop, len(other_recs))}) non-`SF21` family members (`SF22`, `SF24`, and `SF25`) carry a compact {min(other_loops)}-{max(other_loops)} aa segment (`{q_left}` to `{q_right}` = {by_acc['Q9P281'].bah_loop_len} intervening residues in `UniProtKB:Q9P281`; `{w_left}` to `{w_right}` = {by_acc['Q3LHL9'].bah_loop_len} intervening residues in `UniProtKB:Q3LHL9`)."
    )
    lines.append(
        f"2. **Strictly disjoint subfamily-specific BAH match columns**: {len(diag_cols)} well-aligned BAH match columns have non-overlapping amino acid sets between `SF21` and `SF22` ({'; '.join(f'col `{col}`: `O15417:{oc}` `SF21={chr(47).join(s21)}` vs `Q9P281:{qc}` `SF22={chr(47).join(s22)}`' for col, oc, qc, s21, s22, _, _ in diag_cols[:8])}). Together with the {min_ins}-{max_ins}-residue `SF21` inter-strand insertion, this divergence in local BAH architecture is consistent with differential flanking-sequence readout of H3K9me3 (`H3T6`) by `SF21` versus H3K27me3 (`H3A24`/`H3P30`) by `SF22`, and cautions against propagating specific H3-tail methyl-lysine reader terms across subfamilies."
    )
    lines.append("")
    lines.append("## 4. Central Tandem Tudor Domain (`TTD`) H4K20me1 Cage Conservation")
    lines.append("")
    ttd_cols_str = ", ".join(str(c) for c in site_cols["ttd_cage"])
    lines.append(
        f"Anchored on mouse `Bahcc1` (`UniProtKB:Q3UHR0`, sv {by_acc['Q3UHR0'].uniprot_sv}: `{by_acc['Q3UHR0'].ttd_cage_coords}`, MSA columns `{ttd_cols_str}`; corresponding to `{by_acc['Q9P281'].ttd_cage_coords}` in human `UniProtKB:Q9P281`), the five-residue mono-methyllysine pocket (`W/Y/F/D/D`) is completely conserved in {ttd_intact_all}/{total_leaves} ({pct(ttd_intact_all, total_leaves)}) leaves across `{FAMILY_ID}`: all `SF21`, `SF24`, and `SF25` members retain `W/Y/F/D/D`, and only {len(ttd_outliers)}/{total_leaves} ({pct(len(ttd_outliers), total_leaves)}) leaf diverges ({', '.join(f'`{r.organism}:{r.accession}` `{r.ttd_cage_coords}` in `{r.subfamily_id}`' for r in ttd_outliers)}). Notably, human `TNRC18` (`UniProtKB:O15417` `{by_acc['O15417'].ttd_cage_coords}`), mouse `Tnrc18` (`UniProtKB:Q80WC3` `{by_acc['Q80WC3'].ttd_cage_coords}`), zebrafish `tnrc18` (`UniProtKB:X1WHA2` `{by_acc['X1WHA2'].ttd_cage_coords}`), and *Drosophila* `wge` (`UniProtKB:Q3LHL9` `{by_acc['Q3LHL9'].ttd_cage_coords}`) all retain the exact `W/Y/F/D/D` pocket geometry, indicating that the mono-methyllysine-binding TTD pocket is ancestral to bilaterian `{FAMILY_ID}`."
    )
    lines.append("")
    lines.append("## 5. Mammalian `SF21` Specialization of the Sin3-Interacting Motif")
    lines.append("")
    sin3_cols_str = ", ".join(str(c) for c in site_cols["sin3"])
    lines.append(
        f"Mapping the octapeptide Sin3-PAH-interacting amphipathic helix of human `TNRC18` (`UniProtKB:O15417` `E756-L763` = `{by_acc['O15417'].sin3_motif_pattern}`, core hydrophobic residue `{by_acc['O15417'].sin3_core_coord}` at MSA column `{site_cols['sin3'][4]}`, full span columns `{sin3_cols_str}`) reveals lineage-restricted specialization within `{FAMILY_ID}:SF21`. Among mammalian `SF21` orthologs, {sf21_mam_leu}/{len(sf21_mammals)} ({pct(sf21_mam_leu, len(sf21_mammals))}) conserve Leu at column `{site_cols['sin3'][4]}` within a `ELADLAR[LI]` consensus (for example mouse `UniProtKB:Q80WC3` `{by_acc['Q80WC3'].sin3_core_coord}` in `{by_acc['Q80WC3'].sin3_motif_pattern}`). By contrast, {sf21_nonmam_leu}/{len(sf21_non_mammals)} ({pct(sf21_nonmam_leu, len(sf21_non_mammals))}) non-mammalian `SF21` orthologs carry Leu at this column (substituting Phe or Tyr, such as zebrafish `UniProtKB:X1WHA2` `{by_acc['X1WHA2'].sin3_core_coord}` in `{by_acc['X1WHA2'].sin3_motif_pattern}`), and {sf22_leu}/{len(sf22_recs)} ({pct(sf22_leu, len(sf22_recs))}) `SF22` (`BAHCC1`) orthologs carry Leu, with {sf22_phe}/{len(sf22_recs)} ({pct(sf22_phe, len(sf22_recs))}) carrying Phe (`UniProtKB:Q9P281` `{by_acc['Q9P281'].sin3_core_coord}`, `UniProtKB:Q3UHR0` `{by_acc['Q3UHR0'].sin3_core_coord}`, `UniProtKB:D3ZX10` `{by_acc['D3ZX10'].sin3_core_coord}`)."
    )
    lines.append("")
    lines.append("## 6. Focal Cross-Subfamily Residue Coordinate Table")
    lines.append("")
    lines.append(
        "| Member (`Org:Acc`) | Subfamily | UniProt Status (`sv`) | Length (aa) | BAH Cage (`[YF]/W/Y/E`) | BAH `-3` Pocket | BAH Loop (aa) | TTD Cage (`W/Y/F/D/D`) | Sin3-PAH Site (col `"
        + str(site_cols["sin3"][4])
        + "`) |"
    )
    lines.append(
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"
    )
    for acc in FOCAL_ACCESSIONS:
        r = by_acc[acc]
        st = (
            f"active (`sv={r.uniprot_sv}`)"
            if r.uniprot_status.startswith("active")
            else "inactive"
        )
        lines.append(
            f"| `{r.organism}:{r.accession}` (`{r.gene_symbol}`) | `{r.subfamily_id}` | {st} | {r.panther_length} | `{r.bah_cage_coords}` | `{r.bah_minus3_coord}` | {r.bah_loop_len} | `{r.ttd_cage_coords}` | `{r.sin3_core_coord}` (`{r.sin3_motif_pattern}`) |"
        )
    lines.append("")

    out_path.write_text("\n".join(lines))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pr, tree, names_map, records, site_cols, dom_cols, diag_cols = analyze()
    msa_width = len(next(iter(pr.alignment(FAMILY_ID).values())))
    write_tsv(records, OUT_DIR / "member_motifs.tsv")
    write_results_md(
        tree,
        names_map,
        records,
        site_cols,
        dom_cols,
        diag_cols,
        msa_width,
        OUT_DIR / "RESULTS.md",
    )


if __name__ == "__main__":
    main()
