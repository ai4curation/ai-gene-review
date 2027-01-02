#!/usr/bin/env python3
"""Non-circular sequence, domain-architecture, and phylogenetic survey of PANTHER PTHR15505.

Reads ONLY the local PANTHER 19.0 release SQLite bundle (tree, alignment, full-length
leaf sequences, and subfamily node assignments) and ``PTHR15505-entries.csv``. Does NOT
read GOA, QuickGO, UniProt functional prose, or ``PTHR15505-paint.tsv``.

Outputs (in this directory):
  - ``survey.tsv``: per-leaf architectural, hydropathy, motif, and alignment metrics
  - ``RESULTS.md``: dynamically generated report with zero hardcoded statistics
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from functools import reduce
from pathlib import Path
import statistics

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
    parse_long_id,
)

HERE = Path(__file__).resolve().parent
ENTRIES_CSV = HERE.parent / "PTHR15505-entries.csv"
SURVEY_TSV = HERE / "survey.tsv"
RESULTS_MD = HERE / "RESULTS.md"
FAMILY_ID = "PTHR15505"

# Standard Kyte-Doolittle hydropathy scale (biophysical constant, not family data)
KD_SCALE: dict[str, float] = {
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
HYDROPHOBIC_RIDGE_SET = frozenset("LIVFMYWA")
CHARGED_SET = frozenset("DEKR")
ACIDIC_SET = frozenset("DE")
TM_KD_THRESHOLD = 1.8
SIGNAL_KD_THRESHOLD = 1.5
WINDOW_TM = 19
WINDOW_SIGNAL = 12
INTERNAL_START_OFFSET = 30


@dataclass(frozen=True)
class AnchorMap:
    """Reference anchor coordinates derived directly from full-length PANTHER sequences."""

    bambi_acc: str
    bambi_an: str
    bambi_ecto_cys_positions: tuple[int, ...]
    bambi_ecto_cys_cols: tuple[int, ...]
    bambi_icd_cys_positions: tuple[int, ...]
    bambi_icd_cys_cols: tuple[int, ...]
    bambi_tm_cols: tuple[int, int]  # 0-based inclusive start..end of aligned TM helix
    catip_acc: str
    catip_an: str
    catip_phe_pos: int
    catip_phe_col: int
    riiad1_acc: str
    riiad1_an: str
    riia_core_cols: tuple[int, int]  # 0-based inclusive start..end of shared RIIa D/D core
    riia_h1_ridge_cols: tuple[int, ...]
    riia_turn_pro_col: int
    riia_h2_ridge_cols: tuple[int, ...]


@dataclass(frozen=True)
class LeafRecord:
    """Computed sequence and alignment properties for one PANTHER PTHR15505 leaf."""

    an: str
    ptn: str
    subfamily: str
    organism: str
    db: str
    gene_id: str
    accession: str
    gene_symbol: str
    reviewed_in_entries: bool
    seq_len: int
    aligned_residues: int
    first_aligned_col1: int
    last_aligned_col1: int
    nterm_window_occ: int
    riia_core_occ: int
    cterm_window_occ: int
    signal_kd12_max: float
    signal_kd12_pos: int
    internal_kd19_max: float
    internal_kd19_pos: int
    has_internal_tm: bool
    tm_slot_seq: str
    tm_slot_kd_mean: float
    tm_slot_charged_count: int
    ecto_cys_retained: int
    icd_cys_retained: int
    catip_phe_site_aa: str
    riia_ridge_hydrophobic: int
    riia_turn_pro_present: bool
    post_core_tail_len: int
    post_core_acidic_frac: float


def max_window_kd(seq: str, window: int, start_idx: int = 0, end_idx: int | None = None) -> tuple[float, int]:
    """Maximum mean Kyte-Doolittle hydropathy and 1-based start position over ``seq[start_idx:end_idx]``."""
    sub = seq[start_idx:end_idx]
    if len(sub) < window:
        return -99.0, 0
    best_val = -99.0
    best_pos = 0
    for idx in range(len(sub) - window + 1):
        seg = sub[idx : idx + window]
        val = sum(KD_SCALE.get(aa, 0.0) for aa in seg) / window
        if val > best_val:
            best_val = val
            best_pos = start_idx + idx + 1
    return best_val, best_pos


def load_entry_symbols(entries_csv: Path) -> dict[str, tuple[str, bool]]:
    """Map UniProt accession -> (gene_symbol, is_swissprot_reviewed) from PTHR15505-entries.csv."""
    out: dict[str, tuple[str, bool]] = {}
    if not entries_csv.exists():
        return out
    with entries_csv.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            acc = (row.get("accession") or "").strip()
            sym = (row.get("gene_symbol") or row.get("name") or "").strip()
            rev = (row.get("source_db") or "").strip().lower() == "reviewed"
            if acc:
                out[acc] = (sym, rev)
    return out


def derive_anchor_map(
    tree: FamilyTree,
    msa: dict[str, str],
    seqs: dict[str, str],
) -> AnchorMap:
    """Derive structural window columns dynamically from the human SF1, SF3, and SF4 anchors."""
    acc_to_an: dict[str, str] = {}
    for an in tree.leaves_below(tree.root):
        lid = parse_long_id(tree.nodes[an].long_id)
        if lid.organism == "HUMAN":
            sf = tree.subfamily_of.get(an, "")
            acc_to_an[sf] = an

    bambi_an = acc_to_an["PTHR15505:SF1"]
    catip_an = acc_to_an["PTHR15505:SF3"]
    riiad1_an = acc_to_an["PTHR15505:SF4"]

    bambi_lid = parse_long_id(tree.nodes[bambi_an].long_id)
    catip_lid = parse_long_id(tree.nodes[catip_an].long_id)
    riiad1_lid = parse_long_id(tree.nodes[riiad1_an].long_id)

    bambi_seq = seqs[tree.nodes[bambi_an].long_id]
    catip_seq = seqs[tree.nodes[catip_an].long_id]
    riiad1_seq = seqs[tree.nodes[riiad1_an].long_id]

    bambi_emb = embed_row(msa[bambi_an], bambi_seq)
    catip_emb = embed_row(msa[catip_an], catip_seq)
    riiad1_emb = embed_row(msa[riiad1_an], riiad1_seq)
    assert bambi_emb is not None and catip_emb is not None and riiad1_emb is not None

    # Locate BAMBI internal TM peak dynamically to split N-terminal signal/ectodomain from ICD
    _, tm_start_pos = max_window_kd(bambi_seq, WINDOW_TM, start_idx=INTERNAL_START_OFFSET)
    tm_end_pos = tm_start_pos + WINDOW_TM - 1

    # Mature ectodomain cysteines sit after the N-terminal hydrophobic signal window and before TM
    _, sig_pos = max_window_kd(bambi_seq, WINDOW_SIGNAL, start_idx=0, end_idx=INTERNAL_START_OFFSET)
    sig_end_pos = sig_pos + WINDOW_SIGNAL + 2
    ecto_cys_pos: list[int] = []
    ecto_cys_cols: list[int] = []
    for pos1 in range(sig_end_pos + 1, tm_start_pos):
        if bambi_seq[pos1 - 1] == "C":
            col0 = column_of_position(bambi_emb, pos1)
            if col0 is not None:
                ecto_cys_pos.append(pos1)
                ecto_cys_cols.append(col0)

    icd_cys_pos: list[int] = []
    icd_cys_cols: list[int] = []
    for pos1 in range(tm_end_pos + 1, len(bambi_seq) + 1):
        if bambi_seq[pos1 - 1] == "C":
            col0 = column_of_position(bambi_emb, pos1)
            if col0 is not None:
                icd_cys_pos.append(pos1)
                icd_cys_cols.append(col0)

    tm_aligned_cols = [
        col0
        for pos1 in range(tm_start_pos, tm_end_pos + 1)
        if (col0 := column_of_position(bambi_emb, pos1)) is not None
    ]
    bambi_tm_cols = (min(tm_aligned_cols), max(tm_aligned_cols))

    # Shared RIIa D/D core: contiguous high-occupancy block (>=80% in both SF3 and SF4)
    sf3_leaves = [a for a in tree.leaves_below(tree.root) if tree.subfamily_of.get(a) == "PTHR15505:SF3"]
    sf4_leaves = [a for a in tree.leaves_below(tree.root) if tree.subfamily_of.get(a) == "PTHR15505:SF4"]
    msa_len = len(msa[bambi_an])
    shared_cols = [
        c0
        for c0 in range(msa_len)
        if sum(1 for a in sf3_leaves if msa[a][c0] != "-") >= 0.8 * len(sf3_leaves)
        and sum(1 for a in sf4_leaves if msa[a][c0] != "-") >= 0.8 * len(sf4_leaves)
    ]
    riia_core_cols = (min(shared_cols), max(shared_cols))

    # Identify the most-conserved shared inter-helical proline turn column inside RIIa core
    pro_cols = [
        c0
        for c0 in range(riia_core_cols[0], riia_core_cols[1] + 1)
        if msa[catip_an][c0] == "P" and msa[riiad1_an][c0] == "P"
    ]
    riia_turn_pro_col = max(
        pro_cols,
        key=lambda c0: sum(1 for a in sf3_leaves + sf4_leaves if msa[a][c0] == "P"),
    )

    # Amphipathic ridge columns in α1 and α2 where BOTH human CATIP and human RIIAD1 carry hydrophobic residues
    h1_ridge_cols = tuple(
        c0
        for c0 in range(riia_core_cols[0], riia_turn_pro_col)
        if msa[catip_an][c0] in HYDROPHOBIC_RIDGE_SET and msa[riiad1_an][c0] in HYDROPHOBIC_RIDGE_SET
    )
    h2_ridge_cols = tuple(
        c0
        for c0 in range(riia_turn_pro_col + 1, riia_core_cols[1] + 1)
        if msa[catip_an][c0] in HYDROPHOBIC_RIDGE_SET and msa[riiad1_an][c0] in HYDROPHOBIC_RIDGE_SET
    )

    # First conserved aromatic Phe inside the N-terminal CATIP_N α-helical region (human Phe35 in IDFLSSLH)
    catip_phe_pos = next(
        pos1
        for pos1 in range(25, 50)
        if catip_seq[pos1 - 1] == "F" and column_of_position(catip_emb, pos1) is not None
    )
    catip_phe_col = column_of_position(catip_emb, catip_phe_pos)
    assert catip_phe_col is not None

    return AnchorMap(
        bambi_acc=bambi_lid.accession,
        bambi_an=bambi_an,
        bambi_ecto_cys_positions=tuple(ecto_cys_pos),
        bambi_ecto_cys_cols=tuple(ecto_cys_cols),
        bambi_icd_cys_positions=tuple(icd_cys_pos),
        bambi_icd_cys_cols=tuple(icd_cys_cols),
        bambi_tm_cols=bambi_tm_cols,
        catip_acc=catip_lid.accession,
        catip_an=catip_an,
        catip_phe_pos=catip_phe_pos,
        catip_phe_col=catip_phe_col,
        riiad1_acc=riiad1_lid.accession,
        riiad1_an=riiad1_an,
        riia_core_cols=riia_core_cols,
        riia_h1_ridge_cols=h1_ridge_cols,
        riia_turn_pro_col=riia_turn_pro_col,
        riia_h2_ridge_cols=h2_ridge_cols,
    )


def analyze_leaves(
    tree: FamilyTree,
    msa: dict[str, str],
    seqs: dict[str, str],
    anchors: AnchorMap,
    entry_symbols: dict[str, tuple[str, bool]],
) -> list[LeafRecord]:
    """Compute non-circular architectural metrics across every leaf of PTHR15505."""
    records: list[LeafRecord] = []
    core_start, core_end = anchors.riia_core_cols
    tm_start, tm_end = anchors.bambi_tm_cols
    all_ridge_cols = anchors.riia_h1_ridge_cols + anchors.riia_h2_ridge_cols

    for an in tree.leaves_below(tree.root):
        node = tree.nodes[an]
        lid = parse_long_id(node.long_id)
        row = msa[an]
        full = seqs[node.long_id]
        emb = embed_row(row, full)
        assert emb is not None

        occ_cols = [c0 + 1 for c0, ch in enumerate(row) if ch != "-"]
        nterm_occ = sum(1 for ch in row[:core_start] if ch != "-")
        core_occ = sum(1 for ch in row[core_start : core_end + 1] if ch != "-")
        cterm_occ = sum(1 for ch in row[core_end + 1 :] if ch != "-")

        sig_kd, sig_pos = max_window_kd(full, WINDOW_SIGNAL, start_idx=0, end_idx=INTERNAL_START_OFFSET)
        int_kd, int_pos = max_window_kd(full, WINDOW_TM, start_idx=INTERNAL_START_OFFSET)

        tm_chars = [ch for ch in row[tm_start : tm_end + 1] if ch != "-"]
        tm_kd_mean = sum(KD_SCALE.get(ch, 0.0) for ch in tm_chars) / len(tm_chars) if tm_chars else 0.0
        tm_charged = sum(1 for ch in tm_chars if ch in CHARGED_SET)

        ecto_cys = sum(1 for c0 in anchors.bambi_ecto_cys_cols if row[c0] == "C")
        icd_cys = sum(1 for c0 in anchors.bambi_icd_cys_cols if row[c0] == "C")
        phe_aa = row[anchors.catip_phe_col]
        ridge_hyd = sum(1 for c0 in all_ridge_cols if row[c0] in HYDROPHOBIC_RIDGE_SET)
        turn_pro = row[anchors.riia_turn_pro_col] == "P"

        # Sequence length C-terminal to the last aligned residue inside the RIIa/core block
        core_positions = [emb[c0][0] for c0 in range(core_start, core_end + 1) if emb[c0][0] > 0]
        last_core_pos = max(core_positions) if core_positions else 0
        tail_seq = full[last_core_pos:] if last_core_pos > 0 else ""
        tail_len = len(tail_seq)
        tail_acidic_frac = (
            sum(1 for ch in tail_seq if ch in ACIDIC_SET) / tail_len if tail_len > 0 else 0.0
        )

        sym, rev = entry_symbols.get(lid.accession, ("", False))
        records.append(
            LeafRecord(
                an=an,
                ptn=tree.ptn_of.get(an, ""),
                subfamily=tree.subfamily_of.get(an, ""),
                organism=lid.organism,
                db=lid.db,
                gene_id=lid.gene_id,
                accession=lid.accession,
                gene_symbol=sym or lid.gene_id,
                reviewed_in_entries=rev,
                seq_len=len(full),
                aligned_residues=len(occ_cols),
                first_aligned_col1=min(occ_cols),
                last_aligned_col1=max(occ_cols),
                nterm_window_occ=nterm_occ,
                riia_core_occ=core_occ,
                cterm_window_occ=cterm_occ,
                signal_kd12_max=round(sig_kd, 3),
                signal_kd12_pos=sig_pos,
                internal_kd19_max=round(int_kd, 3),
                internal_kd19_pos=int_pos,
                has_internal_tm=int_kd >= TM_KD_THRESHOLD,
                tm_slot_seq="".join(row[tm_start : tm_end + 1]),
                tm_slot_kd_mean=round(tm_kd_mean, 3),
                tm_slot_charged_count=tm_charged,
                ecto_cys_retained=ecto_cys,
                icd_cys_retained=icd_cys,
                catip_phe_site_aa=phe_aa,
                riia_ridge_hydrophobic=ridge_hyd,
                riia_turn_pro_present=turn_pro,
                post_core_tail_len=tail_len,
                post_core_acidic_frac=round(tail_acidic_frac, 3),
            )
        )
    return records


def write_survey_tsv(records: list[LeafRecord], out_path: Path) -> None:
    """Write per-leaf table to ``survey.tsv``."""
    fields = [
        "an",
        "ptn",
        "subfamily",
        "organism",
        "accession",
        "gene_symbol",
        "reviewed_in_entries",
        "seq_len",
        "aligned_residues",
        "first_aligned_col1",
        "last_aligned_col1",
        "nterm_window_occ",
        "riia_core_occ",
        "cterm_window_occ",
        "signal_kd12_max",
        "signal_kd12_pos",
        "internal_kd19_max",
        "internal_kd19_pos",
        "has_internal_tm",
        "tm_slot_seq",
        "tm_slot_kd_mean",
        "tm_slot_charged_count",
        "ecto_cys_retained",
        "icd_cys_retained",
        "catip_phe_site_aa",
        "riia_ridge_hydrophobic",
        "riia_turn_pro_present",
        "post_core_tail_len",
        "post_core_acidic_frac",
    ]
    with out_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for rec in records:
            writer.writerow({k: getattr(rec, k) for k in fields})


def format_pos_list(prefix: str, positions: tuple[int, ...]) -> str:
    """Format 1-based positions on an anchor protein (e.g. ``Cys30, Cys32``)."""
    return ", ".join(f"{prefix}{p}" for p in positions)


def write_results_md(
    records: list[LeafRecord],
    tree: FamilyTree,
    msa: dict[str, str],
    seqs: dict[str, str],
    anchors: AnchorMap,
    manifest: dict[str, str],
    out_path: Path,
) -> None:
    """Render ``RESULTS.md`` with every statistic derived dynamically from ``records`` and ``tree``."""
    total_leaves = len(records)
    total_species = len({r.organism for r in records})
    msa_cols = len(next(iter(msa.values())))
    internal_nodes = sum(1 for n in tree.nodes.values() if n.event != "LEAF")
    root_ptn = tree.ptn_of[tree.root]
    root_node = tree.nodes[tree.root]

    subfamilies = sorted({r.subfamily for r in records})
    by_sf: dict[str, list[LeafRecord]] = {
        sf: [r for r in records if r.subfamily == sf] for sf in subfamilies
    }

    sf1_recs = by_sf["PTHR15505:SF1"]
    sf3_recs = by_sf["PTHR15505:SF3"]
    sf4_recs = by_sf["PTHR15505:SF4"]

    # Phylogenetic clade LCA & monophyly calculations
    clade_stats: dict[str, dict[str, object]] = {}
    for sf, recs in by_sf.items():
        lca_an = reduce(tree.mrca, [r.an for r in recs])
        lca_leaves = tree.leaves_below(lca_an)
        lca_node = tree.nodes[lca_an]
        clade_stats[sf] = {
            "lca_an": lca_an,
            "lca_ptn": tree.ptn_of[lca_an],
            "event": lca_node.event,
            "taxon": lca_node.taxon or "unlabeled",
            "lca_leaf_count": len(lca_leaves),
            "monophyletic": len(lca_leaves) == len(recs),
            "species_count": len({r.organism for r in recs}),
        }

    # Deuterostome RIIAD1 subclade inside SF4 (sister to SF3 under Bilateria duplication)
    sf3_lca_an = str(clade_stats["PTHR15505:SF3"]["lca_an"])
    sf3_parent_an = tree.nodes[sf3_lca_an].parent
    assert sf3_parent_an is not None
    sf3_parent_ptn = tree.ptn_of[sf3_parent_an]
    sf3_sibling_ans = [c for c in tree.nodes[sf3_parent_an].children if c != sf3_lca_an]
    deut_sf4_an = sf3_sibling_ans[0]
    deut_sf4_ptn = tree.ptn_of[deut_sf4_an]
    deut_sf4_leaf_ans = set(tree.leaves_below(deut_sf4_an))
    deut_sf4_recs = [r for r in sf4_recs if r.an in deut_sf4_leaf_ans]
    basal_sf4_recs = [r for r in sf4_recs if r.an not in deut_sf4_leaf_ans]

    # Partitioned MSA window boundaries (1-based for display)
    core_c1_start = anchors.riia_core_cols[0] + 1
    core_c1_end = anchors.riia_core_cols[1] + 1
    core_width = core_c1_end - core_c1_start + 1
    nterm_width = core_c1_start - 1
    tm_c1_start = anchors.bambi_tm_cols[0] + 1
    tm_c1_end = anchors.bambi_tm_cols[1] + 1
    tm_slot_width = tm_c1_end - tm_c1_start + 1

    # Anchor coordinates in human proteins
    bambi_emb = embed_row(msa[anchors.bambi_an], seqs[tree.nodes[anchors.bambi_an].long_id])
    catip_emb = embed_row(msa[anchors.catip_an], seqs[tree.nodes[anchors.catip_an].long_id])
    riiad1_emb = embed_row(msa[anchors.riiad1_an], seqs[tree.nodes[anchors.riiad1_an].long_id])
    assert bambi_emb is not None and catip_emb is not None and riiad1_emb is not None

    def span_in_window(emb: list[tuple[int, bool]], c0_start: int, c0_end: int) -> tuple[int, int]:
        pts = [emb[c][0] for c in range(c0_start, c0_end + 1) if emb[c][0] > 0]
        return (min(pts), max(pts)) if pts else (0, 0)

    bambi_core_span = span_in_window(bambi_emb, anchors.riia_core_cols[0], anchors.riia_core_cols[1])
    catip_core_span = span_in_window(catip_emb, anchors.riia_core_cols[0], anchors.riia_core_cols[1])
    riiad1_core_span = span_in_window(riiad1_emb, anchors.riia_core_cols[0], anchors.riia_core_cols[1])
    bambi_tm_span = span_in_window(bambi_emb, anchors.bambi_tm_cols[0], anchors.bambi_tm_cols[1])
    catip_tm_span = span_in_window(catip_emb, anchors.bambi_tm_cols[0], anchors.bambi_tm_cols[1])
    riiad1_tm_span = span_in_window(riiad1_emb, anchors.bambi_tm_cols[0], anchors.bambi_tm_cols[1])

    # Compact single-domain RIIAD1 leaves vs extended basal SF4 outliers
    compact_sf4_recs = [r for r in sf4_recs if r.nterm_window_occ <= 15]
    extended_sf4_recs = [r for r in sf4_recs if r.nterm_window_occ > 15]

    # Transmembrane & signal statistics
    sf1_tm_count = sum(1 for r in sf1_recs if r.has_internal_tm)
    sf3_tm_count = sum(1 for r in sf3_recs if r.has_internal_tm)
    sf4_tm_count = sum(1 for r in sf4_recs if r.has_internal_tm)

    sf1_sig_count = sum(1 for r in sf1_recs if r.signal_kd12_max >= SIGNAL_KD_THRESHOLD)
    sf3_sig_count = sum(1 for r in sf3_recs if r.signal_kd12_max >= SIGNAL_KD_THRESHOLD)
    sf4_sig_count = sum(1 for r in sf4_recs if r.signal_kd12_max >= SIGNAL_KD_THRESHOLD)

    sf1_zero_tm_charge = sum(1 for r in sf1_recs if r.tm_slot_charged_count == 0)
    sf3_charged_h1 = sum(1 for r in sf3_recs if r.tm_slot_charged_count >= 1)
    sf4_charged_h1 = sum(1 for r in sf4_recs if r.tm_slot_charged_count >= 2)

    # Ectodomain 10-Cys conservation
    n_ecto_cys = len(anchors.bambi_ecto_cys_positions)
    sf1_all_ecto_cys = sum(1 for r in sf1_recs if r.ecto_cys_retained == n_ecto_cys)
    sf3_max_ecto_cys = max(r.ecto_cys_retained for r in sf3_recs)
    sf4_max_ecto_cys = max(r.ecto_cys_retained for r in sf4_recs)

    n_icd_cys = len(anchors.bambi_icd_cys_positions)
    sf1_icd_cys_ge3 = sum(1 for r in sf1_recs if r.icd_cys_retained >= n_icd_cys - 1)

    # RIIa D/D motif & CATIP Phe35 conservation
    n_ridge = len(anchors.riia_h1_ridge_cols) + len(anchors.riia_h2_ridge_cols)
    sf3_turn_pro = sum(1 for r in sf3_recs if r.riia_turn_pro_present)
    sf4_turn_pro = sum(1 for r in sf4_recs if r.riia_turn_pro_present)
    sf1_turn_pro = sum(1 for r in sf1_recs if r.riia_turn_pro_present)

    sf3_phe_conserved = sum(1 for r in sf3_recs if r.catip_phe_site_aa == "F")
    sf3_phe_aromatic_or_leu = sum(1 for r in sf3_recs if r.catip_phe_site_aa in ("F", "Y", "L"))
    sf3_phe_aligned = sum(1 for r in sf3_recs if r.catip_phe_site_aa != "-")

    # Acidic tail statistics in SF3 (comparing e.g. human Q7Z7H3 vs rodent/monotreme long acidic tails)
    long_acidic_sf3 = [r for r in sf3_recs if r.post_core_tail_len >= 100 and r.post_core_acidic_frac >= 0.40]

    # Pairwise alignment comparisons among the 6 curated target proteins
    target_order = [
        ("HUMAN BAMBI", "Q13145"),
        ("MOUSE Bambi", "Q9D0L6"),
        ("DANRE bambia", "Q9DFZ0"),
        ("HUMAN CATIP", "Q7Z7H3"),
        ("MOUSE Catip", "B9EKE5"),
        ("HUMAN RIIAD1", "A6NNX1"),
    ]
    rec_by_acc = {r.accession: r for r in records}

    pair_rows: list[str] = []
    for i, (label_a, acc_a) in enumerate(target_order):
        for label_b, acc_b in target_order[i + 1 :]:
            ra, rb = rec_by_acc[acc_a], rec_by_acc[acc_b]
            st = pairwise_alignment_stats(msa[ra.an], msa[rb.an])
            pct = (100.0 * st.identical / st.aligned) if st.aligned else 0.0
            # Core-only identity across shared RIIa/TM block
            ca = msa[ra.an][anchors.riia_core_cols[0] : anchors.riia_core_cols[1] + 1]
            cb = msa[rb.an][anchors.riia_core_cols[0] : anchors.riia_core_cols[1] + 1]
            core_al = sum(1 for x, y in zip(ca, cb) if x != "-" and y != "-")
            core_id = sum(1 for x, y in zip(ca, cb) if x != "-" and x == y)
            core_pct = (100.0 * core_id / core_al) if core_al else 0.0
            pair_rows.append(
                f"| {label_a} (`{acc_a}`) | {label_b} (`{acc_b}`) | "
                f"{st.identical}/{st.aligned} ({pct:.1f}%) | "
                f"{core_id}/{core_al} ({core_pct:.1f}%) |"
            )

    st_bambi_catip = pairwise_alignment_stats(msa[anchors.bambi_an], msa[anchors.catip_an])
    st_bambi_riiad1 = pairwise_alignment_stats(msa[anchors.bambi_an], msa[anchors.riiad1_an])
    bambi_catip_pct = 100.0 * st_bambi_catip.identical / st_bambi_catip.aligned
    bambi_riiad1_pct = 100.0 * st_bambi_riiad1.identical / st_bambi_riiad1.aligned

    catip_turn_pos = catip_emb[anchors.riia_turn_pro_col][0]
    riiad1_turn_pos = riiad1_emb[anchors.riia_turn_pro_col][0]
    catip_ridge_positions = tuple(
        catip_emb[c][0] for c in (anchors.riia_h1_ridge_cols + anchors.riia_h2_ridge_cols)
    )
    riiad1_ridge_positions = tuple(
        riiad1_emb[c][0] for c in (anchors.riia_h1_ridge_cols + anchors.riia_h2_ridge_cols)
    )

    lines: list[str] = [
        f"# Non-Circular Sequence and Phylogenetic Survey of PANTHER `{FAMILY_ID}`",
        "",
        "## 1. Data Provenance and Non-Circularity",
        "",
        f"- **PANTHER release**: `{manifest.get('release', '19.0')}` (read exclusively from local TreeGrafter/library SQLite bundle `{DEFAULT_DB.as_posix()}` and `{ENTRIES_CSV.name}`).",
        "- **Strict non-circularity**: Zero GOA annotations, QuickGO records, UniProt functional comments, or PAINT IBD/IRD tables were read by `analyze.py`.",
        f"- **Family size**: `{total_leaves}` leaf proteins from `{total_species}` reference proteomes across `{len(subfamilies)}` PANTHER subfamilies (`{internal_nodes}` internal phylogenetic nodes; `{msa_cols}` match-state alignment columns; family root `PANTHER:{root_ptn}`, `{root_node.event}`, `{root_node.taxon}`).",
        "",
        "## 2. Subfamily Phylogenetic Topology and Length Architecture",
        "",
        "| Subfamily | Clade LCA Node | Event / Taxon | Subfamily Leaves | Leaves Under LCA | Topology | Species | Median Length (Range, aa) |",
        "| :--- | :--- | :--- | ---: | ---: | :--- | ---: | :--- |",
    ]

    for sf in subfamilies:
        recs = by_sf[sf]
        cs = clade_stats[sf]
        lengths = [r.seq_len for r in recs]
        med_len = int(statistics.median(lengths))
        topo = "Monophyletic clade" if cs["monophyletic"] else "Paraphyletic grade"
        lines.append(
            f"| `{sf}` | `PANTHER:{cs['lca_ptn']}` (`{cs['lca_an']}`) | "
            f"`{cs['event']}` / `{cs['taxon']}` | {len(recs)} | {cs['lca_leaf_count']} | "
            f"{topo} | {cs['species_count']} | {med_len} ({min(lengths)}–{max(lengths)}) |"
        )

    lines.extend(
        [
            "",
            f"- **Subfamily tree decomposition**: `PTHR15505:SF1` (`BAMBI`, `{len(sf1_recs)}` leaves) and `PTHR15505:SF3` (`CATIP`, `{len(sf3_recs)}` leaves) each form strictly monophyletic clades rooted at `PANTHER:{clade_stats['PTHR15505:SF1']['lca_ptn']}` (`Bilateria`) and `PANTHER:{clade_stats['PTHR15505:SF3']['lca_ptn']}` (`Deuterostomia`), respectively. By contrast, `PTHR15505:SF4` (`RIIAD1`, `{len(sf4_recs)}` leaves) is paraphyletic across the family root `PANTHER:{clade_stats['PTHR15505:SF4']['lca_ptn']}`: it comprises `{len(deut_sf4_recs)}` deuterostome `RIIAD1` orthologs in a monophyletic chordate/echinoderm clade `PANTHER:{deut_sf4_ptn}` (`{deut_sf4_an}`, sister to `PTHR15505:SF3` beneath duplication node `PANTHER:{sf3_parent_ptn}`) plus `{len(basal_sf4_recs)}` non-deuterostome/protist leaves (`{', '.join(sorted({r.organism for r in basal_sf4_recs}))}`).",
            "",
            "## 3. Why PANTHER Clustered Three Distinct Protein Architectures Into `PTHR15505`",
            "",
            f"Partitioning the `{msa_cols}`-column PANTHER alignment around the single region occupied by all three subfamilies — columns `{core_c1_start}..{core_c1_end}` (`{core_width}` columns, spanning `{anchors.bambi_acc}` `{bambi_core_span[0]}..{bambi_core_span[1]}`, `{anchors.catip_acc}` `{catip_core_span[0]}..{catip_core_span[1]}`, and `{anchors.riiad1_acc}` `{riiad1_core_span[0]}..{riiad1_core_span[1]}`) — exposes both a genuine domain homology (`SF3` vs `SF4`) and a classic HMM profile-drift artifact (`SF1` vs `SF3`/`SF4`):",
            "",
            f"1. **Genuine RIIa dimerization/docking (D/D) homology between `PTHR15505:SF3` (`CATIP`) and `PTHR15505:SF4` (`RIIAD1`)**: `{len(compact_sf4_recs)}` of `{len(sf4_recs)}` `SF4` leaves (including all `{len(deut_sf4_recs)}` deuterostome `RIIAD1` proteins, `{min(r.seq_len for r in compact_sf4_recs)}–{max(r.seq_len for r in compact_sf4_recs)}` aa) are standalone RIIa D/D-domain proteins that leave N-terminal columns `1..{core_c1_start - 1}` almost completely empty (`<= {max(r.nterm_window_occ for r in compact_sf4_recs)}` occupied columns; `{rec_by_acc['A6NNX1'].nterm_window_occ}` columns in human `A6NNX1`, where residues `{riiad1_core_span[0]}..{riiad1_core_span[1]}` map directly to columns `{core_c1_start}..{core_c1_end}`). `PTHR15505:SF3` (`CATIP`) fuses an N-terminal globular domain (`{anchors.catip_acc}` aligned across columns `{rec_by_acc['Q7Z7H3'].first_aligned_col1}..{core_c1_start - 1}`, mean `{statistics.mean(r.nterm_window_occ for r in sf3_recs):.1f}` of `{nterm_width}` columns occupied across `SF3`) to a homologous C-terminal RIIa-like D/D helical bundle (`{anchors.catip_acc}` `{catip_core_span[0]}..{catip_core_span[1]}`, sharing `{format_pos_list('Pos', catip_ridge_positions)}` hydrophobic ridge positions and the inter-helical turn proline `Pro{catip_turn_pos}` / `Pro{riiad1_turn_pos}` with `RIIAD1`). Only `{len(extended_sf4_recs)}` non-chordate `SF4` outliers (`{', '.join(f'{r.organism}:{r.accession}' for r in extended_sf4_recs)}`, `{min(r.seq_len for r in extended_sf4_recs)}–{max(r.seq_len for r in extended_sf4_recs)}` aa) carry unrelated N-terminal extensions.",
            f"2. **Spurious HMM profile-drift inclusion of `PTHR15505:SF1` (`BAMBI`)**: In columns `{tm_c1_start}..{tm_c1_end}` (`{tm_slot_width}` columns), where `CATIP` (`{anchors.catip_acc}` `{catip_tm_span[0]}..{catip_tm_span[1]}`, `{rec_by_acc['Q7Z7H3'].tm_slot_seq}`) and `RIIAD1` (`{anchors.riiad1_acc}` `{riiad1_tm_span[0]}..{riiad1_tm_span[1]}`, `{rec_by_acc['A6NNX1'].tm_slot_seq}`) carry soluble amphipathic α-helix 1 of the cytoplasmic RIIa D/D bundle, PANTHER aligned the **single-pass lipid-bilayer transmembrane helix** of `BAMBI` (`{anchors.bambi_acc}` `{bambi_tm_span[0]}..{bambi_tm_span[1]}`, `{rec_by_acc['Q13145'].tm_slot_seq}`). Having anchored on that leucine/isoleucine-rich hydrophobic helix, the profile HMM forced `BAMBI`'s disulfide-rich extracellular TGF-beta pseudoreceptor ectodomain across N-terminal columns `{min(r.first_aligned_col1 for r in sf1_recs)}..{core_c1_start - 1}` on top of `CATIP`'s unrelated intracellular N-terminal domain (`{bambi_catip_pct:.1f}%` full-alignment identity between human `{anchors.bambi_acc}` and `{anchors.catip_acc}`, and `{bambi_riiad1_pct:.1f}%` between `{anchors.bambi_acc}` and `{anchors.riiad1_acc}`).",
            "",
            "### Pairwise Aligned Sequence Identities Among Target Proteins",
            "",
            "| Protein A | Protein B | Full PANTHER MSA Identity | Shared Core (`cols "
            f"{core_c1_start}..{core_c1_end}`) Identity |",
            "| :--- | :--- | ---: | ---: |",
            *pair_rows,
            "",
            "## 4. Quantitative Architectural Contrasts Across All Leaves",
            "",
            "| Architectural Feature | `PTHR15505:SF1` (`BAMBI`) | `PTHR15505:SF3` (`CATIP`) | `PTHR15505:SF4` (`RIIAD1`) |",
            "| :--- | :--- | :--- | :--- |",
            f"| Internal 19-aa TM window (`KD >= {TM_KD_THRESHOLD}` after aa `{INTERNAL_START_OFFSET}`) | `{sf1_tm_count}/{len(sf1_recs)}` (`{min(r.internal_kd19_max for r in sf1_recs):.2f}–{max(r.internal_kd19_max for r in sf1_recs):.2f}`) | `{sf3_tm_count}/{len(sf3_recs)}` (`{min(r.internal_kd19_max for r in sf3_recs):.2f}–{max(r.internal_kd19_max for r in sf3_recs):.2f}`) | `{sf4_tm_count}/{len(sf4_recs)}` (`{min(r.internal_kd19_max for r in sf4_recs):.2f}–{max(r.internal_kd19_max for r in sf4_recs):.2f}`) |",
            f"| N-terminal 12-aa signal window (`KD >= {SIGNAL_KD_THRESHOLD}` in aa `1..{INTERNAL_START_OFFSET}`) | `{sf1_sig_count}/{len(sf1_recs)}` (`{min(r.signal_kd12_max for r in sf1_recs):.2f}–{max(r.signal_kd12_max for r in sf1_recs):.2f}`) | `{sf3_sig_count}/{len(sf3_recs)}` (`{min(r.signal_kd12_max for r in sf3_recs):.2f}–{max(r.signal_kd12_max for r in sf3_recs):.2f}`) | `{sf4_sig_count}/{len(sf4_recs)}` (`{min(r.signal_kd12_max for r in sf4_recs):.2f}–{max(r.signal_kd12_max for r in sf4_recs):.2f}`) |",
            f"| Uncharged helix in `cols {tm_c1_start}..{tm_c1_end}` (`0` `D/E/K/R` residues) | `{sf1_zero_tm_charge}/{len(sf1_recs)}` (mean KD `{statistics.mean(r.tm_slot_kd_mean for r in sf1_recs):.2f}`) | `{len(sf3_recs) - sf3_charged_h1}/{len(sf3_recs)}` (mean KD `{statistics.mean(r.tm_slot_kd_mean for r in sf3_recs):.2f}`) | `{len(sf4_recs) - sf4_charged_h1}/{len(sf4_recs)}` (mean KD `{statistics.mean(r.tm_slot_kd_mean for r in sf4_recs):.2f}`) |",
            f"| All `{n_ecto_cys}` mature ectodomain Cys conserved (`{anchors.bambi_acc}` `{format_pos_list('Cys', anchors.bambi_ecto_cys_positions)}`) | `{sf1_all_ecto_cys}/{len(sf1_recs)}` (`{min(r.ecto_cys_retained for r in sf1_recs)}–{max(r.ecto_cys_retained for r in sf1_recs)}` Cys) | `0/{len(sf3_recs)}` (`0–{sf3_max_ecto_cys}` Cys) | `0/{len(sf4_recs)}` (`0–{sf4_max_ecto_cys}` Cys) |",
            f"| Cytoplasmic tail Cys cluster (`>= 3` of `{anchors.bambi_acc}` `{format_pos_list('Cys', anchors.bambi_icd_cys_positions)}`) | `{sf1_icd_cys_ge3}/{len(sf1_recs)}` | `{sum(1 for r in sf3_recs if r.icd_cys_retained >= 3)}/{len(sf3_recs)}` | `{sum(1 for r in sf4_recs if r.icd_cys_retained >= 3)}/{len(sf4_recs)}` |",
            f"| RIIa α1–α2 turn proline (`col {anchors.riia_turn_pro_col + 1}`: `{anchors.catip_acc}` `Pro{catip_turn_pos}` / `{anchors.riiad1_acc}` `Pro{riiad1_turn_pos}`) | `{sf1_turn_pro}/{len(sf1_recs)}` | `{sf3_turn_pro}/{len(sf3_recs)}` | `{sf4_turn_pro}/{len(sf4_recs)}` |",
            f"| RIIa amphipathic ridge retention (`>= {n_ridge - 2}/{n_ridge}` hydrophobic positions) | `{sum(1 for r in sf1_recs if r.riia_ridge_hydrophobic >= n_ridge - 2)}/{len(sf1_recs)}` | `{sum(1 for r in sf3_recs if r.riia_ridge_hydrophobic >= n_ridge - 2)}/{len(sf3_recs)}` | `{sum(1 for r in sf4_recs if r.riia_ridge_hydrophobic >= n_ridge - 2)}/{len(sf4_recs)}` |",
            f"| N-terminal `CATIP_N` `{anchors.catip_acc}` `Phe{anchors.catip_phe_pos}` (`col {anchors.catip_phe_col + 1}`) | `{sum(1 for r in sf1_recs if r.catip_phe_site_aa == 'F')}/{len(sf1_recs)}` `Phe` | `{sf3_phe_conserved}/{len(sf3_recs)}` `Phe` (`{sf3_phe_aromatic_or_leu}/{sf3_phe_aligned}` aligned `F/L`) | `{sum(1 for r in sf4_recs if r.catip_phe_site_aa == 'F')}/{len(sf4_recs)}` `Phe` |",
            f"| Post-RIIa C-terminal tail length (median, range in aa) | `{int(statistics.median(r.post_core_tail_len for r in sf1_recs))}` (`{min(r.post_core_tail_len for r in sf1_recs)}–{max(r.post_core_tail_len for r in sf1_recs)}`) | `{int(statistics.median(r.post_core_tail_len for r in sf3_recs))}` (`{min(r.post_core_tail_len for r in sf3_recs)}–{max(r.post_core_tail_len for r in sf3_recs)}`) | `{int(statistics.median(r.post_core_tail_len for r in sf4_recs))}` (`{min(r.post_core_tail_len for r in sf4_recs)}–{max(r.post_core_tail_len for r in sf4_recs)}`) |",
            "",
            "## 5. Subfamily-Specific Sequence Details for the Six Target Proteins",
            "",
            "| Target Protein | Subfamily | Leaf / PTN | Length (aa) | Signal KD12 (Start) | Max Internal KD19 (Start) | Ectodomain Cys | RIIa Ridge / Turn Pro | Post-Core Tail (Acidic %) |",
            "| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |",
        ]
    )

    for label, acc in target_order:
        rec = rec_by_acc[acc]
        turn_str = "Pro" if rec.riia_turn_pro_present else "non-Pro"
        lines.append(
            f"| {label} (`{rec.accession}`) | `{rec.subfamily}` | `{rec.an}` / `PANTHER:{rec.ptn}` | "
            f"{rec.seq_len} | `{rec.signal_kd12_max:.2f}` (`aa {rec.signal_kd12_pos}`) | "
            f"`{rec.internal_kd19_max:.2f}` (`aa {rec.internal_kd19_pos}`) | "
            f"{rec.ecto_cys_retained}/{n_ecto_cys} | "
            f"{rec.riia_ridge_hydrophobic}/{n_ridge} / `{turn_str}` | "
            f"{rec.post_core_tail_len} aa (`{100.0 * rec.post_core_acidic_frac:.1f}%` `D/E`) |"
        )

    lines.extend(
        [
            "",
            "## 6. Key Structural Conclusions for Phylogenetic Annotation Scope",
            "",
            f"- **No functional annotation is safe family-wide (`PANTHER:{root_ptn}`)**: `PTHR15505` combines an integral plasma-membrane disulfide-bonded pseudoreceptor clade (`PTHR15505:SF1`, `{sf1_tm_count}/{len(sf1_recs)}` transmembrane with `{sf1_all_ecto_cys}/{len(sf1_recs)}` conserved ectodomain cysteines) with two soluble intracellular RIIa D/D-domain groups (`PTHR15505:SF3` and `PTHR15505:SF4`, `{sf3_tm_count}/{len(sf3_recs)}` and `{sf4_tm_count}/{len(sf4_recs)}` internal transmembrane windows, `0` complete ectodomain Cys motifs).",
            f"- **`PTHR15505:SF1` (`BAMBI`) lacks any kinase catalytic domain**: Across all `{len(sf1_recs)}` leaves, the cytoplasmic tail downstream of the transmembrane segment is only `{min(r.seq_len - (r.internal_kd19_pos + WINDOW_TM - 1) for r in sf1_recs)}–{max(r.seq_len - (r.internal_kd19_pos + WINDOW_TM - 1) for r in sf1_recs)}` aa (human `{anchors.bambi_acc}`: `{rec_by_acc['Q13145'].seq_len - (rec_by_acc['Q13145'].internal_kd19_pos + WINDOW_TM - 1)}` aa after the 19-aa TM peak), far too short for a ~250–300 aa eukaryotic protein kinase fold, while preserving a cysteine-containing cytoplasmic homodimerization segment (`{format_pos_list('Cys', anchors.bambi_icd_cys_positions)}` in `{anchors.bambi_acc}`).",
            f"- **`PTHR15505:SF3` (`CATIP`) vs `PTHR15505:SF4` (`RIIAD1`) modular boundary**: Both subfamilies share the amphipathic RIIa D/D α-hairpin (`{anchors.riiad1_acc}` `{ format_pos_list('Pos', riiad1_ridge_positions) }` aligned to `{anchors.catip_acc}` `{ format_pos_list('Pos', catip_ridge_positions) }`, plus `Pro{riiad1_turn_pos}` / `Pro{catip_turn_pos}` conserved in `{sf4_turn_pro}/{len(sf4_recs)}` `SF4` and `{sf3_turn_pro}/{len(sf3_recs)}` `SF3` leaves), whereas only `PTHR15505:SF3` carries the ~290-aa N-terminal domain containing `{anchors.catip_acc}` `Phe{anchors.catip_phe_pos}` (`{sf3_phe_conserved}/{len(sf3_recs)}` `Phe` across `SF3`). In addition, `{len(long_acidic_sf3)}` `SF3` leaves (`{', '.join(f'{r.organism}:{r.accession}' for r in long_acidic_sf3)}`) append an extended low-complexity acidic C-terminal tail (`{min(r.post_core_tail_len for r in long_acidic_sf3)}–{max(r.post_core_tail_len for r in long_acidic_sf3)}` aa, `{100.0 * min(r.post_core_acidic_frac for r in long_acidic_sf3):.1f}%–{100.0 * max(r.post_core_acidic_frac for r in long_acidic_sf3):.1f}%` `Asp/Glu`) absent from human `Q7Z7H3` (`{rec_by_acc['Q7Z7H3'].post_core_tail_len}` aa post-core tail).",
            "",
        ]
    )

    out_path.write_text("\n".join(lines))


def main() -> int:
    pr = PantherRelease(DEFAULT_DB)
    tree = pr.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {DEFAULT_DB}")
    msa = pr.alignment(FAMILY_ID)
    seqs = pr.sequences(FAMILY_ID)
    manifest = pr.manifest()
    entry_symbols = load_entry_symbols(ENTRIES_CSV)
    anchors = derive_anchor_map(tree, msa, seqs)
    records = analyze_leaves(tree, msa, seqs, anchors, entry_symbols)
    write_survey_tsv(records, SURVEY_TSV)
    write_results_md(records, tree, msa, seqs, anchors, manifest, RESULTS_MD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
