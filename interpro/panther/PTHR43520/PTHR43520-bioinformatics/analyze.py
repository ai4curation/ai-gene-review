#!/usr/bin/env python3
"""Deterministic sequence and phylogenetic motif analysis of PANTHER:PTHR43520.

Non-circularity guarantee:
  Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (sequences, `.AN.fasta`
  MSA, tree topology, and subfamily assignments). Does NOT read any GOA files,
  PAINT annotations, or UniProt functional/GO/comment text.

Quantifies across all PTHR43520 leaves:
  1. Sequence length and N-terminal pre-transmembrane region length (residues
     preceding the membrane-anchor helix aligned to human ATP7A Q04656 Ile654).
  2. N-terminal heavy-metal-associated (HMA) CxxC motif counts (`CxxC` and
     canonical `GMxCxxC` / `MxCxxC` repeats preceding the transmembrane core).
  3. P-type ATPase core catalytic motifs mapped via global-local blastp-scored
     pairwise alignment to human ATP7A (UniProtKB:Q04656, 1500 aa, SV=4):
       - Actuator (A-domain) dephosphorylation loop `TGE` (Q04656: 875-877)
       - P-domain catalytic phosphorylation motif `DKTGT` (Q04656: 1044-1048)
       - N-domain `SEHPL` / `HP` motif (Q04656: 1084-1088) and ATP-pocket `E1081`
       - P-domain Mg2+-binding hinge `GDGINDSP` (Q04656: 1300-1307)
     Note: Pairwise blastp alignment to Q04656 is used alongside direct `.AN.fasta`
     inspection because PANTHER's `.AN.fasta` shifts the 6-HMA vertebrate SF29/SF30
     subfamilies out of register in catalytic columns relative to 1-2 HMA leaves.
  4. Transmembrane metal-selectivity filter (Arguello P1B subclass signatures):
       - TM6 `CPC` motif (Q04656: 1000-1002; historically numbered TM4 of the
         core 6-TM P-type bundle, TM6 in 8-TM P1B topology)
       - TM7 `YN` motif (Q04656: 1365-1366)
       - TM8 `MxxSS` motif (Q04656: 1393-1397)
  5. C-terminal cytosolic tail length (after Q04656 Leu1405), C-terminal dileucine
     sorting motif aligned to Q04656 Leu1487-Leu1488 (`1487-1488`), and extreme
     C-terminal class-I PDZ-binding motif (`-[ST]x[VIL]-COOH`, Q04656 `DTAL`
     1497-1500).
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY_ID = "PTHR43520"
ANCHOR_ACC = "Q04656"  # Human ATP7A, 1500 aa (UniProt sequence version 4)

# 1-based inclusive motif coordinates on human Q04656
ANCHOR_SITES = {
    "tm1_start": (654, 654),      # Start of MA / first transmembrane helix
    "tge": (875, 877),            # Thr875-Gly876-Glu877 (A-domain phosphatase loop)
    "cpc": (1000, 1002),          # Cys1000-Pro1001-Cys1002 (TM6 translocation site)
    "dktgt": (1044, 1048),        # Asp1044-Lys1045-Thr1046-Gly1047-Thr1048 (P-domain)
    "e1081": (1081, 1081),        # Glu1081 (N-domain adenine pocket)
    "sehpl": (1084, 1088),        # Ser1084-Glu1085-His1086-Pro1087-Leu1088 (N-domain HP)
    "gdgindsp": (1300, 1307),     # Gly1300..Pro1307 (P-domain Mg2+ hinge)
    "tm7_yn": (1365, 1366),       # Tyr1365-Asn1366 (TM7 Cu(I) site II)
    "tm8_mxxss": (1393, 1397),    # Met1393-Ala1394-Ala1395-Ser1396-Ser1397 (TM8 Cu(I) site II)
    "tm8_end": (1405, 1405),      # End of TM8
    "dileucine": (1487, 1488),    # Leu1487-Leu1488 (C-terminal endocytic/basolateral motif)
}

CXXC_RE = re.compile(r"C[A-Z]{2}C")
MXCXXC_RE = re.compile(r"M[A-Z]C[A-Z]{2}C")
CLASS1_PDZ_RE = re.compile(r"[ST][A-Z][VILF]$")


def build_anchor_map(aligner: PairwiseAligner, anchor_seq: str, target_seq: str) -> dict[int, int]:
    """Map 1-based anchor positions to 1-based target positions (aligned residues only)."""
    if not target_seq:
        return {}
    aln = aligner.align(anchor_seq, target_seq)[0]
    mapping: dict[int, int] = {}
    for (a0, a1), (t0, t1) in zip(aln.aligned[0], aln.aligned[1]):
        span = min(a1 - a0, t1 - t0)
        for offset in range(span):
            mapping[a0 + offset + 1] = t0 + offset + 1
    return mapping


def extract_window(
    pos_map: dict[int, int], target_seq: str, start_1b: int, end_1b: int
) -> tuple[str, str]:
    """Return (pattern_with_gaps, 1-based_coord_string) for an anchor window."""
    chars: list[str] = []
    coords: list[int] = []
    for apos in range(start_1b, end_1b + 1):
        tpos = pos_map.get(apos)
        if tpos is None or tpos < 1 or tpos > len(target_seq):
            chars.append("-")
        else:
            chars.append(target_seq[tpos - 1])
            coords.append(tpos)
    coord_str = f"{coords[0]}-{coords[-1]}" if len(coords) >= 2 else (str(coords[0]) if coords else "-")
    return "".join(chars), coord_str


def find_nearest_boundary(pos_map: dict[int, int], anchor_pos: int, max_delta: int = 30) -> int | None:
    """Find target 1-based position at or nearest to `anchor_pos` within `max_delta`."""
    if anchor_pos in pos_map:
        return pos_map[anchor_pos]
    for delta in range(1, max_delta + 1):
        if (anchor_pos + delta) in pos_map:
            return pos_map[anchor_pos + delta]
        if (anchor_pos - delta) in pos_map:
            return pos_map[anchor_pos - delta]
    return None


def classify_selectivity(cpc: str, tm7_yn: str, tm8_mxxss: str, dktgt: str, tm8_local: str = "") -> str:
    """Classify transmembrane metal-selectivity signature from TM6/TM7/TM8 motifs."""
    if dktgt[0] != "D":
        return "catalytic_divergent_or_fragment"
    if tm7_yn == "--" and tm8_mxxss == "-----":
        return "cterm_truncated_before_tm78"
    has_cpc = cpc in {"CPC", "SPC", "CPS", "IPC"} and ("C" in cpc)
    has_yn = tm7_yn == "YN"
    has_mxxss = (
        len(tm8_mxxss) == 5
        and tm8_mxxss[0] == "M"
        and tm8_mxxss[3:5] in {"SS", "ST", "TS", "SA"}
    ) or bool(re.search(r"M[A-Z]{2,4}(?:SS|ST|TS)", tm8_local))
    if cpc == "CPC" and has_yn and has_mxxss:
        return "P1B-1_canonical_Cu"
    if has_cpc and (has_yn or has_mxxss):
        return "P1B-1_variant_Cu_like"
    if cpc == "CPC" and len(tm8_mxxss) == 5 and tm8_mxxss[0] == "H" and tm8_mxxss[3:5] == "SS":
        return "P1B-Mn_CtpC_like"
    return "P1B_non_Cu_or_divergent"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    sqlite_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    if not sqlite_path.exists():
        raise FileNotFoundError(f"Missing PANTHER SQLite cache: {sqlite_path}")

    pr = PantherRelease(sqlite_path)
    tree = pr.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY_ID} not found in {sqlite_path}")
    seqs = pr.sequences(FAMILY_ID)  # long_id -> full-length sequence from <PTHR>.fasta
    msa = pr.alignment(FAMILY_ID)   # an_id -> gapped row from <PTHR>.AN.fasta

    # Build lookup from PTN leaf id to full-length sequence and metadata
    leaves_by_ptn = {}
    anchor_seq = ""
    for an, node in tree.nodes.items():
        if tree.is_leaf(an):
            ptn = tree.ptn_of.get(an, an)
            header = node.long_id  # e.g. HUMAN|HGNC=869|UniProtKB=Q04656
            gapped = msa.get(an, "")
            full_seq = seqs.get(header)
            ungapped = (full_seq if full_seq else gapped.replace("-", "").replace(".", "")).upper()
            leaf_id = tree.leaf(an)
            acc = leaf_id.accession
            org = leaf_id.organism
            sf = tree.subfamily_of.get(an) or "UNASSIGNED"
            leaves_by_ptn[ptn] = {
                "an_id": an,
                "ptn_id": ptn,
                "header": header,
                "organism": org,
                "uniprot_acc": acc,
                "subfamily": sf,
                "gapped": gapped,
                "seq": ungapped,
            }
            if acc == ANCHOR_ACC:
                anchor_seq = ungapped

    if not anchor_seq or len(anchor_seq) != 1500:
        raise RuntimeError(f"Expected 1500-aa Q04656 anchor sequence, got len={len(anchor_seq)}")

    # Check .AN.fasta column of Q04656 Asp1044 vs ECOLI Q59385 Asp523 via embed_row
    q04656_rec = next(v for v in leaves_by_ptn.values() if v["uniprot_acc"] == "Q04656")
    q59385_rec = next(v for v in leaves_by_ptn.values() if v["uniprot_acc"] == "Q59385")
    q04656_d1044_msa_col = column_of_position(embed_row(q04656_rec["gapped"], q04656_rec["seq"]), 1044)
    q59385_d523_msa_col = column_of_position(embed_row(q59385_rec["gapped"], q59385_rec["seq"]), 523)

    aligner = PairwiseAligner(scoring="blastp")
    aligner.mode = "global"

    rows: list[dict[str, str | int]] = []
    for ptn in sorted(leaves_by_ptn.keys()):
        rec = leaves_by_ptn[ptn]
        seq = rec["seq"]
        pos_map = build_anchor_map(aligner, anchor_seq, seq)

        tm1_pos = find_nearest_boundary(pos_map, ANCHOR_SITES["tm1_start"][0], max_delta=50)
        nterm_cutoff = (tm1_pos - 1) if (tm1_pos and tm1_pos > 1) else min(len(seq), 200)
        nterm_seq = seq[:nterm_cutoff]

        cxxc_hits = [f"{m.start() + 1}:{m.group(0)}" for m in CXXC_RE.finditer(nterm_seq)]
        mxcxxc_hits = [f"{m.start() + 1}:{m.group(0)}" for m in MXCXXC_RE.finditer(nterm_seq)]

        tge, tge_pos = extract_window(pos_map, seq, *ANCHOR_SITES["tge"])
        cpc, cpc_pos = extract_window(pos_map, seq, *ANCHOR_SITES["cpc"])
        dktgt, dktgt_pos = extract_window(pos_map, seq, *ANCHOR_SITES["dktgt"])
        e1081, e1081_pos = extract_window(pos_map, seq, *ANCHOR_SITES["e1081"])
        sehpl, sehpl_pos = extract_window(pos_map, seq, *ANCHOR_SITES["sehpl"])
        gdg, gdg_pos = extract_window(pos_map, seq, *ANCHOR_SITES["gdgindsp"])
        tm7_yn, tm7_pos = extract_window(pos_map, seq, *ANCHOR_SITES["tm7_yn"])
        tm8_mxxss, tm8_pos = extract_window(pos_map, seq, *ANCHOR_SITES["tm8_mxxss"])
        dileu, dileu_pos = extract_window(pos_map, seq, *ANCHOR_SITES["dileucine"])

        tm8_end = find_nearest_boundary(pos_map, ANCHOR_SITES["tm8_end"][0], max_delta=30)
        cterm_seq = seq[tm8_end:] if (tm8_end and tm8_end < len(seq)) else ""
        cterm_len = len(cterm_seq)
        has_cterm_ll = "LL" in cterm_seq
        cterm_last4 = seq[-4:] if len(seq) >= 4 else seq
        has_class1_pdz = bool(CLASS1_PDZ_RE.search(seq[-3:])) if len(seq) >= 3 else False

        tm8_start_est = pos_map.get(1391) or pos_map.get(1394)
        tm8_local = seq[max(0, tm8_start_est - 4) : min(len(seq), tm8_start_est + 9)] if tm8_start_est else ""
        selectivity_class = classify_selectivity(cpc, tm7_yn, tm8_mxxss, dktgt, tm8_local)

        rows.append(
            {
                "ptn_id": ptn,
                "subfamily": rec["subfamily"],
                "organism": rec["organism"],
                "uniprot_acc": rec["uniprot_acc"],
                "header": rec["header"],
                "length_aa": len(seq),
                "nterm_len": nterm_cutoff,
                "nterm_cxxc_count": len(cxxc_hits),
                "nterm_mxcxxc_count": len(mxcxxc_hits),
                "nterm_cxxc_motifs": ";".join(cxxc_hits) if cxxc_hits else "-",
                "tge_motif": tge,
                "tge_pos": tge_pos,
                "cpc_motif": cpc,
                "cpc_pos": cpc_pos,
                "dktgt_motif": dktgt,
                "dktgt_pos": dktgt_pos,
                "e1081_res": e1081,
                "e1081_pos": e1081_pos,
                "sehpl_motif": sehpl,
                "sehpl_pos": sehpl_pos,
                "gdgindsp_motif": gdg,
                "gdgindsp_pos": gdg_pos,
                "tm7_yn_motif": tm7_yn,
                "tm7_yn_pos": tm7_pos,
                "tm8_mxxss_motif": tm8_mxxss,
                "tm8_mxxss_pos": tm8_pos,
                "cterm_len": cterm_len,
                "aligned_ll_motif": dileu,
                "aligned_ll_pos": dileu_pos,
                "cterm_has_ll": "yes" if has_cterm_ll else "no",
                "cterm_last4": cterm_last4,
                "cterm_class1_pdz": "yes" if has_class1_pdz else "no",
                "selectivity_class": selectivity_class,
            }
        )

    out_tsv = here / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    # Print concise deterministic summary to stdout
    print(f"Wrote {len(rows)} leaf rows to {out_tsv}")
    print(
        f"PANTHER .AN.fasta register check: Q04656 Asp1044 col={q04656_d1044_msa_col} "
        f"vs Q59385 Asp523 col={q59385_d523_msa_col}"
    )
    sel_counts = Counter(r["selectivity_class"] for r in rows)
    print("Selectivity classes:", dict(sel_counts))
    by_sf: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_sf[str(r["subfamily"])].append(r)
    for sf in sorted(by_sf.keys()):
        srows = by_sf[sf]
        sc = Counter(r["selectivity_class"] for r in srows)
        cxxc_med = sorted(int(r["nterm_cxxc_count"]) for r in srows)[len(srows) // 2]
        print(f"  {sf} (n={len(srows)}): median_CxxC={cxxc_med}, classes={dict(sc)}")
    print("\nNon-canonical / non-Cu leaves:")
    for r in rows:
        if r["selectivity_class"] != "P1B-1_canonical_Cu":
            print(
                f"  {r['ptn_id']} | {r['subfamily']} | {r['organism']} | {r['uniprot_acc']} | "
                f"len={r['length_aa']} | CxxC={r['nterm_cxxc_count']} | TGE={r['tge_motif']}@{r['tge_pos']} | "
                f"CPC={r['cpc_motif']}@{r['cpc_pos']} | DKTGT={r['dktgt_motif']}@{r['dktgt_pos']} | "
                f"TM7={r['tm7_yn_motif']}@{r['tm7_yn_pos']} | TM8={r['tm8_mxxss_motif']}@{r['tm8_mxxss_pos']} | "
                f"{r['selectivity_class']}"
            )


if __name__ == "__main__":
    main()
