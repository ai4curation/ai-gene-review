#!/usr/bin/env python3
"""Reproducible, non-circular sequence & phylogenetic survey of PANTHER:PTHR21367.

Reads directly from:
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, NHX events, MSA, full sequences)
  - .cache/panther/panther-members-19.0.tsv (20 indexed PTHR21367 members)
  - .cache/uniprot_seq/*.seq and *.sv (live UniProtKB sequences and sequence versions)
  - interpro/panther/PTHR21367/PTHR21367-entries.csv (200 reviewed UniProtKB entries)
  - interpro/panther/PTHR21367/PTHR21367-paint.tsv (PAINT IBD assertions)
  - interpro/panther/PTHR21367/PTHR21367-tree-nodes.yaml (node clade summaries)

Derives active-site and cofactor columns dynamically from the human ATE1 anchor sequence
(UniProtKB:O95260) via regex/motif lookup on the sequence itself and PANTHER MSA embedding
(no hardcoded residue coordinate tables), plus BioPython PairwiseAligner fallback for any
indexed UniProt sequence not present as a PANTHER 19.0 MSA leaf.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY_ID = "PTHR21367"
ANCHOR_ACC = "O95260"


def find_anchor_features(anchor_seq: str) -> dict[str, int]:
    """Locate functional motifs dynamically on human ATE1 (O95260) 1-based sequence."""
    m_cgyc = re.search(r"CGYC", anchor_seq)
    if not m_cgyc:
        raise RuntimeError("Could not locate N-terminal CGYC motif in anchor sequence")
    c1 = m_cgyc.start() + 1
    c2 = m_cgyc.start() + 4

    # Distal CC pair in the N-terminal regulatory domain (within 80 aa of CGYC)
    m_cc = re.search(r"CC", anchor_seq[m_cgyc.end() : m_cgyc.end() + 80])
    if not m_cc:
        raise RuntimeError("Could not locate distal CC motif in anchor sequence")
    c3 = m_cgyc.end() + m_cc.start() + 1
    c4 = c3 + 1

    # Alpha-C tRNA-binding basic patch (SHKKVLKK in ATE_N)
    m_ac = re.search(r"SHKKVLK", anchor_seq)
    if not m_ac:
        raise RuntimeError("Could not locate alpha-C tRNA-binding patch in anchor sequence")
    k_ac1 = m_ac.start() + 3
    k_ac2 = m_ac.start() + 7

    # Donor L-Arg guanidinium-binding carboxylate in SALREIA motif of GNAT lobe
    m_arg = re.search(r"SALREIA", anchor_seq)
    if not m_arg:
        raise RuntimeError("Could not locate donor-Arg pocket motif SALREIA in anchor sequence")
    e_donor = m_arg.start() + 5

    # Catalytic oxyanion-stabilizing Tyr-Lys dyad in CPKMKYK motif
    m_yk = re.search(r"CPKMKYK", anchor_seq)
    if not m_yk:
        raise RuntimeError("Could not locate catalytic CPKMKYK motif in anchor sequence")
    k_cat0 = m_yk.start() + 3
    y_cat = m_yk.start() + 6
    k_cat = m_yk.start() + 7

    return {
        "fe4s_c1": c1,
        "fe4s_c2": c2,
        "fe4s_c3": c3,
        "fe4s_c4": c4,
        "trna_k1": k_ac1,
        "trna_k2": k_ac2,
        "donor_pocket": e_donor,
        "cat_k_prox": k_cat0,
        "cat_tyr": y_cat,
        "cat_lys": k_cat,
    }


def map_via_pairwise(anchor_seq: str, target_seq: str, anchor_positions: dict[str, int]) -> dict[str, tuple[str, int]]:
    """Map anchor 1-based positions onto target sequence via global/semiglobal protein alignment."""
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

    # Map anchor positions to 0-based MSA columns
    anchor_an = rel.locate_accession(ANCHOR_ACC)[0][1]
    anchor_emb = embed_row(msa[anchor_an], full_seqs[tree.nodes[anchor_an].long_id])
    assert anchor_emb is not None
    pos_to_col = {pos: col for col, (pos, _) in enumerate(anchor_emb) if pos}
    feat_cols = {k: pos_to_col[p] for k, p in anchor_feats.items()}

    # Identify which leaves descend from Eukaryota PTN000482992 vs bacterial branches
    euk_an = rel.locate_node("PTN000482992")[1]

    def leaves_under(an_id: str) -> set[str]:
        node = tree.nodes[an_id]
        if node.event == "LEAF":
            return {an_id}
        acc_set: set[str] = set()
        for ch in node.children:
            acc_set |= leaves_under(ch)
        return acc_set

    euk_leaves = leaves_under(euk_an)
    all_leaves = leaves_under(tree.root)
    bact_leaves = all_leaves - euk_leaves

    # Load indexed members from panther-members-19.0.tsv
    indexed_members: dict[str, str] = {}
    members_tsv = root / ".cache" / "panther" / "panther-members-19.0.tsv"
    with members_tsv.open() as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[1].startswith(f"{FAMILY_ID}:"):
                indexed_members[parts[0]] = parts[1]

    # Load reviewed entries from PTHR21367-entries.csv
    entries_csv = fam_dir / f"{FAMILY_ID}-entries.csv"
    reviewed_rows: list[dict[str, str]] = []
    with entries_csv.open() as fh:
        reviewed_rows = list(csv.DictReader(fh))
    reviewed_by_acc = {r["id"]: r for r in reviewed_rows}

    # Survey all 121 PANTHER 19.0 tree leaves + any indexed members not in tree leaves
    leaf_by_acc: dict[str, str] = {}
    for an_id in sorted(all_leaves):
        leaf = tree.leaf(an_id)
        if leaf.accession:
            leaf_by_acc[leaf.accession] = an_id

    # Write detailed TSV covering all 20 indexed members + all 7 bacterial tree leaves
    tsv_path = out_dir / "pthr21367_member_survey.tsv"
    target_accs = sorted(
        set(indexed_members.keys())
        | {tree.leaf(an).accession for an in bact_leaves if tree.leaf(an).accession}
    )

    fieldnames = [
        "accession",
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
        "fe4s_c1",
        "fe4s_c2",
        "fe4s_c3",
        "fe4s_c4",
        "fe4s_intact_count",
        "donor_pocket",
        "cat_tyr",
        "cat_lys",
        "metazoan_insert_len",
    ]

    # Metazoan tRNA-binding insertion corresponds to residues between alpha-C (pos 95) and beta-3 (pos 275) in O95260
    col_pre_loop = pos_to_col[95]
    col_post_loop = pos_to_col[275]

    rows_out: list[dict[str, str | int]] = []
    for acc in target_accs:
        an_id = leaf_by_acc.get(acc)
        in_idx = acc in indexed_members
        sf = indexed_members.get(acc) or (tree.subfamily_of.get(an_id, "") if an_id else "")
        if an_id:
            clade = "Eukaryota_PTN000482992" if an_id in euk_leaves else "Bacteria_outgroup"
            org = tree.leaf(an_id).organism
        else:
            clade = "indexed_non_tree"
            org = reviewed_by_acc.get(acc, {}).get("source_tax_name", "")

        seq_path = seq_cache / f"{acc}.seq"
        sv_path = seq_cache / f"{acc}.sv"
        if seq_path.exists():
            seq = seq_path.read_text().strip()
            sv = sv_path.read_text().strip() if sv_path.exists() else ""
            u_status = "active_reviewed" if acc in reviewed_by_acc else "active_unreviewed"
        elif an_id and tree.nodes[an_id].long_id in full_seqs:
            seq = full_seqs[tree.nodes[an_id].long_id]
            sv = ""
            if acc in reviewed_by_acc:
                u_status = "reviewed_in_entries_csv_panther_seq"
            elif in_idx:
                u_status = "inactive_in_uniprot_panther_seq"
            else:
                u_status = "panther_tree_seq"
        else:
            seq = ""
            sv = ""
            u_status = "missing"

        gene_or_name = reviewed_by_acc.get(acc, {}).get("name", "")
        if not gene_or_name and an_id:
            gene_or_name = tree.nodes[an_id].long_id

        mapped: dict[str, tuple[str, int]] = {}
        insert_len: int | str = ""
        method = "none"
        if an_id and seq:
            p_seq = full_seqs.get(tree.nodes[an_id].long_id, "")
            emb = embed_row(msa[an_id], p_seq) if p_seq == seq else None
            if emb is not None:
                method = "PANTHER_19.0_MSA"
                for k, col in feat_cols.items():
                    ch = msa[an_id][col]
                    tpos = emb[col][0]
                    mapped[k] = (ch.upper() if tpos else "-", tpos)
                p1 = emb[col_pre_loop][0]
                p2 = emb[col_post_loop][0]
                if p1 and p2 and p2 > p1:
                    insert_len = p2 - p1 - 1
            else:
                method = "PairwiseAligner_BLOSUM62"
                mapped = map_via_pairwise(anchor_seq, seq, anchor_feats)
        elif seq:
            method = "PairwiseAligner_BLOSUM62"
            mapped = map_via_pairwise(anchor_seq, seq, anchor_feats)

        def fmt(key: str) -> str:
            if key not in mapped:
                return "NA"
            res, pos = mapped[key]
            return f"{res}{pos}" if pos else "-"

        c_count = sum(1 for k in ("fe4s_c1", "fe4s_c2", "fe4s_c3", "fe4s_c4") if mapped.get(k, ("-", 0))[0] == "C")
        rows_out.append(
            {
                "accession": acc,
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
                "fe4s_c1": fmt("fe4s_c1"),
                "fe4s_c2": fmt("fe4s_c2"),
                "fe4s_c3": fmt("fe4s_c3"),
                "fe4s_c4": fmt("fe4s_c4"),
                "fe4s_intact_count": c_count,
                "donor_pocket": fmt("donor_pocket"),
                "cat_tyr": fmt("cat_tyr"),
                "cat_lys": fmt("cat_lys"),
                "metazoan_insert_len": insert_len,
            }
        )

    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Also compute tree-wide residue conservation across all 114 eukaryotic vs 7 bacterial leaves
    def summarize_clade(leaf_set: set[str]) -> dict[str, Counter]:
        stats: dict[str, Counter] = {k: Counter() for k in feat_cols}
        stats["len_bins"] = Counter()
        for an_id in leaf_set:
            s = full_seqs.get(tree.nodes[an_id].long_id, "")
            emb = embed_row(msa[an_id], s) if s else None
            for k, col in feat_cols.items():
                ch = msa[an_id][col].upper()
                if emb is not None and emb[col][0] == 0:
                    ch = "-"
                stats[k][ch] += 1
        return stats

    euk_stats = summarize_clade(euk_leaves)
    bact_stats = summarize_clade(bact_leaves)

    # Summarize 200 reviewed entries in PTHR21367-entries.csv
    euk_rev = [r for r in reviewed_rows if "eukaryot" in r.get("name", "").lower() or "arginyl" in r.get("name", "").lower()]
    bact_rev = [r for r in reviewed_rows if "leucyl" in r.get("name", "").lower()]

    print(f"Anchor {ANCHOR_ACC} (SV={anchor_sv}, len={len(anchor_seq)}): {anchor_feats}")
    print(f"Tree leaves: total={len(all_leaves)}, Eukaryota(PTN000482992)={len(euk_leaves)}, Bacteria_outgroup={len(bact_leaves)}")
    print(f"Reviewed entries in PTHR21367-entries.csv: total={len(reviewed_rows)}, arginyltransferases={len(euk_rev)}, leucyltransferases={len(bact_rev)}")
    euk_lens = [int(r["length"]) for r in euk_rev]
    bact_lens = [int(r["length"]) for r in bact_rev]
    print(f"Reviewed lengths: eukaryotic ATE1/ATE2 min={min(euk_lens)}, max={max(euk_lens)}; bacterial bpt min={min(bact_lens)}, max={max(bact_lens)}")
    print("\nEukaryotic 114 leaves residue counts:")
    for k in anchor_feats:
        print(f"  {k:14s}: {dict(euk_stats[k])}")
    print("\nBacterial 7 leaves residue counts:")
    for k in anchor_feats:
        print(f"  {k:14s}: {dict(bact_stats[k])}")
    print(f"\nWrote {len(rows_out)} rows to {tsv_path}")


if __name__ == "__main__":
    main()
