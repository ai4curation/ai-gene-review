#!/usr/bin/env python3
"""Reproducible sequence- and alignment-only survey of PANTHER family PTHR15486.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (PANTHER 19.0 tree, HMM match-column
MSA, node/subfamily table, and full-length leaf FASTA sequences). Zero GOA, zero PAINT,
zero UniProt functional annotations or FT lines are read, ensuring strict non-circularity.

Quantifies across all 517 PANTHER 19.0 leaves (33 subfamilies):
  1. PlsC acyltransferase catalytic Block I (`H311`, `R312`, `D316` in Q9LMM0 numbering;
     MSA columns 286, 287, 291) and Block III G3P phosphate-binding pocket (`E375`, `G376`,
     `T377`, `R380`; MSA columns 350, 351, 352, 355).
  2. N-terminal HAD-like 2-LPA phosphatase active-site tetrad (`D27`, `D29` in Motif I
     `DXDX[TV]`, plus first Lys `K178` and first Asp `D197` in Motif III per Yang et al.
     2010/2012; MSA columns 11, 13, 156, 172).
  3. Eumetazoa-specific C-terminal `CUE` ubiquitin-binding motif (alpha1 `[ED]VLP..P` +
     alpha3 dileucine patch) and `G2BR` `UBE2G2`-binding amphipathic helix.
  4. Hydropathy (`max_kd19`, hydrophobic 19-aa window count, N-terminal `YAP[VIG]G` /
     `LPFG` monotopic hairpin motif) and truncated/chimeric gene-model flags.
"""

from __future__ import annotations

import csv
import re
import sqlite3
import zlib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

DB_PATH = Path(".cache/panther_release/PANTHER19.0.sqlite")
OUT_DIR = Path(__file__).resolve().parent
SURVEY_TSV = OUT_DIR / "survey.tsv"
FAMILY_ID = "PTHR15486"

# Kyte-Doolittle hydropathy scale (pure biophysical property of amino acids)
KD_SCALE: dict[str, float] = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}

# MSA 0-based match columns anchored on Arabidopsis GPAT4 (UniProtKB:Q9LMM0, 503 aa):
#   HAD Motif I:   D27 -> col 11, D29 -> col 13 (DVDGT, cols 11..15)
#   HAD Motif III first Lys: K178 -> col 156 (Yang et al. 2010/2012 plant GPAT HAD convention)
#   HAD Motif III first Asp: D197 -> col 172
#   PlsC Block I:  H311 -> col 286, R312 -> col 287, D316 -> col 291
#   PlsC Block III: E375 -> col 350, G376 -> col 351, T377 -> col 352, R380 -> col 355
COL_HAD_D1 = 11
COL_HAD_D2 = 13
COL_HAD_V3 = 12
COL_HAD_G4 = 14
COL_HAD_T5 = 15
COL_HAD_K = 156
COL_HAD_D3 = 172

COL_PLSC_H = 286
COL_PLSC_R1 = 287
COL_PLSC_D = 291
COL_PLSC_E = 350
COL_PLSC_G = 351
COL_PLSC_T = 352
COL_PLSC_R3 = 355

# Sequence-only motif patterns outside the 472-column PlsC/HAD HMM alignment:
# 1. CUE ubiquitin-binding domain (~43 aa: alpha1 [EDQ][VMI][LMF]P.[VMI][PSD] + alpha2 DL + alpha3 [NF][ILV][LVI])
CUE_FULL_RE = re.compile(
    r"[EDQ][VMIL][LMF]P.[VMIP][PSD].{2}[VLIMFS].{3}DL.{4,5}[CGNSKT].[DE].T[IV].[NFK][FLIV][LVI]"
)
# Partial CUE alpha2-alpha3 signature to detect N-terminally spliced/gapped CUE models (e.g. HORSE F7AKF8)
CUE_ALPHA3_RE = re.compile(r"RT[GN]CVD[LT]TI[TS]N[ILV][LV]EG")

# 2. G2BR amphipathic alpha-helix (~27 aa: SL[LQ][ED]R...AL...AR[RK][RKY])
G2BR_RE = re.compile(
    r"SL[LQ][ED]R[KRE].[AILMVQR]L[LIVMYR].[YFAHQECNR][AQECRN][RKQ].[RKYNC]"
)

# 3. N-terminal monotopic hairpin turn motif (hydrophobic arm + [YF]AP[VIG]G / YLPFG + R-flanked arm)
HAIRPIN_TURN_RE = re.compile(
    r"[FLIVMYAW]{5,}[YF][AL]P[VIGF]G[FLIVMC]{4,7}R[FLIVM]{2,}"
)

_NHX_RE = re.compile(r"^&&NHX:(.*)$")
_STOP_CHARS = frozenset(",():[;")


@dataclass(frozen=True)
class Node:
    an: str
    parent: str | None
    children: tuple[str, ...]
    event: str
    taxon: str
    long_id: str


def parse_fasta(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    header = ""
    chunks: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header:
                out[header] = "".join(chunks)
            header = line[1:].split()[0]
            chunks = []
        else:
            chunks.append(line)
    if header:
        out[header] = "".join(chunks)
    return out


def parse_nhx_tree(tree_text: str) -> tuple[str, dict[str, Node]]:
    lines = [ln.strip() for ln in tree_text.strip().splitlines() if ln.strip()]
    newick = lines[0]
    leaf_long_ids: dict[str, str] = {}
    for ln in lines[1:]:
        an, _, lid = ln.rstrip(";").partition(":")
        leaf_long_ids[an] = lid

    pos = 0
    n = len(newick)
    children_map: dict[str, list[str]] = {}
    meta_map: dict[str, tuple[str, str]] = {}
    parent_map: dict[str, str | None] = {}
    auto_idx = 0

    def read_token() -> str:
        nonlocal pos
        start = pos
        while pos < n and newick[pos] not in _STOP_CHARS:
            pos += 1
        return newick[start:pos]

    def read_comment() -> dict[str, str]:
        nonlocal pos
        assert newick[pos] == "["
        pos += 1
        start = pos
        while pos < n and newick[pos] != "]":
            pos += 1
        raw = newick[start:pos]
        pos += 1
        m = _NHX_RE.match(raw)
        if not m:
            return {}
        kv: dict[str, str] = {}
        for part in m.group(1).split(":"):
            k, _, v = part.partition("=")
            if k:
                kv[k] = v
        return kv

    def parse_subtree() -> str:
        nonlocal pos, auto_idx
        sub_children: list[str] = []
        if pos < n and newick[pos] == "(":
            pos += 1
            sub_children.append(parse_subtree())
            while pos < n and newick[pos] == ",":
                pos += 1
                sub_children.append(parse_subtree())
            assert newick[pos] == ")"
            pos += 1
        label = read_token()
        if pos < n and newick[pos] == ":":
            pos += 1
            _ = read_token()
        nhx: dict[str, str] = {}
        while pos < n and newick[pos] == "[":
            nhx.update(read_comment())
        an = nhx.get("ID") or label
        if not an:
            an = f"_N{auto_idx}"
            auto_idx += 1
        ev_raw = nhx.get("Ev", "")
        if not sub_children:
            ev = "LEAF"
        elif ev_raw == "0>1":
            ev = "SPECIATION"
        elif ev_raw == "1>0":
            ev = "DUPLICATION"
        elif ev_raw == "0>0":
            ev = "HORIZONTAL_TRANSFER"
        else:
            ev = "UNKNOWN"
        children_map[an] = sub_children
        meta_map[an] = (ev, nhx.get("S", ""))
        for ch in sub_children:
            parent_map[ch] = an
        return an

    root = parse_subtree()
    parent_map[root] = None
    nodes: dict[str, Node] = {}
    for an, chs in children_map.items():
        ev, tax = meta_map[an]
        nodes[an] = Node(
            an=an,
            parent=parent_map.get(an),
            children=tuple(chs),
            event=ev,
            taxon=tax,
            long_id=leaf_long_ids.get(an, ""),
        )
    return root, nodes


def parse_long_id(long_id: str) -> tuple[str, str, str]:
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    gene_db_id = ""
    uniprot = ""
    for part in parts[1:]:
        k, _, v = part.partition("=")
        if k == "UniProtKB":
            uniprot = v
        elif not gene_db_id:
            gene_db_id = f"{k}:{v}"
    return org, gene_db_id, uniprot


def embed_msa_to_seq(msa_row: str, full_seq: str) -> dict[int, int]:
    """Map 0-based HMM match column -> 1-based position in `full_seq`."""
    col_to_pos: dict[int, int] = {}
    seq_idx = 0
    seq_len = len(full_seq)
    for col, ch in enumerate(msa_row):
        if ch == "-":
            continue
        target = ch.upper()
        # Advance in full_seq until matching residue (skips unaligned lowercase/insertions)
        pos_found = full_seq.find(target, seq_idx)
        if pos_found == -1:
            continue
        col_to_pos[col] = pos_found + 1
        seq_idx = pos_found + 1
        if seq_idx > seq_len:
            break
    return col_to_pos


def hydropathy_metrics(seq: str, window: int = 19, threshold: float = 1.6) -> tuple[float, int]:
    """Compute maximum 19-aa Kyte-Doolittle hydropathy and count of greedy non-overlapping >=1.6 segments."""
    if len(seq) < window:
        if not seq:
            return 0.0, 0
        mean_kd = sum(KD_SCALE.get(aa, 0.0) for aa in seq) / len(seq)
        return round(mean_kd, 3), int(mean_kd >= threshold)
    vals = [KD_SCALE.get(aa, 0.0) for aa in seq]
    cur = sum(vals[:window])
    win_means = [cur / window]
    for i in range(window, len(vals)):
        cur += vals[i] - vals[i - window]
        win_means.append(cur / window)
    max_kd = max(win_means)
    # Count greedy non-overlapping hydrophobic helices
    n_seg = 0
    idx = 0
    while idx < len(win_means):
        if win_means[idx] >= threshold:
            n_seg += 1
            idx += window
        else:
            idx += 1
    return round(max_kd, 3), n_seg


def leaves_below(root_an: str, nodes: dict[str, Node]) -> set[str]:
    out: set[str] = set()
    stack = [root_an]
    while stack:
        cur = stack.pop()
        nd = nodes[cur]
        if nd.event == "LEAF":
            out.add(cur)
        else:
            stack.extend(nd.children)
    return out


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"PANTHER SQLite database not found at {DB_PATH}")

    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    row = con.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?",
        (FAMILY_ID,),
    ).fetchone()
    if row is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {DB_PATH}")
    tree_text = zlib.decompress(row[0]).decode()
    msa_rows = parse_fasta(zlib.decompress(row[1]).decode())
    full_seqs = parse_fasta(zlib.decompress(row[2]).decode())

    ptn_by_an: dict[str, str] = {}
    an_by_ptn: dict[str, str] = {}
    sf_by_an: dict[str, str] = {}
    for an, ptn, sf in con.execute(
        "SELECT an, ptn, subfamily FROM node WHERE family = ?",
        (FAMILY_ID,),
    ):
        if ptn:
            ptn_by_an[an] = ptn
            an_by_ptn[ptn] = an
        if sf:
            sf_by_an[an] = sf
    con.close()

    root_an, nodes = parse_nhx_tree(tree_text)
    all_leaves = sorted(
        (an for an, nd in nodes.items() if nd.event == "LEAF"),
        key=lambda x: int(x[2:]),
    )
    n_cols = len(next(iter(msa_rows.values())))

    # Major phylogenetic clades from PANTHER 19.0 tree topology
    eumetazoa_leaves = leaves_below(an_by_ptn["PTN001036063"], nodes)
    embryophyta_leaves = leaves_below(an_by_ptn["PTN000772335"], nodes)
    branch_a_had_dead = leaves_below(an_by_ptn["PTN007649196"], nodes)
    branch_b_bifunc = leaves_below(an_by_ptn["PTN007649113"], nodes)
    cutin_gpat468 = leaves_below(an_by_ptn["PTN000772355"], nodes)
    ram2_clade = leaves_below(an_by_ptn["PTN001810488"], nodes)
    suberin_gpat57 = leaves_below(an_by_ptn["PTN000772349"], nodes)

    def major_clade_of(an: str) -> str:
        if an in eumetazoa_leaves:
            return "Eumetazoa_AUP1(PTN001036063)"
        if an in suberin_gpat57:
            return "Tracheophyta_BranchA_GPAT5_7(PTN000772349)"
        if an in branch_a_had_dead:
            return "Tracheophyta_BranchA_GPAT1_3(PTN007649196_nonGPAT5_7)"
        if an in cutin_gpat468:
            return "Tracheophyta_BranchB_GPAT4_6_8(PTN000772355)"
        if an in ram2_clade:
            return "Tracheophyta_BranchB_RAM2(PTN001810488)"
        if an in branch_b_bifunc:
            return "Tracheophyta_BranchB_Basal(PTN007649113_other)"
        if an in embryophyta_leaves:
            return "Embryophyta_Basal_Bryophyte_Lycophyte"
        return "Other"

    records: list[dict[str, object]] = []
    for an in all_leaves:
        nd = nodes[an]
        org, gene_db_id, uniprot = parse_long_id(nd.long_id)
        sf = sf_by_an.get(an, "")
        clade = major_clade_of(an)
        msa_row = msa_rows[an]
        seq = full_seqs[nd.long_id]
        col_to_pos = embed_msa_to_seq(msa_row, seq)

        def cell(col: int) -> tuple[str, int | None]:
            ch = msa_row[col]
            if ch == "-":
                return "-", None
            return ch.upper(), col_to_pos.get(col)

        # HAD active-site positions
        d1_aa, d1_pos = cell(COL_HAD_D1)
        v3_aa, _ = cell(COL_HAD_V3)
        d2_aa, d2_pos = cell(COL_HAD_D2)
        g4_aa, _ = cell(COL_HAD_G4)
        t5_aa, _ = cell(COL_HAD_T5)
        k_aa, k_pos = cell(COL_HAD_K)
        d3_aa, d3_pos = cell(COL_HAD_D3)
        had_motif1 = f"{d1_aa}{v3_aa}{d2_aa}{g4_aa}{t5_aa}"
        had_dxdxt_intact = (d1_aa == "D" and d2_aa == "D" and t5_aa in {"T", "V"})
        had_tetrad_intact = (d1_aa == "D" and d2_aa == "D" and k_aa == "K" and d3_aa == "D")
        # Presence of the N-terminal HAD-like structural region (aligned cols 0..210)
        had_region_aligned = sum(1 for c in range(0, 211) if msa_row[c] != "-")
        has_had_domain = had_region_aligned >= 80

        # PlsC acyltransferase positions
        h_aa, h_pos = cell(COL_PLSC_H)
        r1_aa, r1_pos = cell(COL_PLSC_R1)
        d_aa, d_pos = cell(COL_PLSC_D)
        e_aa, e_pos = cell(COL_PLSC_E)
        g_aa, g_pos = cell(COL_PLSC_G)
        t_aa, t_pos = cell(COL_PLSC_T)
        r3_aa, r3_pos = cell(COL_PLSC_R3)

        block1_str = "".join(msa_row[c].upper() for c in range(286, 292))
        block3_str = "".join(msa_row[c].upper() for c in range(348, 356))
        plsc_hxxxxd_dyad = (h_aa == "H" and d_aa == "D")
        plsc_block3_g3p = (e_aa == "E" and g_aa == "G" and t_aa == "T" and r3_aa == "R")
        plsc_catalytic_intact = (
            h_aa == "H"
            and r1_aa in {"R", "K"}
            and d_aa == "D"
            and plsc_block3_g3p
        )

        # PlsC core aligned columns (230..465 = 236 cols)
        plsc_aligned = sum(1 for c in range(230, 466) if msa_row[c] != "-")
        total_aligned = sum(1 for ch in msa_row if ch != "-")

        # C-terminal / full-sequence CUE, G2BR, and N-terminal hairpin scans
        cue_m = CUE_FULL_RE.search(seq)
        cue_part_m = CUE_ALPHA3_RE.search(seq) if not cue_m else None
        has_cue = bool(cue_m or cue_part_m)
        cue_span = (
            f"{cue_m.start() + 1}-{cue_m.end()}"
            if cue_m
            else (f"{cue_part_m.start() + 1}-{cue_part_m.end()}(partial)" if cue_part_m else "")
        )

        g2br_m = G2BR_RE.search(seq)
        has_g2br = bool(g2br_m)
        g2br_span = f"{g2br_m.start() + 1}-{g2br_m.end()}" if g2br_m else ""

        hp_m = HAIRPIN_TURN_RE.search(seq[:110])
        has_nterm_hairpin_pvg = bool(hp_m)

        max_kd19, n_hydro_seg = hydropathy_metrics(seq)

        # Gene-model quality flags (strictly separated from clade-wide domain evolution!)
        flags: list[str] = []
        if plsc_aligned < 160 or len(seq) < 280:
            flags.append("TRUNCATED_PLSC_CORE")
        if an in embryophyta_leaves and not has_had_domain:
            flags.append("TRUNCATED_NTERM_HAD")
        if len(seq) > 850:
            flags.append("CHIMERIC_FUSION_GENE_MODEL")
        if an in eumetazoa_leaves and not has_g2br and len(seq) < 360:
            flags.append("TRUNCATED_CTERM_TAIL")
        model_flag = "|".join(flags) if flags else "OK"

        records.append({
            "an": an,
            "ptn_leaf": ptn_by_an.get(an, ""),
            "organism": org,
            "uniprot": uniprot,
            "gene_id": gene_db_id,
            "subfamily": sf,
            "major_clade": clade,
            "seq_len": len(seq),
            "msa_aligned_cols": total_aligned,
            "had_aligned_cols": had_region_aligned,
            "plsc_aligned_cols": plsc_aligned,
            "has_had_domain": int(has_had_domain),
            "had_motif1": had_motif1,
            "had_d1_pos": d1_pos or "",
            "had_d1_aa": d1_aa,
            "had_d2_pos": d2_pos or "",
            "had_d2_aa": d2_aa,
            "had_k_pos": k_pos or "",
            "had_k_aa": k_aa,
            "had_d3_pos": d3_pos or "",
            "had_d3_aa": d3_aa,
            "had_dxdxt_intact": int(had_dxdxt_intact),
            "had_tetrad_intact": int(had_tetrad_intact),
            "plsc_block1": block1_str,
            "plsc_h_pos": h_pos or "",
            "plsc_h_aa": h_aa,
            "plsc_r1_pos": r1_pos or "",
            "plsc_r1_aa": r1_aa,
            "plsc_d_pos": d_pos or "",
            "plsc_d_aa": d_aa,
            "plsc_block3": block3_str,
            "plsc_e_pos": e_pos or "",
            "plsc_e_aa": e_aa,
            "plsc_g_pos": g_pos or "",
            "plsc_g_aa": g_aa,
            "plsc_t_pos": t_pos or "",
            "plsc_t_aa": t_aa,
            "plsc_r3_pos": r3_pos or "",
            "plsc_r3_aa": r3_aa,
            "plsc_hxxxxd_dyad": int(plsc_hxxxxd_dyad),
            "plsc_block3_g3p": int(plsc_block3_g3p),
            "plsc_catalytic_intact": int(plsc_catalytic_intact),
            "has_cue": int(has_cue),
            "cue_span": cue_span,
            "has_g2br": int(has_g2br),
            "g2br_span": g2br_span,
            "has_nterm_hairpin_pvg": int(has_nterm_hairpin_pvg),
            "max_kd19": f"{max_kd19:.3f}",
            "n_hydro_seg19": n_hydro_seg,
            "gene_model_flag": model_flag,
        })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with SURVEY_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(records[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    print(f"Wrote {len(records)} rows ({n_cols} MSA cols) to {SURVEY_TSV}")
    print("\n=== Major Clade Summary ===")
    by_clade: dict[str, list[dict[str, object]]] = {}
    for r in records:
        by_clade.setdefault(str(r["major_clade"]), []).append(r)
    for cl, rows in sorted(by_clade.items()):
        n = len(rows)
        ok_rows = [r for r in rows if r["gene_model_flag"] == "OK"]
        nok = len(ok_rows)
        hxd = sum(int(r["plsc_hxxxxd_dyad"]) for r in rows)
        b3 = sum(int(r["plsc_block3_g3p"]) for r in rows)
        plsc = sum(int(r["plsc_catalytic_intact"]) for r in rows)
        plsc_ok = sum(int(r["plsc_catalytic_intact"]) for r in ok_rows)
        had_dom = sum(int(r["has_had_domain"]) for r in rows)
        had_tet = sum(int(r["had_tetrad_intact"]) for r in rows)
        had_tet_ok = sum(int(r["had_tetrad_intact"]) for r in ok_rows)
        cue = sum(int(r["has_cue"]) for r in rows)
        g2br = sum(int(r["has_g2br"]) for r in rows)
        pvg = sum(int(r["has_nterm_hairpin_pvg"]) for r in rows)
        mean_seg = sum(int(r["n_hydro_seg19"]) for r in ok_rows) / max(1, nok)
        print(
            f"{cl:55s} n={n:3d} (OK={nok:3d}) | HxxxxD={hxd:3d} BlockIII={b3:3d} "
            f"PlsC_full={plsc:3d}({plsc_ok:3d}/{nok:3d}) | HAD_dom={had_dom:3d} "
            f"HAD_tetrad={had_tet:3d}({had_tet_ok:3d}/{nok:3d}) | CUE={cue:2d} "
            f"G2BR={g2br:2d} HairpinPVG={pvg:2d} meanHydroSeg={mean_seg:.2f}"
        )

    print("\n=== Target & Control Proteins Exact Coordinates ===")
    targets = {"Q9Y679", "P70295", "A1L134", "Q6PBN5", "Q9SHJ5", "Q9LMM0", "Q9CAY3", "O80437", "Q5XF03", "Q9FZ22"}
    for r in records:
        if r["uniprot"] in targets:
            print(
                f"  {r['uniprot']:8s} ({r['organism']:5s}, {r['subfamily']}, len={r['seq_len']}): "
                f"HAD={r['had_motif1']}[D1={r['had_d1_aa']}{r['had_d1_pos']},D2={r['had_d2_aa']}{r['had_d2_pos']},"
                f"K={r['had_k_aa']}{r['had_k_pos']},D3={r['had_d3_aa']}{r['had_d3_pos']}] "
                f"PlsC_B1={r['plsc_block1']}[H={r['plsc_h_aa']}{r['plsc_h_pos']},R={r['plsc_r1_aa']}{r['plsc_r1_pos']},D={r['plsc_d_aa']}{r['plsc_d_pos']}] "
                f"PlsC_B3={r['plsc_block3']}[E={r['plsc_e_aa']}{r['plsc_e_pos']},G={r['plsc_g_aa']}{r['plsc_g_pos']},T={r['plsc_t_aa']}{r['plsc_t_pos']},R={r['plsc_r3_aa']}{r['plsc_r3_pos']}] "
                f"CUE={r['cue_span'] or 'none'} G2BR={r['g2br_span'] or 'none'} PVG={r['has_nterm_hairpin_pvg']} maxKD19={r['max_kd19']} seg={r['n_hydro_seg19']}"
            )

    flag_counts = Counter(str(r["gene_model_flag"]) for r in records)
    print("\n=== Gene Model Flags ===")
    for k, v in sorted(flag_counts.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
