#!/usr/bin/env python3
"""Reproducible, strictly non-circular sequence and motif survey of PANTHER:PTHR43294.

Inputs (sequence, alignment, tree topology, and member metadata ONLY):
  - .cache/panther_release/PANTHER19.0.sqlite (tree, alignment, native leaf sequences)
  - interpro/panther/PTHR43294/PTHR43294-entries.csv (curated UniProt member list)
  - .cache/uniprot_seq/<ACC>.seq and <ACC>.sv (ungapped canonical UniProt sequences)

Never reads GOA annotations, PAINT node/leaf assertions, or curated review files.
All motif slices and 1-based Met1-inclusive residue coordinates are extracted and
verified directly against ungapped native protein sequences.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
FAMILY_ID = "PTHR43294"
ENTRIES_CSV = (
    REPO_ROOT / "interpro" / "panther" / FAMILY_ID / f"{FAMILY_ID}-entries.csv"
)
PANTHER_DB = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
UNIPROT_SEQ_DIR = REPO_ROOT / ".cache" / "uniprot_seq"
SURVEY_TSV = HERE / "survey.tsv"

# Reference anchor: human ATP1A1 (UniProtKB:P05023, sequence version 1, 1023 aa, AN176)
ANCHOR_ACC = "P05023"
ANCHOR_AN = "AN176"

ANCHOR_SITES = {
    "a_tges_glu": 221,  # A-domain actuator phosphatase loop 218-LTGES-222 (Glu221)
    "tm4_pegl_glu": 334,  # TM4 cation-binding site II 332-VPEGL-336 (Glu334)
    "p_dktgt_asp": 376,  # P-domain catalytic nucleophile 376-DKTGTLT-382 (Asp376)
    "p_dktgt_lys": 377,  # P-domain phosphoryl-stabilizing Lys377
    "p_dktgt_thr": 378,  # P-domain Thr378
    "n_kgape_lys": 508,  # N-domain nucleotide-binding pocket 508-KGAPE-512 (Lys508)
    "p_tgdgvnd_asp1": 717,  # P-domain Mg2+ ligand 1 in 715-TGDGVND-721 (Asp717)
    "p_tgdgvnd_asp2": 721,  # P-domain Mg2+ ligand 2 in 715-TGDGVND-721 (Asp721)
    "tm5_selectivity": 782,  # TM5 selectivity switch: Ser782 (ATP1A1-4) vs Lys793 (ATP4A) / Lys797 (ATP12A)
    "tm5_cation_glu": 786,  # TM5 site I/II cation ligand Glu786 (779-TLTSNIPEI-787)
    "tm6_site1": 811,  # TM6 cation/counterion residue 1: Asp811 (ATP1A1-4/ATP12A) vs Glu822 (ATP4A)
    "tm6_asp2": 815,  # TM6 site I/III ligand 2: Asp815 (809-CIDLGTD-815)
    "tm8_asp": 933,  # TM8 site III Na+-coordinating Asp933 (930-QWAD-933)
}


def native_window(seq: str, pos_1based: int, left: int, right: int) -> str:
    """Slice an ungapped native window around 1-based pos_1based and assert zero gaps."""
    if pos_1based <= 0 or pos_1based > len(seq):
        return "MISSING"
    start = max(0, pos_1based - 1 - left)
    end = min(len(seq), pos_1based + right)
    sub = seq[start:end]
    assert "-" not in sub and "." not in sub, (
        f"Gap character found in native slice: {sub}"
    )
    return f"{start + 1}-{sub}-{end}"


def load_uniprot_seq(acc: str) -> tuple[str, str]:
    """Return (ungapped_seq, sequence_version) from .cache/uniprot_seq if cached."""
    seq_path = UNIPROT_SEQ_DIR / f"{acc}.seq"
    sv_path = UNIPROT_SEQ_DIR / f"{acc}.sv"
    seq = seq_path.read_text().strip() if seq_path.exists() else ""
    sv = sv_path.read_text().strip() if sv_path.exists() else ""
    assert "-" not in seq, f"Unexpected gap in cached UniProt sequence for {acc}"
    return seq, sv


def classify_sequence(
    res_map: dict[str, tuple[str, int]],
    native_seq: str,
) -> str:
    """Assign sequence-intrinsic mechanistic class without consulting GO or PAINT."""
    e_tges = res_map["a_tges_glu"][0]
    d_dktgt = res_map["p_dktgt_asp"][0]
    k_dktgt = res_map["p_dktgt_lys"][0]
    d_mg1 = res_map["p_tgdgvnd_asp1"][0]
    d_mg2 = res_map["p_tgdgvnd_asp2"][0]

    # Fallback regex check on native sequence in case an extreme divergence shifted MSA columns
    has_native_tges = bool(re.search(r"TGES", native_seq))
    has_native_dktgt = bool(re.search(r"DKTGT[LIVM]T", native_seq))
    has_native_tgd = bool(re.search(r"TGDG[A-Z]ND", native_seq))

    catalytic_intact = (
        (e_tges == "E" or has_native_tges)
        and (d_dktgt == "D" and k_dktgt == "K" or has_native_dktgt)
        and ((d_mg1 == "D" and d_mg2 == "D") or has_native_tgd)
    )
    if not catalytic_intact:
        return "CATALYTICALLY_DEGENERATE"

    tm5_sel = res_map["tm5_selectivity"][0]
    tm5_glu = res_map["tm5_cation_glu"][0]
    tm6_1 = res_map["tm6_site1"][0]
    tm6_2 = res_map["tm6_asp2"][0]

    # Metazoan P2C pumps conserve TM5 Glu and TM6 Asp2 (or conservative Ser/Asn in rare arthropod paralogs)
    # alongside the P2C TM5 signature [TSILV][LIVMA][TS][SKNHAT][NKSR][LIV][PA]E
    has_p2c_tm5 = bool(
        re.search(r"[TSILV][LIVMA][TS][SKNHAT][NKSR][LIVM][PA]E", native_seq)
    )
    is_p2c_scaffold = tm5_glu == "E" and (tm6_2 in ("D", "N", "S")) and has_p2c_tm5
    if is_p2c_scaffold:
        if tm5_sel == "K" and tm6_1 == "E":
            return "STRICT_HK_P2C_LYS_GLU"
        if tm5_sel == "K" and tm6_1 == "D":
            return "APICAL_HK_P2C_LYS_ASP"
        if tm5_sel in ("S", "T", "N", "A") and tm6_1 == "D":
            return "ELECTROGENIC_NAK_P2C_SER_ASP"
        return "DIVERGENT_P2C_PUMP"

    return "NON_P2C_BASAL_P_ATPASE"


def extract_non_tree_sites(seq: str) -> dict[str, tuple[str, int]]:
    """Locate homologous catalytic and transmembrane sites directly on ungapped sequence."""
    out: dict[str, tuple[str, int]] = {k: ("-", 0) for k in ANCHOR_SITES}

    m_tges = re.search(r"[LIVM]TGES", seq)
    if m_tges:
        pos = m_tges.start() + 4  # 1-based Glu in LTGES
        out["a_tges_glu"] = (seq[pos - 1], pos)

    m_pegl = re.search(r"[VAIML]PEG[LVIM]", seq)
    if m_pegl:
        pos = m_pegl.start() + 3  # 1-based Glu in VPEGL
        out["tm4_pegl_glu"] = (seq[pos - 1], pos)

    m_dktgt = re.search(r"DKTGT[LIVMA]T", seq)
    if m_dktgt:
        d_pos = m_dktgt.start() + 1
        out["p_dktgt_asp"] = (seq[d_pos - 1], d_pos)
        out["p_dktgt_lys"] = (seq[d_pos], d_pos + 1)
        out["p_dktgt_thr"] = (seq[d_pos + 1], d_pos + 2)

    m_kgape = re.search(r"KGAP[EQD]", seq)
    if m_kgape:
        pos = m_kgape.start() + 1
        out["n_kgape_lys"] = (seq[pos - 1], pos)

    m_tgd = re.search(r"TGDG[VAIML]ND", seq)
    if m_tgd:
        d1 = m_tgd.start() + 3
        d2 = m_tgd.start() + 7
        out["p_tgdgvnd_asp1"] = (seq[d1 - 1], d1)
        out["p_tgdgvnd_asp2"] = (seq[d2 - 1], d2)

    m_tm5 = re.search(r"[TSILV][LIVMA][TS]([SKNHAT])[NKSR][LIVM][PA]E[LIVMA]", seq)
    if m_tm5:
        sel_pos = m_tm5.start() + 4
        glu_pos = m_tm5.start() + 8
        out["tm5_selectivity"] = (seq[sel_pos - 1], sel_pos)
        out["tm5_cation_glu"] = (seq[glu_pos - 1], glu_pos)

    m_tm6 = re.search(r"[CFMVI]I([DE])L[GCL]TD", seq)
    if m_tm6:
        s1_pos = m_tm6.start() + 3
        s2_pos = m_tm6.start() + 7
        out["tm6_site1"] = (seq[s1_pos - 1], s1_pos)
        out["tm6_asp2"] = (seq[s2_pos - 1], s2_pos)

    cterm_offset = min(len(seq), 800)
    m_tm8 = re.search(r"Q[WIAVF][AVTF]D", seq[cterm_offset:])
    if m_tm8:
        d_pos = cterm_offset + m_tm8.start() + 4
        out["tm8_asp"] = (seq[d_pos - 1], d_pos)

    return out


def main() -> None:
    rel = PantherRelease(PANTHER_DB)
    tree = rel.tree(FAMILY_ID)
    msa = rel.alignment(FAMILY_ID)
    panther_seqs = rel.sequences(FAMILY_ID)

    anchor_long = tree.nodes[ANCHOR_AN].long_id
    assert anchor_long is not None
    anchor_seq = panther_seqs[anchor_long]
    u_anchor_seq, u_anchor_sv = load_uniprot_seq(ANCHOR_ACC)
    assert anchor_seq == u_anchor_seq, (
        "PANTHER19.0 P05023 sequence differs from UniProt P05023 v1"
    )
    anchor_emb = embed_row(msa[ANCHOR_AN], anchor_seq)
    anchor_cols = {
        k: column_of_position(anchor_emb, pos) for k, pos in ANCHOR_SITES.items()
    }

    entries_by_acc: dict[str, dict[str, str]] = {}
    with ENTRIES_CSV.open() as fh:
        for row in csv.DictReader(fh):
            entries_by_acc[row["id"]] = row

    survey_rows: list[dict[str, str]] = []
    seen_entry_accs: set[str] = set()

    # 1. Process all 205 PANTHER19.0 tree leaves
    for an in sorted(tree.nodes, key=lambda x: int(x[2:])):
        nd = tree.nodes[an]
        if nd.event != "LEAF" or not nd.long_id:
            continue
        sf = tree.subfamily_of.get(an, "")
        ptn = tree.ptn_of.get(an, "")
        org_code = nd.long_id.split("|")[0]
        m_acc = re.search(r"UniProtKB=([A-Z0-9]+)", nd.long_id)
        acc = m_acc.group(1) if m_acc else nd.long_id
        p_seq = panther_seqs.get(nd.long_id, "")
        u_seq, u_sv = load_uniprot_seq(acc)
        native_seq = p_seq
        seq_match = "N/A"
        if u_seq:
            seq_match = (
                "EXACT" if u_seq == p_seq else f"LEN_{len(p_seq)}_VS_{len(u_seq)}"
            )
        assert "-" not in native_seq, f"Gap in native leaf sequence {an}"

        emb = embed_row(msa[an], native_seq)
        assert emb is not None, f"embed_row failed on {an}"
        res_map: dict[str, tuple[str, int]] = {}
        for k, col in anchor_cols.items():
            pos_1, _certain = emb[col]
            ch = msa[an][col].upper()
            if pos_1 > 0:
                assert native_seq[pos_1 - 1] == ch, (
                    f"Residue mismatch at {an} {k}: {native_seq[pos_1 - 1]} vs {ch}"
                )
                res_map[k] = (ch, pos_1)
            else:
                res_map[k] = ("-", 0)

        pred_class = classify_sequence(res_map, native_seq)
        entry_meta = entries_by_acc.get(acc, {})
        if acc in entries_by_acc:
            seen_entry_accs.add(acc)

        survey_rows.append(
            {
                "source": "PANTHER_TREE",
                "an_id": an,
                "ptn_id": ptn,
                "uniprot_acc": acc,
                "seq_version": u_sv or "-",
                "panther_vs_uniprot": seq_match,
                "organism": org_code,
                "gene_symbol": entry_meta.get("gene", "") or "-",
                "subfamily_id": sf,
                "length_aa": str(len(native_seq)),
                "a_tges_motif": native_window(
                    native_seq, res_map["a_tges_glu"][1], 3, 1
                ),
                "a_tges_glu": f"{res_map['a_tges_glu'][0]}{res_map['a_tges_glu'][1] or ''}",
                "tm4_pegl_motif": native_window(
                    native_seq, res_map["tm4_pegl_glu"][1], 2, 2
                ),
                "tm4_pegl_glu": f"{res_map['tm4_pegl_glu'][0]}{res_map['tm4_pegl_glu'][1] or ''}",
                "p_dktgt_motif": native_window(
                    native_seq, res_map["p_dktgt_asp"][1], 0, 6
                ),
                "p_dktgt_asp": f"{res_map['p_dktgt_asp'][0]}{res_map['p_dktgt_asp'][1] or ''}",
                "n_kgape_lys": f"{res_map['n_kgape_lys'][0]}{res_map['n_kgape_lys'][1] or ''}",
                "p_tgdgvnd_motif": native_window(
                    native_seq, res_map["p_tgdgvnd_asp1"][1], 2, 4
                ),
                "p_tgdgvnd_asp1": f"{res_map['p_tgdgvnd_asp1'][0]}{res_map['p_tgdgvnd_asp1'][1] or ''}",
                "p_tgdgvnd_asp2": f"{res_map['p_tgdgvnd_asp2'][0]}{res_map['p_tgdgvnd_asp2'][1] or ''}",
                "tm5_motif": native_window(
                    native_seq, res_map["tm5_selectivity"][1], 3, 5
                ),
                "tm5_selectivity": f"{res_map['tm5_selectivity'][0]}{res_map['tm5_selectivity'][1] or ''}",
                "tm5_cation_glu": f"{res_map['tm5_cation_glu'][0]}{res_map['tm5_cation_glu'][1] or ''}",
                "tm6_motif": native_window(native_seq, res_map["tm6_site1"][1], 2, 4),
                "tm6_site1": f"{res_map['tm6_site1'][0]}{res_map['tm6_site1'][1] or ''}",
                "tm6_asp2": f"{res_map['tm6_asp2'][0]}{res_map['tm6_asp2'][1] or ''}",
                "tm8_motif": native_window(native_seq, res_map["tm8_asp"][1], 3, 0),
                "tm8_asp": f"{res_map['tm8_asp'][0]}{res_map['tm8_asp'][1] or ''}",
                "predicted_class": pred_class,
            }
        )

    # 2. Process curated PTHR43294-entries.csv members not in reference-proteome tree
    for acc, meta in sorted(entries_by_acc.items()):
        if acc in seen_entry_accs:
            continue
        u_seq, u_sv = load_uniprot_seq(acc)
        assert u_seq, f"Missing cached UniProt sequence for entries.csv member {acc}"
        res_map = extract_non_tree_sites(u_seq)
        pred_class = classify_sequence(res_map, u_seq)
        survey_rows.append(
            {
                "source": "ENTRIES_CSV_ONLY",
                "an_id": "-",
                "ptn_id": "-",
                "uniprot_acc": acc,
                "seq_version": u_sv or "-",
                "panther_vs_uniprot": "UNIPROT_ONLY",
                "organism": meta["source_tax_name"],
                "gene_symbol": meta["gene"] or "-",
                "subfamily_id": meta["subfamily"],
                "length_aa": str(len(u_seq)),
                "a_tges_motif": native_window(u_seq, res_map["a_tges_glu"][1], 3, 1),
                "a_tges_glu": f"{res_map['a_tges_glu'][0]}{res_map['a_tges_glu'][1] or ''}",
                "tm4_pegl_motif": native_window(
                    u_seq, res_map["tm4_pegl_glu"][1], 2, 2
                ),
                "tm4_pegl_glu": f"{res_map['tm4_pegl_glu'][0]}{res_map['tm4_pegl_glu'][1] or ''}",
                "p_dktgt_motif": native_window(u_seq, res_map["p_dktgt_asp"][1], 0, 6),
                "p_dktgt_asp": f"{res_map['p_dktgt_asp'][0]}{res_map['p_dktgt_asp'][1] or ''}",
                "n_kgape_lys": f"{res_map['n_kgape_lys'][0]}{res_map['n_kgape_lys'][1] or ''}",
                "p_tgdgvnd_motif": native_window(
                    u_seq, res_map["p_tgdgvnd_asp1"][1], 2, 4
                ),
                "p_tgdgvnd_asp1": f"{res_map['p_tgdgvnd_asp1'][0]}{res_map['p_tgdgvnd_asp1'][1] or ''}",
                "p_tgdgvnd_asp2": f"{res_map['p_tgdgvnd_asp2'][0]}{res_map['p_tgdgvnd_asp2'][1] or ''}",
                "tm5_motif": native_window(u_seq, res_map["tm5_selectivity"][1], 3, 5),
                "tm5_selectivity": f"{res_map['tm5_selectivity'][0]}{res_map['tm5_selectivity'][1] or ''}",
                "tm5_cation_glu": f"{res_map['tm5_cation_glu'][0]}{res_map['tm5_cation_glu'][1] or ''}",
                "tm6_motif": native_window(u_seq, res_map["tm6_site1"][1], 2, 4),
                "tm6_site1": f"{res_map['tm6_site1'][0]}{res_map['tm6_site1'][1] or ''}",
                "tm6_asp2": f"{res_map['tm6_asp2'][0]}{res_map['tm6_asp2'][1] or ''}",
                "tm8_motif": native_window(u_seq, res_map["tm8_asp"][1], 3, 0),
                "tm8_asp": f"{res_map['tm8_asp'][0]}{res_map['tm8_asp'][1] or ''}",
                "predicted_class": pred_class,
            }
        )

    fieldnames = list(survey_rows[0].keys())
    with SURVEY_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(survey_rows)

    tree_rows = [r for r in survey_rows if r["source"] == "PANTHER_TREE"]
    extra_rows = [r for r in survey_rows if r["source"] == "ENTRIES_CSV_ONLY"]
    print(f"Wrote {len(survey_rows)} rows to {SURVEY_TSV.relative_to(REPO_ROOT)}")
    print(f"  PANTHER19.0 tree leaves: {len(tree_rows)}")
    print(f"  Additional PTHR43294-entries.csv Swiss-Prot members: {len(extra_rows)}")

    sf_class = defaultdict(Counter)
    sf_tm56 = defaultdict(Counter)
    for r in tree_rows:
        sf_class[r["subfamily_id"]][r["predicted_class"]] += 1
        pair = f"{r['tm5_selectivity'][:1]}/{r['tm6_site1'][:1]}"
        sf_tm56[r["subfamily_id"]][pair] += 1

    print("\n=== TREE SUBFAMILY SUMMARY ===")
    for sf in sorted(sf_class, key=lambda x: int(x.split(":SF")[1])):
        tot = sum(sf_class[sf].values())
        cls_s = ", ".join(f"{k}:{v}" for k, v in sf_class[sf].most_common())
        pair_s = ", ".join(f"{k}:{v}" for k, v in sf_tm56[sf].most_common())
        print(f"  {sf:15s} (n={tot:2d}) | classes: {cls_s:42s} | TM5/TM6_1: {pair_s}")

    print("\n=== HUMAN 6 PARALOGS NATIVE COORDINATE TABLE ===")
    for acc in ["P05023", "P50993", "P13637", "Q13733", "P20648", "P54707"]:
        r = next(x for x in tree_rows if x["uniprot_acc"] == acc)
        print(
            f"  {r['gene_symbol']:6s} ({acc} v{r['seq_version']}, {r['length_aa']} aa, {r['an_id']}, {r['subfamily_id']}): "
            f"A={r['a_tges_motif']} | TM4={r['tm4_pegl_motif']} | P={r['p_dktgt_motif']} | "
            f"Mg={r['p_tgdgvnd_motif']} | TM5={r['tm5_motif']} ({r['tm5_selectivity']},{r['tm5_cation_glu']}) | "
            f"TM6={r['tm6_motif']} ({r['tm6_site1']},{r['tm6_asp2']}) | TM8={r['tm8_motif']} -> {r['predicted_class']}"
        )

    print("\n=== CATALYTICALLY DEGENERATE TREE LEAVES ===")
    for r in tree_rows:
        if r["predicted_class"] == "CATALYTICALLY_DEGENERATE":
            print(
                f"  {r['an_id']} {r['ptn_id']} {r['organism']} {r['uniprot_acc']} ({r['subfamily_id']}, {r['length_aa']} aa): "
                f"TGES={r['a_tges_motif']} DKTGT={r['p_dktgt_motif']} TGDGVND={r['p_tgdgvnd_motif']}"
            )


if __name__ == "__main__":
    main()
