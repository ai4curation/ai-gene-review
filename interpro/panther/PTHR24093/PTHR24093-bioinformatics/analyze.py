#!/usr/bin/env python3
"""Reproducible native-sequence, motif, and phylogenetic survey for PANTHER:PTHR24093.

Strictly non-circular: reads ZERO *-goa.tsv and ZERO *-paint.tsv files.
Inputs are restricted to:
1. interpro/panther/PTHR24093/PTHR24093-entries.csv (42 reviewed Swiss-Prot members)
   plus 12 clade-spanning reference-proteome controls in PANTHER 19.0.
2. Ungapped canonical sequences and exact sequence versions (SV) from local
   genes/<org>/<gene>/<gene>-uniprot.txt files and .cache/uniprot_seq/<acc>.{seq,sv}.
3. .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 phylogenetic tree and
   883 full-length ungapped native leaf sequences across 118 species and 63 subfamilies).
"""

from __future__ import annotations

import csv
import re
import sqlite3
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import LEAF, PantherRelease, parse_long_id

REPO_ROOT = Path(__file__).resolve().parents[4]
FAM_DIR = REPO_ROOT / "interpro" / "panther" / "PTHR24093"
OUT_DIR = FAM_DIR / "PTHR24093-bioinformatics"
SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"
SQLITE_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"

LOCAL_UNIPROT_FILES = {
    "P20020": REPO_ROOT / "genes/human/ATP2B1/ATP2B1-uniprot.txt",
    "Q01814": REPO_ROOT / "genes/human/ATP2B2/ATP2B2-uniprot.txt",
    "Q16720": REPO_ROOT / "genes/human/ATP2B3/ATP2B3-uniprot.txt",
    "P23634": REPO_ROOT / "genes/human/ATP2B4/ATP2B4-uniprot.txt",
    "P38929": REPO_ROOT / "genes/yeast/PMC1/PMC1-uniprot.txt",
    "Q95XP5": REPO_ROOT / "genes/worm/mca-3/mca-3-uniprot.txt",
}

EXTRA_CONTROLS = [
    ("Q95XP5", "mca-3", "Caenorhabditis elegans", "PTHR24093:SF369"),
    ("P0ABB8", "mgtA", "Escherichia coli", "PTHR24093:SF525"),
    ("P36640", "mgtA", "Salmonella typhimurium", "PTHR24093:SF525"),
    ("P22036", "mgtB", "Salmonella typhimurium", "PTHR24093:SF128"),
    ("Q55EN7", "DDB_G0268810", "Dictyostelium discoideum", "PTHR24093:SF128"),
    ("K7L6G0", "GLYMA_08G132600", "Glycine max", "PTHR24093:SF128"),
    ("P9WPS9", "ctpF", "Mycobacterium tuberculosis", "PTHR24093:SF506"),
    ("P37367", "pma1", "Synechocystis sp. PCC 6803", "PTHR24093:SF506"),
    ("P9WPT1", "ctpE", "Mycobacterium tuberculosis", "PTHR24093:SF508"),
    ("Q8DNY2", "caxP", "Streptococcus pneumoniae", "PTHR24093:SF508"),
    ("P96271", "ctpH", "Mycobacterium tuberculosis", "PTHR24093:SF513"),
    ("A7E5Q3", "SS1G_00628", "Sclerotinia sclerotiorum", "PTHR24093:SF506"),
    ("A0A2K3DFJ0", "CHLRE_09g410100v5", "Chlamydomonas reinhardtii", "PTHR24093:SF506"),
]

DT_SV_RE = re.compile(r"^DT\s+.*,\s+sequence version\s+(\d+)\.", re.MULTILINE)


def parse_uniprot_txt(path: Path) -> tuple[str, int]:
    text = path.read_text(encoding="utf-8")
    m = DT_SV_RE.search(text)
    if not m:
        raise ValueError(f"Could not parse sequence version from {path}")
    sv = int(m.group(1))
    in_sq = False
    parts: list[str] = []
    for line in text.splitlines():
        if line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            parts.append(re.sub(r"[^A-Za-z]", "", line))
    return "".join(parts).upper(), sv


def load_seq_and_sv(acc: str, pthr_fallback: dict[str, str]) -> tuple[str, int | str]:
    if acc in LOCAL_UNIPROT_FILES and LOCAL_UNIPROT_FILES[acc].exists():
        return parse_uniprot_txt(LOCAL_UNIPROT_FILES[acc])
    seq_path = SEQ_CACHE / f"{acc}.seq"
    sv_path = SEQ_CACHE / f"{acc}.sv"
    if seq_path.exists() and sv_path.exists():
        return seq_path.read_text(encoding="utf-8").strip(), int(
            sv_path.read_text(encoding="utf-8").strip()
        )
    if acc in pthr_fallback:
        return pthr_fallback[acc], "PANTHER19.0"
    raise FileNotFoundError(f"Missing native sequence for {acc}")


def scan_ungapped_motifs(seq: str) -> dict[str, object]:
    """Extract P-type catalytic, Site I/II cation-coordinating, and regulatory motifs
    strictly from an ungapped native protein sequence (1-based coordinates)."""
    n = len(seq)
    dkt_m = re.search(r"DKTGT[LIVMFY][TS]", seq) or re.search(r"DKTGT..", seq)
    dkt_pos = dkt_m.start() + 1 if dkt_m else None
    dkt_str = dkt_m.group(0) if dkt_m else "-"

    # A-domain [TS]GE[SATFP] phosphatase loop upstream of DKTGT
    tges_pos, tges_str = None, "-"
    if dkt_pos:
        lo = max(0, dkt_pos - 360)
        hi = max(0, dkt_pos - 90)
        matches = list(re.finditer(r"[TS]GE[SATFP]", seq[lo:hi]))
        if matches:
            m = matches[-1]
            tges_pos = lo + m.start() + 1
            tges_str = m.group(0)

    # TM4 signature motif ~35-55 aa upstream of DKTGT (canonical PEGLP / PEMLP / PQMLP / PKGI)
    tm4_pos, tm4_motif, tm4_central = None, "-", "-"
    if dkt_pos:
        lo = max(0, dkt_pos - 56)
        hi = max(0, dkt_pos - 28)
        sub = seq[lo:hi]
        m = (
            re.search(r"P[EQDNKIHV][GMA][LIVMF]P", sub)
            or re.search(r"P.[GMA][LIVMF][PA]", sub)
            or re.search(r"P[EQDNKIHV][GMA][LIVMF]{2}", sub)
        )
        if m:
            p_start = lo + m.start() + 1
            tm4_pos = p_start + 1  # central X of Px[GMA]LP (1-based)
            tm4_motif = m.group(0)
            tm4_central = seq[tm4_pos - 1]

    # P-domain C-terminal Rossmann Mg2+ hinge GDGxND downstream of DKTGT
    gdg_pos, gdg_str, gdg_d1, gdg_d2 = None, "-", None, None
    if dkt_pos:
        lo = dkt_pos + 200
        hi = min(n, dkt_pos + 480)
        m = re.search(r"[VTILMA]GDG.ND", seq[lo:hi]) or re.search(r"GDG.ND", seq[lo:hi])
        if m:
            if len(m.group(0)) == 7:
                gdg_pos = lo + m.start() + 1  # T/V of TGDGTND
                gdg_d1 = gdg_pos + 2
                gdg_d2 = gdg_pos + 6
            else:
                gdg_pos = lo + m.start() + 1  # G of GDGxND
                gdg_d1 = gdg_pos + 1
                gdg_d2 = gdg_pos + 5
            gdg_str = m.group(0)

    # TM6 Site II dyad (WVNLIMDT / WVNMIMDT / IQNLLYD / TQNFIYS / LVNLLTD / WINMTTA) ~80-125 aa after GDG_d1
    tm6_n_pos, tm6_n_res, tm6_d_pos, tm6_d_res, tm6_motif = None, "-", None, "-", "-"
    if gdg_d1:
        lo = gdg_d1 + 78
        hi = min(n, gdg_d1 + 128)
        sub = seq[lo:hi]
        m = (
            re.search(r"[WVLIQT][VLIQ][NC][LIVMFYNT]{3}[DSNGAIT]", sub)
            or re.search(r"[MI][IC][NC][LIVMFYNT]{3}[DSNGAIT]", sub)
        )
        if m:
            # Position +2 in the 7-mer is the conserved Asn (Asn891 in P20020), +6 is Asp895
            tm6_n_pos = lo + m.start() + 3
            tm6_d_pos = lo + m.start() + 7
            tm6_n_res = seq[tm6_n_pos - 1]
            tm6_d_res = seq[tm6_d_pos - 1]
            tm6_motif = m.group(0)

    # N-terminal span before TGES and C-terminal span after GDG_d2
    n_span = (tges_pos - 1) if tges_pos else None
    c_span = (n - gdg_d2) if gdg_d2 else None

    # Animal C-terminal CaMBD amphipathic Trp motif (e.g., QILWFRGLNRIQTQ / WVRGLTR / WVRGMFI in C-tail)
    c_cambd_pos, c_cambd_str = None, "-"
    if gdg_d2 and c_span and c_span >= 320:
        ctail = seq[gdg_d2 + 200 :]
        m = (
            re.search(r"W[FYIVRL][RKQHG]G[LIVMF][NTFA]?[RI]", ctail)
            or re.search(r"[QKRH]..W[FYIVRL][RKQHG][GA][LIVMF]..[RKHN]", ctail)
        )
        if m:
            # Locate the anchor Trp (1-based)
            w_idx = m.group(0).index("W")
            c_cambd_pos = gdg_d2 + 200 + m.start() + w_idx + 1
            c_cambd_str = m.group(0)

    # Plant N-terminal CaMBD amphipathic Trp/Phe basic helix in first 130 aa when N-tail >= 255 aa
    n_cambd_pos, n_cambd_str = None, "-"
    if n_span and n_span >= 255:
        ntail = seq[:130]
        m = (
            re.search(r"[EDALRK]..WR..[ALCSGVIMT][LIVMWGN]..[NSAG]..[RK][RKH][FL]R", ntail)
            or re.search(r"[RK]..[WF][RKQHG]..[LIVMF]...[RK]", ntail)
            or re.search(r"WR[A-Z]{2}[A-Z]{2}[LIVMWG][A-Z]{2,4}[RK][RKH][FL]R", ntail)
        )
        if m:
            n_cambd_pos = m.start() + 1
            n_cambd_str = m.group(0)

    # C-terminal class I PDZ ligand (-E[TS]S[LV] / -[ST].[LV]$)
    c_pdz = seq[-4:] if re.match(r"^[ED][TS][SAD][LVI]$", seq[-4:]) else "-"

    # N-terminal heavy-metal-associated (HMA) CXXC motif check in first 600 aa
    n_hma_cxxc = len(re.findall(r"GM.C..C|[GAV]MTC..C", seq[: min(600, dkt_pos or 600)]))

    return {
        "length": n,
        "tges_pos": tges_pos,
        "tges_motif": tges_str,
        "tm4_central_pos": tm4_pos,
        "tm4_central_res": tm4_central,
        "tm4_motif": tm4_motif,
        "dktgt_asp_pos": dkt_pos,
        "dktgt_motif": dkt_str,
        "gdg_d1_pos": gdg_d1,
        "gdg_d2_pos": gdg_d2,
        "gdg_motif": gdg_str,
        "tm6_n_pos": tm6_n_pos,
        "tm6_n_res": tm6_n_res,
        "tm6_d_pos": tm6_d_pos,
        "tm6_d_res": tm6_d_res,
        "tm6_motif": tm6_motif,
        "n_span_before_tges": n_span,
        "c_span_after_gdg": c_span,
        "n_cambd_pos": n_cambd_pos,
        "n_cambd_motif": n_cambd_str,
        "c_cambd_trp_pos": c_cambd_pos,
        "c_cambd_motif": c_cambd_str,
        "c_pdz_ligand": c_pdz,
        "hma_gmxcxxc_count": n_hma_cxxc,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(f"file:{SQLITE_PATH}?mode=ro", uri=True)
    an_to_ptn_sf = {
        an: (ptn, sf)
        for ptn, an, sf in conn.execute(
            "SELECT ptn, an, subfamily FROM node WHERE family='PTHR24093'"
        ).fetchall()
    }
    rel = PantherRelease(SQLITE_PATH)
    tree = rel.tree("PTHR24093")
    assert tree is not None
    pthr_seqs = rel.sequences("PTHR24093")

    pthr_by_acc: dict[str, str] = {}
    acc_to_an: dict[str, str] = {}
    for an, node in tree.nodes.items():
        if node.event != LEAF:
            continue
        lid = parse_long_id(node.long_id)
        if lid.accession:
            acc_to_an[lid.accession] = an
            if node.long_id in pthr_seqs:
                pthr_by_acc[lid.accession] = pthr_seqs[node.long_id]

    # Build member survey table (42 reviewed entries + extra clade controls)
    entries = list(csv.DictReader((FAM_DIR / "PTHR24093-entries.csv").open(encoding="utf-8")))
    rows_to_survey: list[tuple[str, str, str, str, str]] = []
    seen: set[str] = set()
    for e in entries:
        acc = e["id"].split(":")[-1]
        if acc not in seen:
            rows_to_survey.append(
                (acc, e["gene"] or acc, e["source_tax_name"], e["subfamily"], "reviewed_entry")
            )
            seen.add(acc)
    for acc, gene, org, sf in EXTRA_CONTROLS:
        if acc not in seen:
            rows_to_survey.append((acc, gene, org, sf, "clade_control"))
            seen.add(acc)

    survey_rows: list[dict[str, object]] = []
    for acc, gene, org, sf, source_kind in rows_to_survey:
        seq, sv = load_seq_and_sv(acc, pthr_by_acc)
        m = scan_ungapped_motifs(seq)
        an = acc_to_an.get(acc, "-")
        ptn = an_to_ptn_sf.get(an, ("-", ""))[0] if an != "-" else "-"
        survey_rows.append(
            {
                "accession": acc,
                "sv": sv,
                "gene": gene,
                "organism": org,
                "subfamily": sf,
                "source_kind": source_kind,
                "leaf_ptn": ptn,
                **m,
            }
        )

    tsv_path = OUT_DIR / "survey.tsv"
    fieldnames = list(survey_rows[0].keys())
    with tsv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(survey_rows)

    # Also compute full 883-leaf PANTHER 19.0 clade statistics on ungapped native sequences
    def leaf_descendants(an: str) -> list[str]:
        node = tree.nodes[an]
        if node.event == LEAF:
            return [an]
        out: list[str] = []
        for c in node.children:
            out.extend(leaf_descendants(c))
        return out

    clades = [
        ("Metazoa-Choanoflagellida_P2B", "AN6"),
        ("Fungi_Vacuolar_P2B", "AN232"),
        ("Amoebozoa_P2B", "AN280"),
        ("Bikonts_Plant_ACA_SAR_P2B", "AN298"),
        ("Eukaryota_Divergent_SF506", "AN1466"),
        ("Eubacteria_SF506_SF508_SF513", "AN1483"),
        ("P3B_MgtA_MgtB_SF128_SF525", "AN1516"),
    ]
    print(f"Wrote {len(survey_rows)} rows to {tsv_path}")
    for cname, can in clades:
        lvs = leaf_descendants(can)
        ptn, _ = an_to_ptn_sf.get(can, ("?", ""))
        dkt_cnt, tm4_cnt, tm6d_cnt, ccambd, ncambd, hma = Counter(), Counter(), Counter(), 0, 0, 0
        sfs = Counter()
        for lan in lvs:
            _, lsf = an_to_ptn_sf.get(lan, ("", ""))
            sfs[lsf] += 1
            lseq = pthr_seqs.get(tree.nodes[lan].long_id, "")
            if not lseq:
                continue
            sm = scan_ungapped_motifs(lseq)
            dkt_cnt["D" if sm["dktgt_asp_pos"] else "missing"] += 1
            tm4_cnt[str(sm["tm4_central_res"])] += 1
            tm6d_cnt[str(sm["tm6_d_res"])] += 1
            if sm["c_cambd_trp_pos"]:
                ccambd += 1
            if sm["n_cambd_pos"]:
                ncambd += 1
            if sm["hma_gmxcxxc_count"]:
                hma += 1
        print(
            f"{cname} ({can}/{ptn}, n={len(lvs)}): dkt={dict(dkt_cnt)} "
            f"tm4={tm4_cnt.most_common(4)} tm6_d={tm6d_cnt.most_common(4)} "
            f"C-CaMBD={ccambd} N-CaMBD={ncambd} HMA={hma} top_sf={sfs.most_common(5)}"
        )


if __name__ == "__main__":
    main()
