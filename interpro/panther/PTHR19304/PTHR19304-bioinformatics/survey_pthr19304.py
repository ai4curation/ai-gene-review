#!/usr/bin/env python3
"""Reproducible, non-circular sequence and domain architecture survey of PANTHER:PTHR19304.

Reads strictly from sequence, domain, and phylogenetic inputs (zero GO term input):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, NHX events, MSA, full sequences)
  - .cache/panther/panther-members-19.0.tsv (55 indexed PTHR19304 members)
  - .cache/uniprot_seq/*.seq and *.sv (live UniProtKB sequences and sequence versions)
  - interpro/panther/PTHR19304/PTHR19304-entries.csv (23 reviewed Swiss-Prot entries)

Locates functional motifs dynamically on the human ATF2 anchor sequence (UniProtKB:P15336):
  1. N-terminal C2H2 zinc finger (Cys27, Cys32, His45, His49; IPR013087 / PS50157)
  2. Proline-directed MAPK Thr-Pro-Thr-Pro activation switch (Thr69, Thr71)
  3. C-terminal bZIP CRE-contacting basic motif (Asn362, Ala365, Ala366, Cys369, Arg370; N-x7-R/K)
  4. C-terminal heptad leucine-zipper d-positions (Leu380, Leu387, Leu394, Leu401, Leu408)
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY_ID = "PTHR19304"
ANCHOR_ACC = "P15336"


def find_anchor_features(anchor_seq: str) -> dict[str, int]:
    """Locate conserved structural/regulatory residues dynamically on human ATF2 (P15336)."""
    m_znf = re.search(r"C.{4}C.{12}H.{3}H", anchor_seq[:100])
    if not m_znf:
        raise RuntimeError("Could not locate N-terminal C2H2 zinc finger in P15336")
    znf_c1 = m_znf.start() + 1
    znf_c2 = m_znf.start() + 6
    znf_h1 = m_znf.start() + 19
    znf_h2 = m_znf.start() + 23

    m_tptp = re.search(r"DQTPTPT", anchor_seq[:120])
    if not m_tptp:
        raise RuntimeError("Could not locate MAPK DQTPTPT phospho-motif in P15336")
    mapk_t1 = m_tptp.start() + 3
    mapk_t2 = m_tptp.start() + 5

    m_bzip = re.search(r"ERNRAAASRCR", anchor_seq)
    if not m_bzip:
        raise RuntimeError("Could not locate C-terminal bZIP basic motif in P15336")
    bzip_n = m_bzip.start() + 3
    bzip_a1 = m_bzip.start() + 6
    bzip_a2 = m_bzip.start() + 7
    bzip_c = m_bzip.start() + 10
    bzip_r = m_bzip.start() + 11

    lz_l1 = bzip_r + 10
    lz_l2 = bzip_r + 17
    lz_l3 = bzip_r + 24
    lz_l4 = bzip_r + 31
    lz_l5 = bzip_r + 38

    return {
        "znf_c1": znf_c1,
        "znf_c2": znf_c2,
        "znf_h1": znf_h1,
        "znf_h2": znf_h2,
        "mapk_t1": mapk_t1,
        "mapk_t2": mapk_t2,
        "bzip_n": bzip_n,
        "bzip_a1": bzip_a1,
        "bzip_a2": bzip_a2,
        "bzip_c": bzip_c,
        "bzip_r": bzip_r,
        "lz_l1": lz_l1,
        "lz_l2": lz_l2,
        "lz_l3": lz_l3,
        "lz_l4": lz_l4,
        "lz_l5": lz_l5,
    }


def detect_direct_motifs(seq: str) -> dict[str, str]:
    """Scan a member sequence directly for C2H2 ZnF, MAPK TPTP, and C-terminal bZIP motifs."""
    m_znf = re.search(r"C.{2,5}C.{11,13}H.{3,5}H", seq[:150])
    znf_str = f"{m_znf.group(0)}@{m_znf.start() + 1}" if m_znf else "none"

    m_tptp = re.search(r"DQTP[A-Z]PT|TPTP", seq[:180])
    tptp_str = f"{m_tptp.group(0)}@{m_tptp.start() + 1}" if m_tptp else "none"

    # Canonical ATF/CREB bZIP basic motif (ERN... or Diptera ERR.../ERW... followed by coiled-coil)
    bzip_matches = list(re.finditer(r"ER[NRW][A-Z][AST]A[A-Z]{2}[CFYSR][RK]", seq))
    if not bzip_matches:
        bzip_matches = list(re.finditer(r"[NRW][A-Z]{2}[AST]A[A-Z]{2}[CFYS][RK]", seq))
    if bzip_matches:
        mb = bzip_matches[-1]
        # Core 9-aa N-x7-R/K span ends at mb.end() (1-based)
        rk_pos = mb.end()
        n_pos = rk_pos - 8
        core = seq[n_pos - 1 : rk_pos]
        lz_chars = [
            seq[rk_pos + 10 + 7 * k - 1] if (rk_pos + 10 + 7 * k) <= len(seq) else "-"
            for k in range(5)
        ]
        bzip_str = f"{core}@{n_pos}"
        lz_str = "".join(lz_chars)
    else:
        bzip_str = "none"
        lz_str = "none"

    return {
        "direct_znf": znf_str,
        "direct_tptp": tptp_str,
        "direct_bzip_basic": bzip_str,
        "direct_lz_heptad": lz_str,
    }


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
    anchor_seq = (seq_cache / f"{ANCHOR_ACC}.seq").read_text().strip()
    anchor_sv = int((seq_cache / f"{ANCHOR_ACC}.sv").read_text().strip())
    anchor_feats = find_anchor_features(anchor_seq)

    rel = PantherRelease(root / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree(FAMILY_ID)
    assert tree is not None
    msa = rel.alignment(FAMILY_ID)
    full_seqs = rel.sequences(FAMILY_ID)

    anchor_an = rel.locate_accession(ANCHOR_ACC)[0][1]
    anchor_emb = embed_row(msa[anchor_an], full_seqs[tree.nodes[anchor_an].long_id])
    assert anchor_emb is not None
    pos_to_col = {pos: col for col, (pos, _) in enumerate(anchor_emb) if pos}
    # Note: znf_c1 (Cys27) and znf_c2 (Cys32) precede the trimmed PANTHER MSA block and are
    # evaluated directly on full-length sequences; positions in the MSA are also projected via MSA.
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
    opistho_leaves = leaves_under(rel.locate_node("PTN000447646")[1])
    eumetazoa_leaves = leaves_under(rel.locate_node("PTN001062067")[1])
    vert_dup_leaves = leaves_under(rel.locate_node("PTN000447650")[1])
    chlre_leaves = all_leaves - opistho_leaves
    fungi_leaves = opistho_leaves - eumetazoa_leaves
    invert_leaves = eumetazoa_leaves - vert_dup_leaves

    def classify_clade(an_id: str | None) -> str:
        if not an_id:
            return "non_tree_member"
        if an_id in vert_dup_leaves:
            return "Vertebrata_PTN000447650"
        if an_id in invert_leaves:
            return "Invertebrate_Eumetazoa_PTN001062067"
        if an_id in fungi_leaves:
            return "Fungi_Opisthokonta"
        if an_id in chlre_leaves:
            return "Chlorophyta_PTN004510482"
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

    entries_csv = fam_dir / f"{FAMILY_ID}-entries.csv"
    with entries_csv.open() as fh:
        reviewed_rows = list(csv.DictReader(fh))
    reviewed_by_acc = {r["id"]: r for r in reviewed_rows}

    leaf_by_acc: dict[str, str] = {}
    for an_id in sorted(all_leaves):
        leaf = tree.leaf(an_id)
        if leaf.accession:
            leaf_by_acc[leaf.accession] = an_id

    target_accs = sorted(set(reviewed_by_acc.keys()) | set(indexed_members.keys()))

    fieldnames = [
        "accession",
        "in_swissprot_entries",
        "in_member_index",
        "subfamily",
        "in_panther_tree",
        "clade",
        "organism",
        "gene_or_name",
        "uniprot_status",
        "seq_version",
        "seq_len",
        "mapping_method",
        "direct_znf",
        "direct_tptp",
        "direct_bzip_basic",
        "direct_lz_heptad",
        "mapk_t1",
        "mapk_t2",
        "bzip_n",
        "bzip_a1",
        "bzip_a2",
        "bzip_c",
        "bzip_r",
        "lz_l1",
        "lz_l2",
        "lz_l3",
        "lz_l4",
        "lz_l5",
    ]

    rows_out: list[dict[str, str | int]] = []
    for acc in target_accs:
        an_id = leaf_by_acc.get(acc)
        in_sp = acc in reviewed_by_acc
        in_idx = acc in indexed_members
        sf = indexed_members.get(acc) or (tree.subfamily_of.get(an_id, "") if an_id else "")
        clade = classify_clade(an_id)
        org = (
            reviewed_by_acc[acc]["source_tax_name"]
            if in_sp
            else (tree.leaf(an_id).organism if an_id else "")
        )
        gene_or_name = (
            reviewed_by_acc[acc]["gene"] or reviewed_by_acc[acc]["name"]
            if in_sp
            else (tree.nodes[an_id].long_id if an_id else acc)
        )

        seq_path = seq_cache / f"{acc}.seq"
        sv_path = seq_cache / f"{acc}.sv"
        if seq_path.exists():
            seq = seq_path.read_text().strip()
            sv = sv_path.read_text().strip() if sv_path.exists() else ""
            u_status = "active_reviewed" if in_sp else "active_unreviewed_or_secondary"
        elif an_id and tree.nodes[an_id].long_id in full_seqs:
            seq = full_seqs[tree.nodes[an_id].long_id]
            sv = ""
            u_status = "inactive_in_uniprot_panther_seq"
        else:
            seq = ""
            sv = ""
            u_status = "missing"

        direct = detect_direct_motifs(seq) if seq else {
            "direct_znf": "NA",
            "direct_tptp": "NA",
            "direct_bzip_basic": "NA",
            "direct_lz_heptad": "NA",
        }

        mapped: dict[str, tuple[str, int]] = {}
        method = "none"
        if an_id and seq:
            p_seq = full_seqs.get(tree.nodes[an_id].long_id, "")
            emb = embed_row(msa[an_id], p_seq) if p_seq == seq else None
            if emb is not None:
                method = "PANTHER_19.0_MSA"
                for k, col in msa_feat_cols.items():
                    ch = msa[an_id][col]
                    tpos = emb[col][0]
                    mapped[k] = (ch.upper() if tpos else "-", tpos)
            else:
                method = "PairwiseAligner_BLASTP"
                mapped = map_via_pairwise(anchor_seq, seq, anchor_feats)
        elif seq:
            method = "PairwiseAligner_BLASTP"
            mapped = map_via_pairwise(anchor_seq, seq, anchor_feats)

        def fmt(key: str) -> str:
            if key not in mapped:
                return "NA"
            res, pos = mapped[key]
            return f"{res}{pos}" if pos else "-"

        rows_out.append(
            {
                "accession": acc,
                "in_swissprot_entries": "yes" if in_sp else "no",
                "in_member_index": "yes" if in_idx else "no",
                "subfamily": sf,
                "in_panther_tree": "yes" if an_id else "no",
                "clade": clade,
                "organism": org,
                "gene_or_name": gene_or_name,
                "uniprot_status": u_status,
                "seq_version": sv,
                "seq_len": len(seq),
                "mapping_method": method,
                "direct_znf": direct["direct_znf"],
                "direct_tptp": direct["direct_tptp"],
                "direct_bzip_basic": direct["direct_bzip_basic"],
                "direct_lz_heptad": direct["direct_lz_heptad"],
                "mapk_t1": fmt("mapk_t1"),
                "mapk_t2": fmt("mapk_t2"),
                "bzip_n": fmt("bzip_n"),
                "bzip_a1": fmt("bzip_a1"),
                "bzip_a2": fmt("bzip_a2"),
                "bzip_c": fmt("bzip_c"),
                "bzip_r": fmt("bzip_r"),
                "lz_l1": fmt("lz_l1"),
                "lz_l2": fmt("lz_l2"),
                "lz_l3": fmt("lz_l3"),
                "lz_l4": fmt("lz_l4"),
                "lz_l5": fmt("lz_l5"),
            }
        )

    tsv_path = out_dir / "member_architectures.tsv"
    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Tree-wide clade conservation summary across all 108 PANTHER 19.0 leaves
    clade_groups = {
        "All_108_leaves": all_leaves,
        "Vertebrata_PTN000447650": vert_dup_leaves,
        "Invertebrate_Eumetazoa": invert_leaves,
        "Fungi": fungi_leaves,
        "Chlorophyta": chlre_leaves,
    }
    print(f"Anchor {ANCHOR_ACC} (SV={anchor_sv}, len={len(anchor_seq)}): {anchor_feats}")
    for cname, lset in clade_groups.items():
        znf_n = 0
        tptp_n = 0
        bzip_nx7r = 0
        bzip_any = 0
        for an_id in lset:
            s = full_seqs[tree.nodes[an_id].long_id]
            dm = detect_direct_motifs(s)
            if dm["direct_znf"] != "none":
                znf_n += 1
            if dm["direct_tptp"] != "none":
                tptp_n += 1
            if dm["direct_bzip_basic"] != "none":
                bzip_any += 1
                if dm["direct_bzip_basic"].startswith("N"):
                    bzip_nx7r += 1
        print(
            f"Clade {cname:26s} (n={len(lset):3d}): "
            f"ZnF={znf_n:3d}, TPTP={tptp_n:3d}, bZIP_Nx7R={bzip_nx7r:3d}, bZIP_incl_Diptera={bzip_any:3d}"
        )

    sp_rows = [r for r in rows_out if r["in_swissprot_entries"] == "yes"]
    sp_bzip = sum(1 for r in sp_rows if str(r["direct_bzip_basic"]).startswith("N"))
    sp_znf = sum(1 for r in sp_rows if r["direct_znf"] != "none")
    sp_tptp = sum(1 for r in sp_rows if r["direct_tptp"] != "none")
    print(
        f"Swiss-Prot reviewed (n={len(sp_rows)}): "
        f"bZIP_Nx7R={sp_bzip}/{len(sp_rows)}, ZnF={sp_znf}/{len(sp_rows)}, TPTP={sp_tptp}/{len(sp_rows)}"
    )

    sf_counts = Counter(tree.subfamily_of.get(an, "unassigned") for an in all_leaves)
    print("Tree leaves by subfamily:", dict(sorted(sf_counts.items())))
    print(f"Wrote {len(rows_out)} rows to {tsv_path}")


if __name__ == "__main__":
    main()
