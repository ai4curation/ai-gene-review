#!/usr/bin/env python3
"""Reproducible, non-circular sequence, structural-feature, and phylogenetic survey of PANTHER:PTHR13292.

Reads strictly from sequence, UniProt feature-table (SQ/FT), and phylogenetic inputs (zero GO term input):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 NHX tree, subfamilies, MSA, full sequences; plus PTHR19.0_budding_yeast check)
  - .cache/panther/panther-members-19.0.tsv (indexed PTHR13292 members)
  - genes/*/*/*-uniprot.txt and .cache/uniprot_seq/*.{seq,sv,txt} (committed and cached UniProtKB records)
  - interpro/panther/PTHR13292/PTHR13292-entries.csv (reviewed Swiss-Prot entries)

Programmatically locates and verifies all residue coordinates, motif windows (asserting end - start + 1 == len(window)),
and alternative splice isoforms on the human ATG101 anchor (UniProtKB:Q9BSB4) and clade-spanning orthologs:
  1. Polar core of the Atg13-heterodimerization interface on alpha-A / beta2-beta3 (His31, Asp54 in Q9BSB4)
  2. Conserved WF finger loop between beta3 and alpha-B (Trp110, Pro111, Phe112 in Q9BSB4; Trp94, Phe95 in S. pombe O13978)
  3. Core alpha-C hydrophobic Atg13-binding patch (Ile152, Ile153, Val156 in Q9BSB4; FT REGION 152..156)
  4. Versatile C-terminal PtdIns3K-bridging tail/helix (residues 197..218 in Q9BSB4, including Thr202, Val204, Thr206)
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY_ID = "PTHR13292"
ANCHOR_ACC = "Q9BSB4"

COMMITTED_UNIPROT_PATHS = {
    "Q9BSB4": "genes/human/ATG101/ATG101-uniprot.txt",
    "Q9D8Z6": "genes/mouse/Atg101/Atg101-uniprot.txt",
    "Q3B736": "genes/DANRE/atg101/atg101-uniprot.txt",
    "Q9VWQ1": "genes/DROME/Atg101/Atg101-uniprot.txt",
    "Q95XH2": "genes/worm/epg-9/epg-9-uniprot.txt",
    "O13978": "genes/SCHPO/atg101/atg101-uniprot.txt",
    "F4K265": "genes/ARATH/ATG101/ATG101-uniprot.txt",
}


def parse_uniprot_txt(txt: str) -> dict[str, object]:
    """Extract sequence, sequence version, length, and FT lines from a UniProt flat file."""
    sv_m = re.search(r"^DT   .+sequence version (\d+)\.", txt, re.M)
    sv = int(sv_m.group(1)) if sv_m else None
    sq_m = re.search(r"^SQ   SEQUENCE\s+(\d+)\s+AA;.*\n((?:     .*\n)+)//", txt, re.M)
    if not sq_m:
        raise RuntimeError("Could not parse SQ block from UniProt flat file")
    declared_len = int(sq_m.group(1))
    seq = re.sub(r"\s+", "", sq_m.group(2))
    assert len(seq) == declared_len, f"SQ length mismatch: {len(seq)} != {declared_len}"
    ft_lines = [line for line in txt.splitlines() if line.startswith("FT   ")]
    return {"seq": seq, "sv": sv, "length": declared_len, "ft_lines": ft_lines}


def format_window(seq: str, start: int, end: int) -> str:
    """Format a 1-based inclusive window start-SEQ-end and assert exact coordinate arithmetic."""
    assert 1 <= start <= end <= len(seq), f"Invalid window {start}..{end} for len {len(seq)}"
    sub = seq[start - 1 : end]
    assert end - start + 1 == len(sub), f"Window length mismatch: {end - start + 1} != {len(sub)}"
    return f"{start}-{sub}-{end}"


def find_anchor_features(anchor_seq: str) -> dict[str, int]:
    """Locate conserved structural and functional residues dynamically on human ATG101 (Q9BSB4)."""
    # Polar core on alpha-A (His31 in LLHRST) and beta2-beta3 loop (Asp54 in TQDVDC)
    m_h31 = re.search(r"LLHR", anchor_seq[:60])
    if not m_h31:
        raise RuntimeError("Could not locate alpha-A LLHR motif in Q9BSB4")
    h31 = m_h31.start() + 3

    m_d54 = re.search(r"QDVDC", anchor_seq[:80])
    if not m_d54:
        raise RuntimeError("Could not locate QDVDC polar-core motif in Q9BSB4")
    d54 = m_d54.start() + 2

    # Conserved WF finger (WPF in human Q9BSB4)
    m_wf = re.search(r"WPF", anchor_seq)
    if not m_wf:
        raise RuntimeError("Could not locate WPF finger motif in Q9BSB4")
    w110 = m_wf.start() + 1
    p111 = m_wf.start() + 2
    f112 = m_wf.start() + 3

    # Core alpha-C hydrophobic Atg13-heterodimerization patch (IINIVEV -> Ile152, Ile153, Val156)
    m_ac = re.search(r"IINIVEV", anchor_seq)
    if not m_ac:
        raise RuntimeError("Could not locate alpha-C IINIVEV motif in Q9BSB4")
    i152 = m_ac.start() + 1
    i153 = m_ac.start() + 2
    v156 = m_ac.start() + 5

    # C-terminal PtdIns3K-bridging hinge/helix (TSVTT -> Thr202, Val204, Thr206)
    m_ct = re.search(r"TSVTT", anchor_seq)
    if not m_ct:
        raise RuntimeError("Could not locate C-terminal TSVTT segment in Q9BSB4")
    t202 = m_ct.start() + 1
    v204 = m_ct.start() + 3
    t206 = m_ct.start() + 5

    feats = {
        "polar_h31": h31,
        "polar_d54": d54,
        "wf_w110": w110,
        "wf_p111": p111,
        "wf_f112": f112,
        "ac_i152": i152,
        "ac_i153": i153,
        "ac_v156": v156,
        "ct_t202": t202,
        "ct_v204": v204,
        "ct_t206": t206,
    }
    expected = {
        "polar_h31": ("H", 31),
        "polar_d54": ("D", 54),
        "wf_w110": ("W", 110),
        "wf_p111": ("P", 111),
        "wf_f112": ("F", 112),
        "ac_i152": ("I", 152),
        "ac_i153": ("I", 153),
        "ac_v156": ("V", 156),
        "ct_t202": ("T", 202),
        "ct_v204": ("V", 204),
        "ct_t206": ("T", 206),
    }
    for k, (exp_aa, exp_pos) in expected.items():
        pos = feats[k]
        assert pos == exp_pos, f"{k}: got pos {pos}, expected {exp_pos}"
        assert anchor_seq[pos - 1] == exp_aa, f"{k}: got {anchor_seq[pos - 1]}, expected {exp_aa}"
    return feats


def detect_direct_wf_motif(seq: str) -> str:
    """Scan a member sequence directly for canonical WF-finger variants (WxF, WF, WxY, WY, WxL)."""
    # Metazoans typically carry W[PA]F; plants/fungi/protists carry WF or WY directly
    for pat in (
        r"W[PASTG][FY]N",
        r"W[PASTG][FY]",
        r"[PSAKH]W[FY][GSNTDK]",
        r"W[FY]",
        r"W[PASTG][LIVM]",
    ):
        matches = [m for m in re.finditer(pat, seq) if 50 <= m.start() + 1 <= max(165, len(seq) - 25)]
        if matches:
            m = matches[0]
            s = m.start() + 1
            e = m.end()
            return format_window(seq, s, e)
    return "none"


def map_via_pairwise(
    anchor_seq: str, target_seq: str, anchor_positions: dict[str, int]
) -> dict[str, tuple[str, int]]:
    """Map anchor 1-based positions onto target sequence via BioPython PairwiseAligner."""
    aligner = PairwiseAligner(scoring="blastp")
    aligner.mode = "global"
    aln = aligner.align(anchor_seq, target_seq)[0]
    a_blocks, t_blocks = aln.aligned
    a_to_t: dict[int, int] = {}
    for (a0, a1), (t0, t1) in zip(a_blocks, t_blocks):
        for offset in range(a1 - a0):
            a_to_t[a0 + offset + 1] = t0 + offset + 1
    out: dict[str, tuple[str, int]] = {}
    for key, apos in anchor_positions.items():
        tpos = a_to_t.get(apos, 0)
        tres = target_seq[tpos - 1] if tpos else "-"
        out[key] = (tres, tpos)
    return out


def main() -> None:
    root = Path(__file__).resolve().parents[4]
    fam_dir = root / "interpro" / "panther" / FAMILY_ID
    out_dir = fam_dir / f"{FAMILY_ID}-bioinformatics"
    out_dir.mkdir(parents=True, exist_ok=True)

    seq_cache = root / ".cache" / "uniprot_seq"

    # Load and verify all 7 committed in-repo UniProt records first
    committed_records: dict[str, dict[str, object]] = {}
    for acc, rel_path in COMMITTED_UNIPROT_PATHS.items():
        p = root / rel_path
        parsed = parse_uniprot_txt(p.read_text())
        committed_records[acc] = parsed

    anchor_seq = str(committed_records[ANCHOR_ACC]["seq"])
    anchor_sv = int(committed_records[ANCHOR_ACC]["sv"])
    anchor_feats = find_anchor_features(anchor_seq)

    rel = PantherRelease(root / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree(FAMILY_ID)
    assert tree is not None
    msa = rel.alignment(FAMILY_ID)
    full_seqs = rel.sequences(FAMILY_ID)

    # Check S. cerevisiae / budding yeast presence in PANTHER 19.0
    yeast_Check = [
        lid for lid in full_seqs if lid.startswith(("YEAST|", "ASHGO|", "CANGA|", "KLULA|"))
    ]
    budding_files = sorted((root / ".cache" / "panther").glob("*budding_yeast*"))
    budding_hits = 0
    for bf in budding_files:
        if bf.is_file():
            for line in bf.read_text(errors="ignore").splitlines():
                if FAMILY_ID in line:
                    budding_hits += 1

    anchor_an = rel.locate_accession(ANCHOR_ACC)[0][1]
    anchor_emb = embed_row(msa[anchor_an], full_seqs[tree.nodes[anchor_an].long_id])
    assert anchor_emb is not None
    pos_to_col = {pos: col for col, (pos, _) in enumerate(anchor_emb) if pos}
    msa_feat_cols = {k: pos_to_col[p] for k, p in anchor_feats.items() if p in pos_to_col}

    def leaves_under(an_id: str) -> set[str]:
        node = tree.nodes[an_id]
        if node.event == "LEAF":
            return {an_id}
        acc_set: set[str] = set()
        for ch in node.children:
            acc_set |= leaves_under(ch)
        return acc_set

    all_leaves = leaves_under(tree.root)
    unikont_leaves = leaves_under(rel.locate_node("PTN000999009")[1])
    bikont_leaves = leaves_under(rel.locate_node("PTN007609020")[1])
    opistho_leaves = leaves_under(rel.locate_node("PTN000329036")[1])
    ecdyso_leaves = leaves_under(rel.locate_node("PTN000329063")[1])
    sf1_leaves = leaves_under(rel.locate_node("PTN004412749")[1])
    sf2_leaves = leaves_under(rel.locate_node("PTN007609056")[1])

    # Bilateria / Metazoa check
    metazoa_leaves = set()
    fungi_leaves = set()
    for an_id in opistho_leaves:
        lid = tree.nodes[an_id].long_id or ""
        sp = lid.split("|")[0]
        if sp in {
            "CANAL", "YARLI", "EMENI", "ASPFU", "NEUCR", "SCLS1", "PHANO",
            "SCHPO", "SCHJY", "CRYNJ", "USTMA", "PUCGT", "BATDJ"
        }:
            fungi_leaves.add(an_id)
        else:
            metazoa_leaves.add(an_id)
    amoebozoa_leaves = unikont_leaves - opistho_leaves

    def classify_clade(an_id: str | None) -> str:
        if not an_id:
            return "non_tree_member"
        if an_id in ecdyso_leaves:
            return "Metazoa_Ecdysozoa_PTN000329063"
        if an_id in metazoa_leaves:
            return "Metazoa_non_Ecdysozoa"
        if an_id in fungi_leaves:
            return "Fungi_Holomycota"
        if an_id in amoebozoa_leaves:
            return "Amoebozoa_Dictyostelia"
        if an_id in sf1_leaves:
            return "Viridiplantae_Solanaceae_SF1"
        if an_id in sf2_leaves:
            return "Viridiplantae_Brassica_SF2"
        if an_id in bikont_leaves:
            lid = tree.nodes[an_id].long_id or ""
            sp = lid.split("|")[0]
            if sp in {"TRIV3", "PARTE", "THAPS", "PHYRM"}:
                return "Protista_SAR_Excavata"
            return "Viridiplantae_SF0"
        return "other"

    indexed_members: dict[str, str] = {}
    members_tsv = root / ".cache" / "panther" / "panther-members-19.0.tsv"
    with members_tsv.open() as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and (
                parts[1] == FAMILY_ID or parts[1].startswith(f"{FAMILY_ID}:")
            ):
                indexed_members[parts[0]] = parts[1]

    swissprot_entries: dict[str, dict[str, str]] = {}
    with (fam_dir / f"{FAMILY_ID}-entries.csv").open() as fh:
        for row in csv.DictReader(fh):
            swissprot_entries[row["id"]] = row

    # Collect all 106 tree leaves + any non-tree indexed members
    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    for an_id in sorted(all_leaves, key=lambda x: int(x[2:])):
        node = tree.nodes[an_id]
        lid = node.long_id or ""
        sp_code = lid.split("|")[0]
        acc_m = re.search(r"UniProtKB=([A-Z0-9]+)", lid)
        acc = acc_m.group(1) if acc_m else lid
        seen_accs.add(acc)
        panther_seq = full_seqs[lid]

        # Prefer committed UniProt flat file sequence if available, else cached live seq, else PANTHER 19.0 seq
        seq_source = "PANTHER19.0"
        sv_str = "-"
        if acc in committed_records:
            seq = str(committed_records[acc]["seq"])
            sv_str = str(committed_records[acc]["sv"])
            seq_source = "committed_uniprot"
        elif (seq_cache / f"{acc}.seq").exists():
            seq = (seq_cache / f"{acc}.seq").read_text().strip()
            sv_path = seq_cache / f"{acc}.sv"
            sv_str = sv_path.read_text().strip() if sv_path.exists() else "-"
            seq_source = "cached_uniprot"
        else:
            seq = panther_seq

        emb = embed_row(msa[an_id], panther_seq)
        msa_mapped: dict[str, str] = {}
        for k, col in msa_feat_cols.items():
            if emb is not None and col < len(emb):
                p_pos, _ = emb[col]
                msa_mapped[k] = f"{panther_seq[p_pos - 1]}{p_pos}" if p_pos else "-"
            else:
                msa_mapped[k] = "?"

        pw = map_via_pairwise(anchor_seq, seq, anchor_feats)
        wf_direct = detect_direct_wf_motif(seq)

        # Classify conservation of WF finger (aromatic W/F/Y at first and aromatic F/Y/W at last position)
        wf_w_aa, wf_w_pos = pw["wf_w110"]
        wf_f_aa, wf_f_pos = pw["wf_f112"]
        has_wf = (wf_direct != "none") or (wf_w_aa in "WFY" and wf_f_aa in "FYW")

        # Classify alpha-C hydrophobic triad (at least 2 of 3 hydrophobic LIVMFYWA)
        ac1_aa, ac1_pos = pw["ac_i152"]
        ac2_aa, ac2_pos = pw["ac_i153"]
        ac3_aa, ac3_pos = pw["ac_v156"]
        ac_hydro_count = sum(1 for aa in (ac1_aa, ac2_aa, ac3_aa) if aa in "LIVMFYWA")

        # Note sequence model flags
        model_flag = "intact"
        if len(seq) < 165:
            model_flag = "truncated_short"
        elif len(seq) > 265:
            model_flag = "extended_long"
        elif sp_code == "CAEBR" and not seq.startswith("M"):
            model_flag = "N_truncated_no_Met"

        rows_out.append(
            {
                "accession": acc,
                "species_code": sp_code,
                "in_swissprot": acc in swissprot_entries,
                "in_panther_index": acc in indexed_members,
                "an_id": an_id,
                "ptn_id": tree.ptn_of.get(an_id, "-"),
                "subfamily": tree.subfamily_of.get(an_id) or "PTHR13292:SF0",
                "clade": classify_clade(an_id),
                "length": len(seq),
                "panther_length": len(panther_seq),
                "sv": sv_str,
                "seq_source": seq_source,
                "polar_h31_msa": msa_mapped.get("polar_h31", "-"),
                "polar_d54_msa": msa_mapped.get("polar_d54", "-"),
                "wf_w110_msa": msa_mapped.get("wf_w110", "-"),
                "wf_f112_msa": msa_mapped.get("wf_f112", "-"),
                "ac_i152_msa": msa_mapped.get("ac_i152", "-"),
                "ac_i153_msa": msa_mapped.get("ac_i153", "-"),
                "ac_v156_msa": msa_mapped.get("ac_v156", "-"),
                "polar_h31_pw": f"{pw['polar_h31'][0]}{pw['polar_h31'][1]}",
                "polar_d54_pw": f"{pw['polar_d54'][0]}{pw['polar_d54'][1]}",
                "wf_direct_window": wf_direct,
                "ac_triad_pw": f"{ac1_aa}{ac1_pos}/{ac2_aa}{ac2_pos}/{ac3_aa}{ac3_pos}",
                "has_wf_finger": has_wf,
                "ac_hydrophobic_count": ac_hydro_count,
                "model_flag": model_flag,
            }
        )

    # Also append any reviewed Swiss-Prot entries from PTHR13292-entries.csv not among the 106 PANTHER 19.0 tree leaves
    extra_swissprot = sorted(set(swissprot_entries) - seen_accs)
    for acc in extra_swissprot:
        sp_row = swissprot_entries[acc]
        sq = (seq_cache / f"{acc}.seq").read_text().strip()
        sv_path = seq_cache / f"{acc}.sv"
        sv_str = sv_path.read_text().strip() if sv_path.exists() else "-"
        pw = map_via_pairwise(anchor_seq, sq, anchor_feats)
        wf_direct = detect_direct_wf_motif(sq)
        wf_w_aa, _ = pw["wf_w110"]
        wf_f_aa, _ = pw["wf_f112"]
        has_wf = (wf_direct != "none") or (wf_w_aa in "WFY" and wf_f_aa in "FYW")
        ac1_aa, ac1_pos = pw["ac_i152"]
        ac2_aa, ac2_pos = pw["ac_i153"]
        ac3_aa, ac3_pos = pw["ac_v156"]
        ac_hydro_count = sum(1 for aa in (ac1_aa, ac2_aa, ac3_aa) if aa in "LIVMFYWA")
        rows_out.append(
            {
                "accession": acc,
                "species_code": f"TAX{sp_row['source_tax_id']}",
                "in_swissprot": True,
                "in_panther_index": acc in indexed_members,
                "an_id": "non_tree_swissprot",
                "ptn_id": "-",
                "subfamily": sp_row["subfamily"],
                "clade": "Metazoa_non_Ecdysozoa",
                "length": len(sq),
                "panther_length": 0,
                "sv": sv_str,
                "seq_source": "cached_uniprot",
                "polar_h31_msa": "-",
                "polar_d54_msa": "-",
                "wf_w110_msa": "-",
                "wf_f112_msa": "-",
                "ac_i152_msa": "-",
                "ac_i153_msa": "-",
                "ac_v156_msa": "-",
                "polar_h31_pw": f"{pw['polar_h31'][0]}{pw['polar_h31'][1]}",
                "polar_d54_pw": f"{pw['polar_d54'][0]}{pw['polar_d54'][1]}",
                "wf_direct_window": wf_direct,
                "ac_triad_pw": f"{ac1_aa}{ac1_pos}/{ac2_aa}{ac2_pos}/{ac3_aa}{ac3_pos}",
                "has_wf_finger": has_wf,
                "ac_hydrophobic_count": ac_hydro_count,
                "model_flag": "intact",
            }
        )

    # Also check any indexed members in panther-members-19.0.tsv not among the 106 tree leaves
    non_tree_indexed = sorted(set(indexed_members) - seen_accs)

    tsv_path = out_dir / "member_architectures.tsv"
    fieldnames = list(rows_out[0].keys())
    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Print comprehensive verified summary for RESULTS.md and review files
    tree_rows = [r for r in rows_out if r["an_id"] != "non_tree_swissprot"]
    print(f"=== {FAMILY_ID} SURVEY SUMMARY ===")
    print(f"Tree leaves: {len(tree_rows)} across {len({r['species_code'] for r in tree_rows})} species")
    print(f"Extra non-tree Swiss-Prot entries in PTHR13292-entries.csv: {extra_swissprot}")
    print("Subfamily leaf counts (tree):", Counter(r["subfamily"] for r in tree_rows))
    print("Clade leaf counts (tree):", Counter(r["clade"] for r in tree_rows))
    print("WF finger conserved (tree):", sum(1 for r in tree_rows if r["has_wf_finger"]), "/", len(tree_rows))
    print(
        "Alpha-C hydrophobic >=2/3 (tree):",
        sum(1 for r in tree_rows if int(r["ac_hydrophobic_count"]) >= 2),
        "/",
        len(tree_rows),
    )
    print("Budding yeast leaves in tree:", yeast_Check, "| budding_yeast file hits:", budding_hits)
    print("Non-tree indexed members:", non_tree_indexed)

    print("\n=== VERIFIED WINDOWS & POSITIONS ON 7 IN-REPO + KEY ORTHOLOGS ===")
    key_accs = [
        "Q9BSB4", "Q9D8Z6", "Q6AY69", "Q2HJE0", "A4IH75", "Q6DE58", "Q3B736",
        "Q9VWQ1", "Q95XH2", "O13978", "F4K265", "Q54J54", "A0A1D8PFB7"
    ]
    by_acc = {str(r["accession"]): r for r in rows_out}
    for acc in key_accs:
        if acc in committed_records:
            sq = str(committed_records[acc]["seq"])
            sv = committed_records[acc]["sv"]
        else:
            sq = (seq_cache / f"{acc}.seq").read_text().strip()
            sv = (seq_cache / f"{acc}.sv").read_text().strip()
        r = by_acc[acc]
        pw = map_via_pairwise(anchor_seq, sq, anchor_feats)
        # Print exact verified 9-aa windows around H31, D54, WF finger, alpha-C patch, and C-terminus
        h_pos = pw["polar_h31"][1]
        d_pos = pw["polar_d54"][1]
        w_pos = pw["wf_w110"][1]
        f_pos = pw["wf_f112"][1]
        i1_pos = pw["ac_i152"][1]
        v_pos = pw["ac_v156"][1]
        h_win = format_window(sq, max(1, h_pos - 3), min(len(sq), h_pos + 3)) if h_pos else "none"
        d_win = format_window(sq, max(1, d_pos - 2), min(len(sq), d_pos + 3)) if d_pos else "none"
        wf_win = (
            format_window(sq, max(1, w_pos - 3), min(len(sq), max(w_pos, f_pos) + 3))
            if w_pos
            else r["wf_direct_window"]
        )
        ac_win = (
            format_window(sq, max(1, i1_pos - 2), min(len(sq), max(i1_pos, v_pos) + 2))
            if i1_pos
            else "none"
        )
        ct_win = format_window(sq, max(1, len(sq) - 21), len(sq))
        print(
            f"{acc} ({r['species_code']}, len={len(sq)}, SV={sv}, SF={r['subfamily']}):\n"
            f"  MSA: H31->{r['polar_h31_msa']}, D54->{r['polar_d54_msa']}, "
            f"W110->{r['wf_w110_msa']}, F112->{r['wf_f112_msa']}, "
            f"I152/I153/V156->{r['ac_i152_msa']}/{r['ac_i153_msa']}/{r['ac_v156_msa']}\n"
            f"  PW : H31->{pw['polar_h31'][0]}{h_pos} ({h_win}), "
            f"D54->{pw['polar_d54'][0]}{d_pos} ({d_win}), "
            f"WF->{r['wf_direct_window']} (aln {wf_win}), "
            f"alphaC->{r['ac_triad_pw']} ({ac_win})\n"
            f"  C-term22: {ct_win}"
        )

    print("\n=== VERIFIED UNIPROT FT SECONDARY STRUCTURE & ISOFORMS ===")
    for acc in COMMITTED_UNIPROT_PATHS:
        var_seqs = [ln for ln in committed_records[acc]["ft_lines"] if "VAR_SEQ" in ln]
        print(f"--- {acc} VAR_SEQ count: {len(var_seqs)} ---")
    for acc in ("Q9BSB4", "O13978", "F4K265"):
        print(f"--- {acc} FT ---")
        for ln in committed_records[acc]["ft_lines"]:
            print(" ", ln)

    # Verify F4K265-2 splice isoform arithmetic directly from F4K265 FT VAR_SEQ & sequence
    f4_txt = (root / COMMITTED_UNIPROT_PATHS["F4K265"]).read_text()
    f4_seq = str(committed_records["F4K265"]["seq"])
    vs_m = re.search(
        r"FT   VAR_SEQ\s+139\.\.157\nFT\s+/note=\"([A-Z]+)\s*->\s*([A-Z]+)",
        f4_txt,
    )
    assert vs_m is not None, "Could not parse F4K265 VAR_SEQ 139..157"
    orig_139_157, iso2_sub = vs_m.group(1), vs_m.group(2)
    assert f4_seq[138:157] == orig_139_157
    assert len(iso2_sub) == 157 - 139 + 1 == 19
    iso2_seq = f4_seq[:138] + iso2_sub
    print("\n--- F4K265 isoform verification ---")
    print("F4K265-1 canonical len:", len(f4_seq))
    print("F4K265-1 139..157:", format_window(f4_seq, 139, 157))
    print("F4K265-1 158..215:", format_window(f4_seq, 158, 215))
    print("F4K265-2 derived len:", len(iso2_seq), "| tail:", format_window(iso2_seq, 135, len(iso2_seq)))

    # Print S. pombe O13978 residues (alpha-A F29/H30, WF finger 93..96, 108..115, alpha-C 119..137)
    sp_seq = str(committed_records["O13978"]["seq"])
    print("\n--- O13978 S. pombe residue verification ---")
    print("O13978 alpha-A 16..33:", format_window(sp_seq, 16, 33))
    print("O13978 WF loop 90..100:", format_window(sp_seq, 90, 100))
    print("O13978 108..115:", format_window(sp_seq, 108, 115),
          f"(pos110={sp_seq[109]}110, pos111={sp_seq[110]}111, pos112={sp_seq[111]}112)")
    print("O13978 alpha-C 119..137:", format_window(sp_seq, 119, 137))
    print("O13978 alpha-C patch 128..136:", format_window(sp_seq, 128, 136))

    # Inspect PRIPA A0A2A6CC15 and CAPAN A0A2G3ABD0 windows around WF column
    for lid, pseq in full_seqs.items():
        if "A0A2A6CC15" in lid or "A0A2G3ABD0" in lid or "Q54J54" in lid:
            print(f"--- {lid} (len={len(pseq)}) ---")
            print("  1..65:", format_window(pseq, 1, min(65, len(pseq))))
            if len(pseq) >= 125:
                print("  85..125:", format_window(pseq, 85, 125))

    print("\n=== SEQUENCE MODEL OUTLIERS & SF1 / SF2 LEAVES ===")
    for r in rows_out:
        if r["model_flag"] != "intact" or r["subfamily"] != "PTHR13292:SF0" or not r["has_wf_finger"]:
            print(
                f"  {r['accession']} | {r['species_code']} | {r['subfamily']} | {r['clade']} | "
                f"len={r['length']} | flag={r['model_flag']} | wf={r['wf_direct_window']} "
                f"(msa {r['wf_w110_msa']}/{r['wf_f112_msa']}) | ac={r['ac_triad_pw']}"
            )


if __name__ == "__main__":
    main()
