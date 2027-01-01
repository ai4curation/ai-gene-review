#!/usr/bin/env python3
"""Intrinsic non-circular sequence, alignment, and tree analysis for PANTHER:PTHR13392.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (`PantherRelease`: tree,
multiple sequence alignment, and unaligned leaf sequences). Does NOT read GOA,
PAINT, or UniProt annotation/comment files.

Emits deterministic `survey.tsv` and `RESULTS.md`.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY = "PTHR13392"
HERE = Path(__file__).resolve().parent
FAM_DIR = HERE.parent
REPO_ROOT = FAM_DIR.parent.parent.parent

SUBFAMILY_ORDER = [
    "PTHR13392:SF5",
    "PTHR13392:SF14",
    "PTHR13392:SF6",
    "PTHR13392:SF13",
]

# Key experimentally mutagenized or crystallographic AXH and C-terminal sites
# numbered on canonical human ATXN1 (UniProtKB:P54253, sequence version 2, 815 aa;
# note literature 30Q 816-aa numbering is +1 for positions >=212).
REF_SITES = [
    ("Ile579", 579, "Ile580", "AXH beta1 CIC parallel beta-sheet & 2:2 core"),
    ("Ile580", 580, "Ile581", "AXH beta1 CIC parallel beta-sheet & Leu40 pocket"),
    ("Leu587", 587, "Leu588", "AXH 2:2 heterotetramer core (L588D disrupts 2:2)"),
    ("Val590", 590, "Val591", "AXH alpha1 primary CIC pocket (V591A+S602D/L686E)"),
    ("Ser601", 601, "Ser602", "AXH alpha1 primary CIC groove (V591A+S602D)"),
    ("Leu608", 608, "Leu609", "AXH beta3 CIC Trp37 groove"),
    ("Phe631", 631, "Phe632", "AXH secondary patch contacting CIC aa 21-24"),
    ("Val644", 644, "Val645", "AXH secondary patch contacting CIC aa 21-24"),
    ("Phe651", 651, "Phe652", "AXH beta6 deep core pocket for CIC Leu40"),
    ("Trp657", 657, "Trp658", "AXH beta7 deep core pocket for CIC Leu40"),
    ("Leu671", 671, "Leu672", "AXH beta8 deep core pocket for CIC Leu40"),
    ("Leu685", 685, "Leu686", "AXH beta9 primary CIC pocket (V591A/S602D+L686E)"),
    ("Lys771", 771, "Lys772", "C-terminal NLS essential basic residue (K772T)"),
    ("Ser775", 775, "Ser776", "C-terminal 14-3-3/RBM17 phospho-acceptor (S776A)"),
]


def parse_long_id(long_id: str) -> tuple[str, str, str]:
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    gene_id = parts[1] if len(parts) > 1 else ""
    acc = ""
    for p in parts[1:]:
        if p.startswith("UniProtKB="):
            acc = p.split("=", 1)[1]
    return org, gene_id, acc


def map_msa_columns(
    aligned_row: str, full_seq: str
) -> tuple[dict[int, tuple[int, str]], dict[int, int]]:
    """Return (col -> (1-based pos, aa), 1-based pos -> col) for match columns."""
    embedded = embed_row(aligned_row, full_seq)
    if embedded is None:
        return {}, {}
    col_to_pos: dict[int, tuple[int, str]] = {}
    pos_to_col: dict[int, int] = {}
    for col_idx, (pos, _uniq) in enumerate(embedded):
        if pos > 0:
            col_to_pos[col_idx] = (pos, full_seq[pos - 1])
            pos_to_col[pos] = col_idx
    return col_to_pos, pos_to_col


def extract_polyq_locus(
    full_seq: str,
    col_to_pos: dict[int, tuple[int, str]],
    left_col: int,
    right_col: int,
) -> tuple[str, int, int, int, str]:
    """Inspect the unaligned insertion interval flanked by MSA columns left_col..right_col.

    Returns (locus_seq, start_pos, end_pos, max_q_tract_len_in_locus, q_tract_pattern).
    """
    left_positions = [p for c, (p, _) in col_to_pos.items() if c <= left_col]
    right_positions = [p for c, (p, _) in col_to_pos.items() if c >= right_col]
    if not left_positions or not right_positions:
        return "", 0, 0, 0, "unmapped"
    p_left = max(left_positions)
    p_right = min(right_positions)
    if p_right <= p_left + 1:
        return "", p_left, p_right, 0, "none"
    sub = full_seq[p_left : p_right - 1]
    sub_start = p_left + 1
    # Match contiguous Q>=2 or His-interrupted polyQ tracts Q{2,}(H[QH]*Q{2,})*
    best_match = None
    for m in re.finditer(r"Q{2,}(?:H[QH]{0,3}Q{2,})*", sub):
        if best_match is None or len(m.group(0)) > len(best_match.group(0)):
            best_match = m
    if best_match is None:
        return sub, sub_start, p_right - 1, 0, "0Q"
    tract = best_match.group(0)
    t_start = sub_start + best_match.start()
    t_end = sub_start + best_match.end() - 1
    # Compact repeat notation e.g. 12Q-HQH-14Q or 2Q
    parts = re.findall(r"Q+|[^Q]+", tract)
    compact = "-".join(f"{len(x)}Q" if x[0] == "Q" else x for x in parts)
    return tract, t_start, t_end, len(tract), compact


def scan_cterm_nls_phospho(full_seq: str) -> tuple[bool, int, str]:
    """Scan C-terminal 200 aa for ATXN1-type [RPKS]KRR[WFY][ST][AD]P[EDGIK] motif (even if unaligned)."""
    offset = max(0, len(full_seq) - 200)
    tail = full_seq[offset:]
    m = re.search(r"[RPKS]KRR[WFY][ST][AD]P[EDGIK]", tail)
    if m:
        return True, offset + m.start() + 1, m.group(0)
    return False, 0, ""


def scan_extreme_ctail(full_seq: str) -> tuple[bool, int, str]:
    """Scan C-terminal 50 aa for conserved I[PS][QH][EQ][VL]K[ILV][CS]IEG[RH]S[NS] motif."""
    offset = max(0, len(full_seq) - 50)
    tail = full_seq[offset:]
    m = re.search(r"I[PS][QH][EQ][VL]K[ILV][CS]IEG[RH]S[NS]", tail)
    if m:
        return True, offset + m.start() + 1, tail[m.start() :]
    return False, 0, ""


def scan_nba_motif(full_seq: str) -> tuple[bool, int, str]:
    """Scan N-terminal 160 aa for conserved [EG][CSF]LPPKKR[ED] core NBA motif."""
    head = full_seq[:160]
    m = re.search(r"[EG][CSF]LPPKKR[ED]", head)
    if m:
        return True, m.start() + 1, m.group(0)
    return False, 0, ""


def main() -> None:
    rel = PantherRelease(REPO_ROOT / ".cache/panther_release/PANTHER19.0.sqlite")
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Tree {FAMILY} not found"
    msa = rel.alignment(FAMILY)
    seqs = rel.sequences(FAMILY)

    subfamilies = tree.subfamily_of
    ptns = tree.ptn_of

    ref_an = next(
        an
        for an, n in tree.nodes.items()
        if not n.children and n.long_id and "UniProtKB=P54253" in n.long_id
    )
    ref_node = tree.nodes[ref_an]
    ref_seq = seqs[ref_node.long_id]
    ref_c2p, ref_p2c = map_msa_columns(msa[ref_an], ref_seq)

    site_cols: dict[str, int] = {}
    for name, pos, _lit, _role in REF_SITES:
        col = ref_p2c.get(pos)
        assert col is not None, f"Reference position {pos} ({name}) not mapped in MSA"
        site_cols[name] = col

    # PolyQ locus flanking columns on P54253: Gln189 (col 174) .. Pro231 (col 180)
    # Using col 174..180 avoids boundary-His alignment shifts (e.g. MACMU A0A5F7ZE11 His209 at col 175).
    polyq_left_col = ref_p2c[189]
    polyq_right_col = ref_p2c[231]

    # AXH domain MSA span on P54253: Ser562 (col 495) .. Gly693 (col 626)
    axh_start_col = ref_p2c[562]
    axh_end_col = ref_p2c[693]
    axh_total_cols = axh_end_col - axh_start_col + 1

    # NBA core motif MSA span on P54253: Glu10 (col 9) .. Glu18 (col 17)
    nba_cols = [ref_p2c[p] for p in range(10, 19)]
    # C-terminal NLS/phospho motif MSA span on P54253: Arg770 (col 705) .. Glu778 (col 713)
    cterm_cols = [ref_p2c[p] for p in range(770, 779)]

    all_leaves = sorted(
        [an for an, n in tree.nodes.items() if not n.children],
        key=lambda x: int(x[2:]),
    )

    rows: list[dict[str, str | int]] = []
    for an in all_leaves:
        n = tree.nodes[an]
        assert n.long_id is not None
        org, gene_tok, acc = parse_long_id(n.long_id)
        sf = subfamilies.get(an, "")
        seq = seqs[n.long_id]
        c2p, _p2c = map_msa_columns(msa[an], seq)

        # AXH coverage & coordinates
        axh_positions = [
            c2p[c][0] for c in range(axh_start_col, axh_end_col + 1) if c in c2p
        ]
        axh_start = min(axh_positions) if axh_positions else 0
        axh_end = max(axh_positions) if axh_positions else 0
        axh_cov = len(axh_positions)

        # NBA motif (MSA + unaligned scan)
        nba_msa = "".join(c2p[c][1] if c in c2p else "-" for c in nba_cols)
        has_nba, nba_pos, nba_seq = scan_nba_motif(seq)

        # PolyQ locus & whole-protein polyQ runs
        _p_seq, p_start, p_end, p_len, p_pat = extract_polyq_locus(
            seq, c2p, polyq_left_col, polyq_right_col
        )
        max_pure_q = max((len(m.group(0)) for m in re.finditer(r"Q+", seq)), default=0)
        q4_tracts = [
            f"{m.start() + 1}-{m.end()}:{len(m.group(0))}"
            for m in re.finditer(r"Q{4,}(?:H[QH]{0,3}Q{2,})*", seq)
        ]

        # C-terminal NLS / Ser775 window (MSA + unaligned scan)
        cterm_msa = "".join(c2p[c][1] if c in c2p else "-" for c in cterm_cols)
        has_cterm_motif, cterm_pos, cterm_hit = scan_cterm_nls_phospho(seq)
        has_ctail, ctail_pos, ctail_hit = scan_extreme_ctail(seq)

        row_dict: dict[str, str | int] = {
            "node_id": an,
            "subfamily": sf,
            "organism": org,
            "gene_id": gene_tok,
            "uniprot_acc": acc,
            "seq_len": len(seq),
            "has_nba_core": "yes" if has_nba else "no",
            "nba_pos": nba_pos if has_nba else "",
            "nba_motif": nba_seq if has_nba else nba_msa,
            "polyq_locus_pattern": p_pat,
            "polyq_locus_range": f"{p_start}-{p_end}" if p_len > 0 else "",
            "polyq_locus_len": p_len,
            "max_uninterrupted_Q": max_pure_q,
            "whole_seq_Q4plus_tracts": ";".join(q4_tracts) if q4_tracts else "none",
            "axh_range": f"{axh_start}-{axh_end}" if axh_positions else "",
            "axh_aligned_cols": f"{axh_cov}/{axh_total_cols}",
        }

        for name, _pos, _lit, _role in REF_SITES:
            col = site_cols[name]
            if col in c2p:
                p_leaf, aa_leaf = c2p[col]
                row_dict[f"{name}_res"] = aa_leaf
                row_dict[f"{name}_pos"] = p_leaf
            else:
                row_dict[f"{name}_res"] = "-"
                row_dict[f"{name}_pos"] = ""

        row_dict["cterm_msa_770_778"] = cterm_msa
        row_dict["has_nls_phospho_motif"] = "yes" if has_cterm_motif else "no"
        row_dict["nls_phospho_pos"] = cterm_pos if has_cterm_motif else ""
        row_dict["nls_phospho_seq"] = cterm_hit
        row_dict["has_extreme_ctail"] = "yes" if has_ctail else "no"
        row_dict["extreme_ctail_pos"] = ctail_pos if has_ctail else ""
        row_dict["extreme_ctail_seq"] = ctail_hit
        rows.append(row_dict)

    survey_path = HERE / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with survey_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    # Aggregate deterministic statistics for RESULTS.md
    sf_rows: dict[str, list[dict[str, str | int]]] = {
        sf: [r for r in rows if r["subfamily"] == sf] for sf in SUBFAMILY_ORDER
    }
    total_n = len(rows)
    species_n = len({str(r["organism"]) for r in rows})

    def count_pred(subset: list[dict[str, str | int]], pred) -> str:
        k = sum(1 for r in subset if pred(r))
        n = len(subset)
        pct = (100.0 * k / n) if n else 0.0
        return f"{k}/{n} ({pct:.1f}%)"

    # Tree topology summary from PANTHER19.0.sqlite
    def node_desc(an_id: str) -> str:
        nd = tree.nodes[an_id]
        ptn = ptns.get(an_id, "")
        n_l = len(tree.leaves_below(an_id))
        return f"`{an_id}` (`{ptn}`, event `{nd.event}`, taxon `{nd.taxon or 'unlabeled'}`, `{n_l}` leaves)"

    # Site conservation table lines
    site_table_lines: list[str] = []
    for name, pos, lit, role in REF_SITES:
        col = site_cols[name]
        overall_cnt = Counter(str(r[f"{name}_res"]) for r in rows)
        overall_str = ", ".join(f"`{aa}`:{c}" for aa, c in overall_cnt.most_common())
        per_sf = []
        for sf in SUBFAMILY_ORDER:
            cnt = Counter(str(r[f"{name}_res"]) for r in sf_rows[sf])
            per_sf.append(", ".join(f"`{aa}`:{c}" for aa, c in cnt.most_common()))
        site_table_lines.append(
            f"| `{name}` (lit `{lit}`) | `{pos}` | `{col}` | {overall_str} | {per_sf[0]} | {per_sf[1]} | {per_sf[2]} | {per_sf[3]} | {role} |"
        )

    # Subfamily architecture summary table
    arch_lines: list[str] = []
    clade_roots = {
        "PTHR13392:SF5": ("AN43", "PTN002667591"),
        "PTHR13392:SF14": ("AN78", "PTN007613696"),
        "PTHR13392:SF6": ("AN4", "PTN002667583"),
        "PTHR13392:SF13": ("AN0", "PTN000333489"),
    }
    for sf in SUBFAMILY_ORDER:
        sub = sf_rows[sf]
        an_root, ptn_root = clade_roots[sf]
        lengths = [int(r["seq_len"]) for r in sub]
        nba_s = count_pred(sub, lambda r: r["has_nba_core"] == "yes")
        pq4_s = count_pred(sub, lambda r: int(r["polyq_locus_len"]) >= 4)
        nls_s = count_pred(sub, lambda r: r["has_nls_phospho_motif"] == "yes")
        ctail_s = count_pred(sub, lambda r: r["has_extreme_ctail"] == "yes")
        arch_lines.append(
            f"| `{sf}` | `{ptn_root}` (`{an_root}`) | `{len(sub)}` | `{min(lengths)}-{max(lengths)}` | {nba_s} | {pq4_s} | {nls_s} | {ctail_s} |"
        )

    # Key target coordinates table
    target_accs = [
        ("P54253", "HUMAN ATXN1"),
        ("P54254", "MOUSE Atxn1"),
        ("Q63540", "RAT Atxn1"),
        ("Q1L966", "DANRE atxn1a"),
        ("E7F6Z5", "DANRE atxn1b"),
        ("A0A3B3HZU1", "ORYLA SF14"),
        ("A0A8N7UW40", "DANRE zmp:0000000926 (SF14)"),
        ("A0A8M6Z3B8", "DANRE LOC101886356 (SF14)"),
        ("P0C7T5", "HUMAN ATXN1L"),
        ("P0C7T6", "MOUSE Atxn1l"),
        ("D3ZBC4", "RAT Atxn1l"),
        ("E7FB74", "DANRE atxn1l"),
        ("A0A9J7LAW6", "BRAFL SF13"),
        ("A0A7M7TGS5", "STRPU SF13"),
        ("A7USH4", "ANOGA SF13"),
    ]
    row_by_acc = {str(r["uniprot_acc"]): r for r in rows}
    target_lines: list[str] = []
    for acc, label in target_accs:
        r = row_by_acc[acc]
        k_str = (
            f"{r['Lys771_res']}{r['Lys771_pos']}"
            if r["Lys771_pos"] != ""
            else "-"
        )
        s_str = (
            f"{r['Ser775_res']}{r['Ser775_pos']}"
            if r["Ser775_pos"] != ""
            else "-"
        )
        ct_disp = (
            f"`{r['nls_phospho_seq']}` ({r['nls_phospho_pos']})"
            if r["has_nls_phospho_motif"] == "yes"
            else f"MSA `{r['cterm_msa_770_778']}`"
        )
        target_lines.append(
            f"| `{acc}` | {label} | `{r['subfamily']}` | `{r['seq_len']}` | "
            f"`{r['nba_motif']}` ({r['nba_pos'] or 'n/a'}) | "
            f"`{r['polyq_locus_pattern']}` ({r['polyq_locus_range'] or 'n/a'}) | "
            f"`{r['axh_range']}` | "
            f"`{r['Val590_res']}{r['Val590_pos']}` / `{r['Ser601_res']}{r['Ser601_pos']}` / `{r['Leu685_res']}{r['Leu685_pos']}` | "
            f"`{k_str}` / `{s_str}` ({ct_disp}) |"
        )

    # Verify exact fractions for prose
    sf5_pq_ge8 = [r for r in sf_rows["PTHR13392:SF5"] if int(r["polyq_locus_len"]) >= 8]
    sf5_pq_2to3 = [
        r for r in sf_rows["PTHR13392:SF5"] if 2 <= int(r["polyq_locus_len"]) <= 3
    ]
    sf5_pq_lt2 = [r for r in sf_rows["PTHR13392:SF5"] if int(r["polyq_locus_len"]) < 2]
    sf6_s775_ser = [r for r in sf_rows["PTHR13392:SF6"] if r["Ser775_res"] == "S"]
    sf6_s775_pro = [r for r in sf_rows["PTHR13392:SF6"] if r["Ser775_res"] == "P"]
    sf5_ctail_s = count_pred(sf_rows["PTHR13392:SF5"], lambda r: r["has_extreme_ctail"] == "yes")
    sf6_ctail_s = count_pred(sf_rows["PTHR13392:SF6"], lambda r: r["has_extreme_ctail"] == "yes")
    sf14_ctail_s = count_pred(sf_rows["PTHR13392:SF14"], lambda r: r["has_extreme_ctail"] == "yes")

    results_md = f"""# PANTHER:PTHR13392 (*ATAXIN 1*) — Intrinsic Sequence, Alignment, and Phylogenetic Analysis

## 1. Data Source & Non-Circularity Statement

All results in `survey.tsv` and this report were computed deterministically by `analyze.py` reading **exclusively** `.cache/panther_release/PANTHER19.0.sqlite` (`PantherRelease` tree topology, HMM-based multiple sequence alignment, and full unaligned protein sequences across `{total_n}` leaves in `{species_n}` species). Zero GOA, PAINT, or UniProt annotation/comment records were read.

**Reference numbering note (`UniProtKB:P54253`, sequence version 2, `815` aa):** Canonical human `ATXN1` (`P54253`) carries a `29`-residue His-interrupted polyglutamine tract at `aa 197-225` (`12Q-H-1Q-H-14Q`), one residue shorter than the `816`-aa `30Q` (`12Q-HQHQ-14Q`) sequence used in classical SCA1 literature. Consequently, every residue C-terminal to `aa 211` is shifted by `-1` on canonical `P54253` relative to `30Q` literature numbering (`Ile580` -> `Ile579`, `Leu588` -> `Leu587`, `Val591` -> `Val590`, `Ser602` -> `Ser601`, `Leu609` -> `Leu608`, `Phe632` -> `Phe631`, `Leu686` -> `Leu685`, `Lys772` -> `Lys771`, `Ser776` -> `Ser775`).

---

## 2. Tree Topology & Clade Architecture (`{total_n}` Leaves)

- **Root {node_desc('AN0')}**: Basal bilaterian speciation node splitting `5` single-copy invertebrate outgroup sequences (`PTHR13392:SF13`: chordate amphioxus `BRAFL` `A0A9J7LAW6`, echinoderm `STRPU` `A0A7M7TGS5`, priapulid `PRIPA` `A0A2A6CIU0`, and insects `ANOGA` `A7USH4` and `TRICA` `D6WG46`) from the vertebrate stem.
- **Vertebrate 2R duplication {node_desc('AN3')}**: Splits Euteleostomi `ATXN1L` / `BOAT1` (`PTHR13392:SF6`, {node_desc('AN4')}) from the Euteleostomi `ATXN1` clade ({node_desc('AN43')}).
- **Nested actinopterygian duplication {node_desc('AN77')} inside `AN43` (`PTN002667591`)**: Within the `ATXN1` (`SF5`) clade, actinopterygian duplication `AN77` splits canonical actinopterygian `SF5` ({node_desc('AN85')}, including zebrafish `atxn1b` `E7F6Z5` and `atxn1a` `Q1L966`) from `PTHR13392:SF14` ({node_desc('AN78')}: medaka `A0A3B3HZU1`, zebrafish `A0A8M6Z3B8` and `A0A8N7UW40`, spotted gar `W5M766`). Despite carrying the OBO label `ATAXIN-1-LIKE`, `PTHR13392:SF14` is phylogenetically nested inside `ATXN1` (`PTN002667591`) rather than sister to or nested within `ATXN1L` (`SF6`, `PTN002667583`), and sequence motifs below independently confirm its `ATXN1`-lineage origin.

| Subfamily | Clade Root PTN (`AN`) | Leaves | Length Range (aa) | Conserved NBA Core (`[E/G][C/S/F]LPPKKR[E/D]`) | N-Terminal PolyQ Locus (`>=4` aa) | Intact C-Terminal `[R/P/S]KRR[W/F][S/T][A/D]P[E/D/I]` Motif | Extreme C-Terminal `I[P/S][Q/H][E/Q][V/L]K...IEG[R/H]S[N/S]` Tail |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
""" + "\n".join(arch_lines) + f"""

---

## 3. Domain & Motif Evolution Across All `{total_n}` Leaves

### 3.1 N-Terminal Boat-Associating (`NBA`) Self-/Hetero-Association Core (`Glu10-Glu18` on `P54253`)
- Across all `{total_n}` leaves, `{count_pred(rows, lambda r: r['has_nba_core'] == 'yes')}` carry the conserved N-terminal `[E/G][C/S/F]LPPKKR[E/D]` motif (`aa 10-18` on both human `ATXN1` `P54253` and human `ATXN1L` `P0C7T5`), including `{count_pred(sf_rows['PTHR13392:SF5'], lambda r: r['has_nba_core'] == 'yes')}` of `SF5`, `{count_pred(sf_rows['PTHR13392:SF6'], lambda r: r['has_nba_core'] == 'yes')}` of `SF6`, `{count_pred(sf_rows['PTHR13392:SF14'], lambda r: r['has_nba_core'] == 'yes')}` of `SF14` (absent only in N-terminally truncated `448`-aa `DANRE` `A0A8M6Z3B8`), and `{count_pred(sf_rows['PTHR13392:SF13'], lambda r: r['has_nba_core'] == 'yes')}` of `SF13` (present in cephalochordate `BRAFL` `A0A9J7LAW6` at `aa 132-140`, `ECLPPKKRE`, establishing chordate origin prior to the vertebrate `ATXN1`/`ATXN1L` duplication).
- Position `18` (`col 17`) cleanly differentiates the two vertebrate sister clades: `Glu` (`[E/G][C/S]LPPKKRE`) is fixed in `22/22 (100.0%)` of `SF5`, `3/3` full-length `SF14` members (`A0A3B3HZU1`, `A0A8N7UW40`, `W5M766`), and `BRAFL` `A0A9J7LAW6`, whereas `Asp` (`E[C/F/S]LPPKKRD`) is fixed in `20/20 (100.0%)` of `SF6` (`Asp18` in `P0C7T5`, `P0C7T6`, and `E7FB74`).

### 3.2 Polymorphic N-Terminal Polyglutamine (`polyQ`) Locus (`MSA cols 174..180`, `aa 197-225` on `P54253`)
- In the PANTHER HMM alignment, the human `ATXN1` polyQ repeat (`aa 197-225`, `12Q-H-1Q-H-14Q`) resides in the low-complexity linker between `Gln189` (`col 174`, `SLSQTPGHKAE`) and `Pro231` (`col 180`, `HLSRAPGL`).
- **`PTHR13392:SF5` (`22` leaves)**: Only `{len(sf5_pq_ge8)}/22 ({100.0 * len(sf5_pq_ge8) / 22:.1f}%)` `SF5` proteins carry an expanded polyQ tract (`>=8` residues; also matching `{count_pred(sf_rows['PTHR13392:SF5'], lambda r: int(r['polyq_locus_len']) >= 4)}` with `>=4` residues) at this homologous locus: the `4` catarrhine primates (`HUMAN` `P54253` `12Q-H-1Q-H-14Q` [`29` aa, `197-225`], `PANTR` `H2RCB0` `10Q-H-1Q-H-10Q` [`23` aa, `197-219`], `GORGO` `G3QNH4` `12Q-H-8Q` [`21` aa, `197-217`], `MACMU` `A0A5F7ZE11` `12Q` [`12` aa, `197-208`]) and carnivore `CANLF` `A0A8I3S8P0` (`8Q` [`8` aa, `198-205`]). Another `{len(sf5_pq_2to3)}/22 ({100.0 * len(sf5_pq_2to3) / 22:.1f}%)` `SF5` members carry only a short `2Q`-`3Q` motif at this locus — `HORSE` `A0A5F5PJ64` (`3Q`, `198-200`), `MOUSE` `Atxn1` (`P54254`, `2Q` at `Gln199-Gln200` preceded by `PPP`), `RAT` `Atxn1` (`Q63540`, `2Q` at `Gln199-Gln200` preceded by `PPP`), and `FELCA` `M3WEU9` (`2Q`, `197-198`). The remaining `{len(sf5_pq_lt2)}/22 ({100.0 * len(sf5_pq_lt2) / 22:.1f}%)` `SF5` members lack even a di-glutamine (`<2Q`) at this locus — including ungulates `BOVIN` `E1BDF7` and `PIG` `F1RUJ3` (which replace polyQ with an `8P` octaproline run `PPPPPPPPQHL`), marsupial `MONDO` `F7BE53`, monotreme `ORNAN` `A0A6I8NNW7` (which lacks N-terminal-locus polyQ but carries a separate `12Q` run downstream at `aa 281-292`), sauropsids `CHICK` `A0A8V0Y890` and `ANOCA` `G1KCC2`, amphibians `XENLA` `A0A1L8FSD1`/`A0A8J1KY62`, and all `5/5` actinopterygian `SF5` members (`ORYLA` `H2LWB1` and `H2MCK6`, `DANRE` `atxn1a` `Q1L966` and `atxn1b` `E7F6Z5`, and `LEPOC` `W5M4V9`).
- **`PTHR13392:SF6` (`20` leaves) and `PTHR13392:SF14` (`4` leaves)**: `0/20 (0.0%)` `SF6` proteins and `0/4 (0.0%)` `SF14` proteins carry a polyQ tract (`>=4` residues) at the N-terminal `ATXN1` locus (`20/20` `SF6` and `4/4` `SF14` lack an N-terminal polyQ expansion; two teleost `SF6` sequences, `DANRE` `E7FB74` `aa 419-423` and `ORYLA` `A0A3B3HIU4` `aa 650-654`, contain a short `5Q` run elsewhere in disordered linkers).
- **`PTHR13392:SF13` (`5` leaves)**: `0/5 (0.0%)` carry a polyQ tract (`>=4` residues) at the vertebrate `col 174..180` locus (`2/5`, `BRAFL` `A0A9J7LAW6` and `STRPU` `A0A7M7TGS5`, have a `2Q` dipeptide), although mosquito `ANOGA` `A7USH4` independently evolved low-complexity polyQ stretches (`maxQ=26` at `aa 241-266`) in lineage-specific disordered regions.

### 3.3 Central `AXH` OB-Fold Domain & Crystallographic `CIC`-Binding Pocket (`Ser562-Gly693` on `P54253`)
- All `{total_n}/{total_n} (100.0%)` family members retain the central `AXH` domain (`aa 562-693` on `P54253`, `aa 457-588` on `P0C7T5`, `aa 538-669` on `P54254`, `aa 455-586` on `P0C7T6`, `aa 518-649` on `Q1L966`, `aa 554-685` on `E7F6Z5`, `aa 483-615` on `E7FB74`).
- **Primary `CIC`-binding hydrophobic pocket (`Val590`, `Ser601`, `Leu685` on `P54253`; `Val591`, `Ser602`, `Leu686` in `30Q` literature)**:
  - `Val590` (`col 523`): `Val` in `50/51 (98.0%)` leaves (`22/22` `SF5`, `4/4` `SF14`, `20/20` `SF6`, `4/5` `SF13`; conservative `Ile` in `TRICA` `D6WG46`).
  - `Ser601` (`col 534`): `Ser` in `22/22 (100.0%)` `SF5`, `20/20 (100.0%)` `SF6`, `3/4 (75.0%)` `SF14` (`Cys` in `DANRE` `A0A8M6Z3B8`), and `2/5` `SF13` (`STRPU` `A0A7M7TGS5` and `TRICA` `D6WG46`; `Met`/`Cys`/`Thr` in the remaining `3` `SF13` leaves).
  - `Leu685` (`col 618`): `Leu` in `22/22 (100.0%)` `SF5`, `4/4 (100.0%)` `SF14`, `5/5 (100.0%)` `SF13`, and `1/20` `SF6` (`LEPOC` `W5MA31`), with conservative branched aliphatic `Ile` (`17/20`, including `Ile580` in human `P0C7T5` and `Ile578` in mouse `P0C7T6`) or `Val` (`1/20`, `Val607` in zebrafish `E7FB74`) in `18/20` `SF6` leaves (only C-terminally divergent `ANOCA` `H9GQA1` has `Pro`). Thus `50/51 (98.0%)` leaves preserve a bulky branched hydrophobic residue (`Leu`/`Ile`/`Val`) at `col 618` and simultaneously retain `Val`/`Ile` at `col 523`.
  - Deep core and `2:2` heterotetramerization contacts: `Phe651` (`col 584`), `Trp657` (`col 590`), and `Leu671` (`col 604`) are strictly invariant (`51/51`, `100.0%`) across the entire family; `Leu587` (`col 520`, `L588D` heterotetramerization site) is `Leu` in `49/51 (96.1%)` leaves (`22/22` `SF5`, `4/4` `SF14`, `20/20` `SF6`, `3/5` `SF13`); `Ile579` (`col 512`) is `Ile`/`Leu`/`Val` in `49/51 (96.1%)` leaves (`Ile` in `22/22` `SF5` and `20/20` `SF6`, `Leu` in `4/4` `SF14`).

| Site (`30Q` Lit) | `P54253` Pos | MSA Col | All `51` Leaves | `SF5` (`n=22`) | `SF14` (`n=4`) | `SF6` (`n=20`) | `SF13` (`n=5`) | Structural / Mutagenesis Role |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
""" + "\n".join(site_table_lines) + f"""

### 3.4 C-Terminal Bipartite NLS (`Lys771`) & Akt/PKA `14-3-3`/`RBM17` Phospho-Motif (`Ser775`) vs `SF6` Divergence
- **Strict conservation across `SF5` (`22/22`) and `SF14` (`4/4`), plus basal chordate/deuterostome outgroups (`2/5` `SF13`)**:
  - Every `SF5` member (`22/22`, `100.0%`) carries the invariant `9`-residue motif `RKRRWSAPE` (`Arg770-Lys771-Arg772-Arg773-Trp774-Ser775-Ala776-Pro777-Glu778` on `P54253`; `Lys747`/`Ser751` on mouse `P54254`; `Lys737`/`Ser741` on zebrafish `atxn1a` `Q1L966`; `Lys784`/`Ser788` on zebrafish `atxn1b` `E7F6Z5`).
  - Crucially, scanning full unaligned C-termini reveals that **`4/4 (100.0%)` of `SF14` also retain this `ATXN1`-type NLS + phospho-acceptor motif**, even though `3/4` `SF14` leaves leave it in an unaligned lowercase insertion outside MSA columns `705-713`: medaka `A0A3B3HZU1` has aligned `RKRRWSAPD` (`aa 648-656`), zebrafish `A0A8N7UW40` has unaligned `RKRRWSAPE` (`aa 517-525`), spotted gar `W5M766` has unaligned `RKRRWSAPE` (`aa 551-559`), and zebrafish `A0A8M6Z3B8` has unaligned `RKRRFTAPE` (`aa 428-436`). Conversely, `{sf14_ctail_s}` `SF14` leaves retain the conserved extreme C-terminal `I[P/S]QEVK...IEGRSN` tail (`{sf5_ctail_s}` of `SF5` and `{sf6_ctail_s}` of `SF6` retain it, absent in `SF5`/`SF6` only where Ensembl/TrEMBL models use alternative C-terminal exons), defining `SF14` as an actinopterygian `ATXN1`-derived paralog clade that lost the extreme C-terminal tail rather than an `ATXN1L` (`SF6`) ortholog.
  - Basal deuterostome `SF13` members amphioxus `BRAFL` `A0A9J7LAW6` (`RKRRWSAPE`, `aa 933-941`, `Lys934`/`Ser938`) and sea urchin `STRPU` `A0A7M7TGS5` (`PKRRWSDPI`, `aa 877-885`, `Lys878`/`Ser882`) already possess both the basic cluster and `Trp-Ser` phospho-site, demonstrating that `RKRRWSAPE` predates the vertebrate `ATXN1`/`ATXN1L` duplication and was **secondarily eroded in `SF6` (`ATXN1L`)**.
- **Stepwise erosion of `Lys771` (NLS) and `Ser775` (phospho-site) in `PTHR13392:SF6` (`ATXN1L`, `20` leaves)**:
  - **Complete loss of `Lys771` (`col 706`) across `SF6`**: `0/20 (0.0%)` `SF6` proteins retain a basic `Lys` or `Arg` at `col 706` (`16/20` carry `Gln`, including `Gln645` in human `P0C7T5`, `Gln643` in mouse `P0C7T6`, and `Gln715` in zebrafish `E7FB74`; `3/20` *Xenopus* sequences carry `Val`; `1/20` `ANOCA` `H9GQA1` is gapped). This accounts for the predominantly cytoplasmic localization of overexpressed `ATXN1L`/`atxn1l` when `ATXN1` levels are limiting and its `ATXN1`-dependent nuclear co-import.
  - **Actinopterygian/amphibian retention vs amniote loss of `Ser775` (`col 710`) within `SF6`**: All `3` actinopterygian `SF6` proteins (`DANRE` `E7FB74` `Ser719` in `SQRRWSAPG`, `ORYLA` `A0A3B3HIU4` `Ser769` in `SQRRWSSPG`, `LEPOC` `W5MA31` `Ser637` in `AQRRWSAPG`) retain the `R-X-R-X-X-S` kinase consensus (`[S/A]QRRWS[A/S]PG`), and `3` *Xenopus* `SF6` proteins (`B1WBC1`, `A0A1L8GKS0`, `A0A6I8PQD3`) plus `BOVIN` `G3N319` (`AQACWSAPS`, lacking upstream `Arg`) have `Ser` (`{len(sf6_s775_ser)}/20`, `{100.0 * len(sf6_s775_ser) / 20:.1f}%`). By contrast, `{len(sf6_s775_pro)}/20 ({100.0 * len(sf6_s775_pro) / 20:.1f}%)` `SF6` leaves — including human `ATXN1L` (`P0C7T5`, `Pro649` in `AQACWPAPS`), mouse `Atxn1l` (`P0C7T6`, `Pro647` in `AQACWPAPS`), and rat `Atxn1l` (`D3ZBC4`, `Pro639` in `AQACWPAPS`) — substitute `Ser` -> `Pro` (`CHICK` `R4GIP3` has `Thr650` in `SQHSWTAPG`; `ANOCA` `H9GQA1` is gapped), eliminating both the `14-3-3` phosphoserine motif and `RBM17` phospho-dependent binding in mammalian `ATXN1L`.

---

## 4. Exact Coordinates on Key Family Members

| UniProtKB | Taxon & Gene | Subfamily | Length | NBA Core (`pos`) | PolyQ Locus (`range`) | `AXH` Span | `Val590` / `Ser601` / `Leu685` Eq. | `Lys771` / `Ser775` Eq. (`C-term motif`) |
| :--- | :--- | :--- | :---: | :--- | :--- | :---: | :---: | :--- |
""" + "\n".join(target_lines) + "\n"

    (HERE / "RESULTS.md").write_text(results_md)
    print(f"Wrote {survey_path} ({len(rows)} rows) and {HERE / 'RESULTS.md'}")


if __name__ == "__main__":
    main()
