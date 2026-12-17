#!/usr/bin/env python3
"""Reproducible, strictly non-circular sequence and phylogenetic survey of PANTHER:PTHR42861.

Inputs (sequence, phylogeny, and ontology metadata ONLY -- zero GOA or PAINT inputs):
  - interpro/panther/PTHR42861/PTHR42861-entries.csv (109 Swiss-Prot entries)
  - .cache/uniprot_seq/<ACC>.fasta (ungapped native UniProt sequences)
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, leaf sequences)
  - interpro/panther/panther.obo (official PANTHER subfamily labels and member index)

Outputs:
  - interpro/panther/PTHR42861/PTHR42861-bioinformatics/survey.tsv
  - stdout summary of clade counts, catalytic core conservation, and TM4/TM5/TM6/TM8
    cation-pocket motifs across all 109 Swiss-Prot entries and all 925 PANTHER tree leaves.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)
from ai_gene_review.validation.family_residue_validator import (
    SequenceCache,
    panther_artifacts,
)

ROOT = Path(__file__).resolve().parents[4]
FAM_DIR = ROOT / "interpro" / "panther" / "PTHR42861"
OUT_DIR = FAM_DIR / "PTHR42861-bioinformatics"
ENTRIES_CSV = FAM_DIR / "PTHR42861-entries.csv"
SURVEY_TSV = OUT_DIR / "survey.tsv"

RE_TGES = re.compile(r"[TSN]GE[A-Z]")
RE_DKTGT = re.compile(r"DKTGT[LI][TSN]")
RE_TGDGVND = re.compile(r"[A-Z]GDG[A-Z][ND]D")
RE_TM4 = re.compile(r"P([EIVATSLM])([GAIVSLM])[LIVMFA][PAEIVL]")
# SERCA TM5 Site I motif: SNVGEVV / ANIGEIA / SNIGEVV / SNIGEVA
RE_SERCA_TM5 = re.compile(r"[SA]N[IVL]G(E)[VIAL]{2}")
# P3A TM5 Arg backflow-barrier motif: e.g. YRIA / YRIS / TIRI / VVRV / YRVL / IRIV / LRIA
RE_P3A_TM5_ARG = re.compile(r"[YTVIFL][AIVSTL](R)[IVLA][AVILFS]")
# P2A TM6 Site II block: [VN/IN][LIVM]{2}[TMN](D)[GS][LP]PA([TSAQMVIL])
RE_P2A_TM6 = re.compile(r"([NI])[LIVM]{2}([TMN])(D)[GS][LP]PA([A-Z])")
# P2D ENA TM6 block: [NIVI][LIVM]{2}T([SC])[FLTP]PAM
RE_ENA_TM6 = re.compile(r"([NIV])[LIVM]{2}(T)([SC])[FLTPC]{2}PA([MIVL])")


def find_offset(
    pattern: re.Pattern[str], seq: str, start: int = 0, end: int | None = None
) -> tuple[int, re.Match[str]] | tuple[int, None]:
    sub = seq[start:end]
    m = pattern.search(sub)
    if m is None:
        return 0, None
    return start + m.start(), m


def classify_clade_in_tree(tree, an: str) -> str:
    lin = set(tree.lineage(an))
    if "AN3" in lin:
        return "P3A_H_ATPase"
    if "AN945" in lin:
        return "P2A_SPCA_Ca_Mn"
    if "AN1086" in lin:
        return "P2A_SERCA_Ca"
    if "AN1625" in lin:
        return "P2D_ENA_Na_K"
    if "AN1703" in lin:
        return "Archaeal_P2_like"
    if "AN1704" in lin:
        return "Bacterial_P2_cation"
    if "AN1734" in lin:
        return "Outgroup_SF150"
    return "Other_in_tree"


def analyze() -> None:
    rel = PantherRelease(ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree("PTHR42861")
    assert tree is not None
    msa = rel.alignment("PTHR42861")
    tree_seqs = rel.sequences("PTHR42861")
    labels, members, _, _ = panther_artifacts(ROOT / "interpro" / "panther")
    seq_cache = SequenceCache(ROOT / ".cache" / "uniprot_seq")

    # Anchor reference columns on human ATP2A1 (O14983, AN1195)
    an_ref = "AN1195"
    ref_seq = tree_seqs[tree.nodes[an_ref].long_id]
    emb_ref = embed_row(msa[an_ref], ref_seq)
    assert emb_ref is not None

    ref_cols = {
        "tges_glu": column_of_position(emb_ref, 183),  # Glu183
        "tm4_gate": column_of_position(emb_ref, 309),  # Glu309 (PEGLP)
        "dktgt_asp": column_of_position(emb_ref, 351),  # Asp351 (DKTGTLT)
        "tgdgvnd_d1": column_of_position(emb_ref, 703),  # Asp703 (TGDGVND)
        "tgdgvnd_d2": column_of_position(emb_ref, 707),  # Asp707 (TGDGVND)
        "tm6_asn": column_of_position(emb_ref, 796),  # Asn796
        "tm6_thr": column_of_position(emb_ref, 799),  # Thr799 (Met in SPCA)
        "tm6_asp": column_of_position(emb_ref, 800),  # Asp800 (Site II Asp)
        "tm6_p5": column_of_position(emb_ref, 805),  # Thr805 (Gln747/777/783 in SPCA)
        "p3a_tm6_asp": column_of_position(
            emb_ref, 813
        ),  # aligns to PMA1 Asp730 / AHA2 Asp684
        "tm8_glu": column_of_position(emb_ref, 908),  # Glu908 (SERCA Site I TM8 Glu)
    }
    for k, v in ref_cols.items():
        assert v is not None, f"Unaligned reference column: {k}"

    # Also anchor AHA2 (P19456, AN375) Arg655 column
    an_aha2 = "AN375"
    aha2_seq = tree_seqs[tree.nodes[an_aha2].long_id]
    emb_aha2 = embed_row(msa[an_aha2], aha2_seq)
    assert emb_aha2 is not None
    col_aha2_r655 = column_of_position(emb_aha2, 655)
    assert col_aha2_r655 is not None

    # 1. Analyze all 109 Swiss-Prot entries in PTHR42861-entries.csv
    with open(ENTRIES_CSV) as f:
        entry_rows = list(csv.DictReader(f))

    survey_records: list[dict[str, str]] = []
    for erow in entry_rows:
        acc = erow["id"]
        seq = seq_cache.get(f"UniProtKB:{acc}")
        assert seq is not None, f"Missing cached sequence for {acc}"

        locs = rel.locate_accession(acc)
        in_pthr42861 = [an for fam, an in locs if fam == "PTHR42861"]
        other_fams = [f"{fam}:{an}" for fam, an in locs if fam != "PTHR42861"]

        an = in_pthr42861[0] if in_pthr42861 else ""
        sf_id = tree.subfamily_of.get(an, "") if an else (members.get(acc) or "")
        sf_label = labels.get(f"PANTHER:{sf_id}", "") if sf_id else ""

        # Map via MSA if in PTHR42861 tree and sequence versions match; also run ungapped motif scan
        emb = embed_row(msa[an], seq) if an else None

        def col_res(col_idx: int) -> str:
            if emb is None:
                return ""
            pos, _ = emb[col_idx]
            return f"{seq[pos - 1]}{pos}" if pos > 0 else "-"

        # Ungapped motif scan on native sequence
        dkt_idx, m_dkt = find_offset(RE_DKTGT, seq)
        dkt_pos = (dkt_idx + 1) if m_dkt else 0
        dkt_str = f"{seq[dkt_pos - 1]}{dkt_pos}" if dkt_pos else "MISSING"

        tge_start = max(0, dkt_idx - 230) if m_dkt else 0
        tge_idx, m_tge = find_offset(
            RE_TGES, seq, tge_start, dkt_idx if m_dkt else len(seq)
        )
        tge_pos = (tge_idx + 3) if m_tge else 0  # Glu of xGEx
        tge_str = (
            f"{seq[tge_pos - 1]}{tge_pos}({m_tge.group(0)})" if m_tge else "MISSING"
        )

        tgd_idx, m_tgd = find_offset(RE_TGDGVND, seq, dkt_idx if m_dkt else 0)
        tgd_pos = (tgd_idx + 3) if m_tgd else 0  # first Asp of xGDGx[ND]D
        tgd_d2 = (tgd_idx + 7) if m_tgd else 0  # second Asp/Asn+1 of xGDGx[ND]D
        tgd_motif = m_tgd.group(0) if m_tgd else ""
        tgd_str = (
            f"{seq[tgd_pos - 1]}{tgd_pos}/{seq[tgd_d2 - 1]}{tgd_d2}({tgd_motif})"
            if m_tgd
            else "MISSING"
        )

        catalytic_intact = bool(m_dkt and m_tge and m_tgd)

        # TM4 motif right before DKTGTLT (within 70 aa upstream of DKTGTLT)
        tm4_str = col_res(ref_cols["tm4_gate"])
        if not tm4_str and dkt_pos > 45:
            w_start = max(0, dkt_pos - 65)
            m_tm4 = RE_TM4.search(seq[w_start:dkt_pos])
            if m_tm4:
                p_gate = w_start + m_tm4.start() + 2
                tm4_str = f"{seq[p_gate - 1]}{p_gate}({m_tm4.group(0)})"
        elif tm4_str and dkt_pos > 45:
            w_start = max(0, dkt_pos - 65)
            m_tm4 = RE_TM4.search(seq[w_start:dkt_pos])
            if m_tm4:
                tm4_str = f"{tm4_str}({m_tm4.group(0)})"

        # SERCA TM5 Site I Glu scan downstream of TGDGxND
        serca_tm5_str = "ABSENT"
        if tgd_d2:
            m_stm5 = RE_SERCA_TM5.search(seq[tgd_d2 : tgd_d2 + 95])
            if m_stm5:
                e_pos = tgd_d2 + m_stm5.start(1) + 1
                serca_tm5_str = f"E{e_pos}({m_stm5.group(0)})"

        # TM6 Site II / ENA / P3A scan
        tm6_site2_str = col_res(ref_cols["tm6_asp"])
        tm6_p5_str = col_res(ref_cols["tm6_p5"])
        p3a_asp_str = col_res(ref_cols["p3a_tm6_asp"])
        tm8_glu_str = col_res(ref_cols["tm8_glu"])

        if not emb and tgd_d2:
            # Out-of-tree Swiss-Prot proteins: scan window [tgd_d2+50 : tgd_d2+160]
            win6_start = tgd_d2 + 45
            win6 = seq[win6_start : tgd_d2 + 165]
            m_p2a6 = RE_P2A_TM6.search(win6)
            m_ena6 = RE_ENA_TM6.search(win6)
            if m_p2a6:
                d_pos = win6_start + m_p2a6.start(3) + 1
                p5_pos = win6_start + m_p2a6.start(4) + 1
                tm6_site2_str = f"D{d_pos}"
                tm6_p5_str = f"{seq[p5_pos - 1]}{p5_pos}"
            elif m_ena6:
                s_pos = win6_start + m_ena6.start(3) + 1
                m_pos = win6_start + m_ena6.start(4) + 1
                tm6_site2_str = f"{seq[s_pos - 1]}{s_pos}"
                tm6_p5_str = f"{seq[m_pos - 1]}{m_pos}"
            else:
                # Check P3A single proton-acceptor Asp (ALN[D]GT / IFA[D]VA / IFA[D]IA / LLN[D]GC)
                m_p3a6 = re.search(r"[AIVLF]{2}[ANSTG](D)[GVAIC][ATVSCL][TIAML]", win6)
                if m_p3a6:
                    pd_pos = win6_start + m_p3a6.start(1) + 1
                    p3a_asp_str = f"D{pd_pos}"
            # Check SERCA TM8 Glu motif ([VLI][TMSCV][IVL](E)[MLIV][CTASLF])
            win8_start = tgd_d2 + 140
            win8 = seq[win8_start : tgd_d2 + 320]
            m_tm8 = re.search(r"[VLIM][TSACV][IVLF](E)[MLIV][CTASLF]", win8)
            if m_tm8:
                e8_pos = win8_start + m_tm8.start(1) + 1
                tm8_glu_str = f"E{e8_pos}"

        # Classify functional group strictly from native sequence motifs + tree placement (zero GOA/PAINT/gene-name circularity)
        if not catalytic_intact:
            seq_class = "Truncated_or_fusion_noncatalytic"
        elif an:
            seq_class = classify_clade_in_tree(tree, an)
        elif tm4_str and "(PEMLP)" in tm4_str and tgd_motif.endswith("GIND"):
            seq_class = "Bacterial_P3B_MgtAB_Mg"
        elif serca_tm5_str.startswith("E") and (
            tm8_glu_str.startswith("E") or tm6_site2_str.startswith("D")
        ):
            seq_class = "P2A_SERCA_Ca"
        elif tm6_site2_str.startswith("D") and tm6_p5_str.startswith("Q"):
            seq_class = "P2A_SPCA_Ca_Mn"
        elif tm6_site2_str[:1] in ("S", "C") and tm6_p5_str.startswith("M"):
            seq_class = "P2D_ENA_Na_K"
        elif p3a_asp_str.startswith("D") and not tm4_str.startswith("E"):
            seq_class = "P3A_H_ATPase"
        else:
            seq_class = "Bacterial_P2_cation"

        survey_records.append(
            {
                "accession": acc,
                "gene": erow["gene"] or "-",
                "organism": erow["source_tax_name"],
                "length": str(len(seq)),
                "tree_status": (
                    f"PTHR42861:{an}"
                    if an
                    else (",".join(other_fams) if other_fams else "not_in_ref_tree")
                ),
                "subfamily": sf_id or "-",
                "subfamily_label": sf_label or "-",
                "structural_class": seq_class,
                "catalytic_core_intact": "yes" if catalytic_intact else "NO",
                "a_domain_tge": tge_str,
                "tm4_selectivity_site": tm4_str or "-",
                "p_domain_dktgt_asp": dkt_str,
                "p_domain_tgdgvnd": tgd_str,
                "serca_tm5_site1_glu": serca_tm5_str,
                "tm6_site2_pos": tm6_site2_str or "-",
                "tm6_plus5_pos": tm6_p5_str or "-",
                "p3a_tm6_proton_asp": p3a_asp_str or "-",
                "tm8_site1_pos": tm8_glu_str or "-",
            }
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fieldnames = list(survey_records[0].keys())
    with open(SURVEY_TSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(survey_records)

    print(f"Wrote {len(survey_records)} rows to {SURVEY_TSV.relative_to(ROOT)}")
    cls_counts = Counter(r["structural_class"] for r in survey_records)
    print("\n=== SWISS-PROT 109 ENTRIES BY STRUCTURAL CLASS ===")
    for k, v in cls_counts.most_common():
        print(f"  {k:34s}: {v:3d}")

    print("\n=== CATALYTICALLY INCOMPLETE OUTLIERS ===")
    for r in survey_records:
        if r["catalytic_core_intact"] == "NO":
            print(" ", r)

    # 2. Summarize all 925 PANTHER 19.0 PTHR42861 tree leaves
    leaves = tree.leaves_below(tree.root)
    print(f"\n=== PANTHER 19.0 PTHR42861 TREE LEAVES ({len(leaves)} total) ===")
    clade_stats: dict[str, Counter[str]] = {}
    for lv in leaves:
        clade = classify_clade_in_tree(tree, lv)
        st = clade_stats.setdefault(clade, Counter())
        st["total"] += 1
        fseq = tree_seqs[tree.nodes[lv].long_id]
        emb = embed_row(msa[lv], fseq)
        assert emb is not None

        def aa_at(col_idx: int) -> str:
            p, _ = emb[col_idx]
            return fseq[p - 1] if p > 0 else "-"

        if aa_at(ref_cols["dktgt_asp"]) == "D":
            st["dktgt_D"] += 1
        if aa_at(ref_cols["tges_glu"]) == "E":
            st["tges_E"] += 1
        if (
            aa_at(ref_cols["tgdgvnd_d1"]) == "D"
            and aa_at(ref_cols["tgdgvnd_d2"]) == "D"
        ):
            st["tgdgvnd_DD"] += 1
        if aa_at(ref_cols["tm4_gate"]) == "E":
            st["tm4_E"] += 1
        if aa_at(ref_cols["tm6_asp"]) == "D":
            st["tm6_site2_D"] += 1
        if aa_at(ref_cols["tm6_p5"]) == "Q":
            st["tm6_p5_Q"] += 1
        if aa_at(ref_cols["tm8_glu"]) == "E":
            st["tm8_site1_E"] += 1
        if aa_at(ref_cols["p3a_tm6_asp"]) == "D":
            st["p3a_tm6_D"] += 1
        if RE_SERCA_TM5.search(fseq):
            st["serca_tm5_E"] += 1

    for clade, st in clade_stats.items():
        print(f"  {clade:22s}: {dict(st)}")


if __name__ == "__main__":
    analyze()
