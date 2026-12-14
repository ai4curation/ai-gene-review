#!/usr/bin/env python3
"""Reproducible non-circular structural and sequence-architecture survey of PANTHER:PTHR13038.

Inputs (strictly non-circular; never reads GOA annotations or curated *-ai-review.yaml):
  - interpro/panther/PTHR13038/PTHR13038-entries.csv (42 reviewed Swiss-Prot members)
  - PANTHER 19.0 tree, full leaf sequences, and multiple sequence alignment via PantherRelease
  - Committed UniProt flatfiles (genes/*/*/*-uniprot.txt) for PTHR13038 members
  - Cached UniProt sequences/versions in .cache/uniprot_seq/

Outputs:
  - interpro/panther/PTHR13038/PTHR13038-bioinformatics/member_architectures.tsv
  - Summary tables and exact 1-based residue windows printed to stdout for RESULTS.md
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import (
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY_ID = "PTHR13038"
ANCHOR_ACC = "Q7Z3C6"

# Cryo-EM / UniProt structural segments on human ATG9A (Q7Z3C6, SV=3, 839 aa;
# PDB:6WQZ / 6WR4 / 7JLO; Guardia et al. 2020 PMID:32610138; Maeda et al. 2020 PMID:33106659).
Q7Z3C6_SEGMENTS: list[tuple[str, int, int, str]] = [
    ("TM1", 62, 84, "MLIGEIFELMQFLFVVAFTTFLV"),
    ("TM2", 129, 154, "NGSLITILVIAGVFWIHRLIKFIYNI"),
    ("Reentrant_H1", 291, 328, "LWIGIANFLLCPLILIWQILYAFFSYAEVLKREPGALG"),
    ("TM3", 372, 397, "LLTLLAKNGAFFAGSILAVLIALTIY"),
    ("TM4", 407, 424, "VLTTVTLLGVTVTVCRSF"),
    ("Reentrant_H2", 471, 492, "YKAVFILEELLSPIVTPLILIF"),
]

# Key functional positions on Q7Z3C6 (1-based) from cryo-EM & mutagenesis studies:
#   Asn265 (lateral branch / yeast Asn495), Lys321-Arg322-Glu323 (lateral pore rim, PMID:33106659),
#   Asp398-Glu399-Asp400 (luminal mouth acidic patch; yeast 640-TVFDPE-645, PMID:33106658),
#   Thr412, Gly415, Thr419 (TM4 pore wall; T419W PMID:33106659; yeast 661-YITILGAIWS-670 PMID:33106658),
#   Arg422 (TM4 vertical/lateral pore junction gate; R422W PMID:32610138),
#   Gly516 (conserved 515-VGDTC-519 ER-to-Golgi export / C-terminal platform motif; PMID:27663665).
KEY_POSITIONS: list[tuple[str, int, str]] = [
    ("Asn265", 265, "N"),
    ("Lys321", 321, "K"),
    ("Arg322", 322, "R"),
    ("Glu323", 323, "E"),
    ("Asp398", 398, "D"),
    ("Glu399", 399, "E"),
    ("Asp400", 400, "D"),
    ("Thr412", 412, "T"),
    ("Gly415", 415, "G"),
    ("Thr419", 419, "T"),
    ("Arg422", 422, "R"),
    ("Gly516", 516, "G"),
]

REPRESENTATIVES: list[tuple[str, str, str, str]] = [
    ("Q7Z3C6", "ATG9A", "Homo sapiens", "PTHR13038:SF13"),
    ("Q68FE2", "Atg9a", "Mus musculus", "PTHR13038:SF13"),
    ("Q674R7", "ATG9B", "Homo sapiens", "PTHR13038:SF14"),
    ("Q6EBV9", "Atg9b", "Mus musculus", "PTHR13038:SF14"),
    ("A0A0B4KF86", "Atg9", "Drosophila melanogaster", "PTHR13038:SF10"),
    ("Q9TXN6", "atg-9", "Caenorhabditis elegans", "PTHR13038:SF10"),
    ("Q12142", "ATG9", "Saccharomyces cerevisiae", "PTHR13038:SF10"),
    ("O74312", "atg9", "Schizosaccharomyces pombe", "PTHR13038:SF10"),
    ("Q54NA3", "atg9", "Dictyostelium discoideum", "PTHR13038:SF10"),
    ("Q8RUS5", "ATG9", "Arabidopsis thaliana", "PTHR13038:SF10"),
    ("I1N9P9", "ATG9", "Glycine max", "PTHR13038:SF18"),
    ("Q10A37", "ATG9B", "Oryza sativa subsp. japonica", "PTHR13038:SF19"),
]

AC_RE = re.compile(r"^AC\s+([A-Z0-9]+);", re.M)
SV_RE = re.compile(r"^DT\s+.*,\s+sequence version\s+(\d+)\.", re.M)
PANTHER_FAM_RE = re.compile(r"^DR\s+PANTHER;\s+PTHR13038;", re.M)


def load_committed_uniprot_metadata(repo_root: Path) -> dict[str, tuple[str, int, str, Path]]:
    """Index committed PTHR13038 *-uniprot.txt files -> (sequence, sequence_version, raw_text, path)."""
    out: dict[str, tuple[str, int, str, Path]] = {}
    for up_path in sorted((repo_root / "genes").glob("*/*/*-uniprot.txt")):
        text = up_path.read_text(encoding="utf-8", errors="replace")
        if not PANTHER_FAM_RE.search(text):
            continue
        ac_match = AC_RE.search(text)
        sv_match = SV_RE.search(text)
        if not ac_match or not sv_match:
            raise ValueError(f"Could not parse AC or sequence version from {up_path}")
        acc = ac_match.group(1)
        sv = int(sv_match.group(1))
        in_sq = False
        seq_chunks: list[str] = []
        for line in text.splitlines():
            if line.startswith("SQ   SEQUENCE"):
                in_sq = True
                continue
            if in_sq:
                if line.startswith("//"):
                    break
                seq_chunks.append(re.sub(r"[^A-Za-z]", "", line))
        seq = "".join(seq_chunks).upper()
        if not seq:
            raise ValueError(f"Empty sequence parsed from {up_path}")
        out[acc] = (seq, sv, text, up_path)
    return out


def get_seq_and_sv(
    acc: str,
    cache_dir: Path,
    committed: dict[str, tuple[str, int, str, Path]],
    panther_full_by_acc: dict[str, str],
) -> tuple[str | None, str]:
    """Return (sequence, sv_str) from committed flatfiles, .cache/uniprot_seq, or PANTHER FASTA."""
    seq: str | None = None
    sv: str = "panther19"
    if acc in committed:
        c_seq, c_sv, _, _ = committed[acc]
        seq = c_seq
        sv = str(c_sv)
    seq_file = cache_dir / f"{acc}.seq"
    sv_file = cache_dir / f"{acc}.sv"
    if seq_file.exists():
        cached_seq = seq_file.read_text(encoding="utf-8").strip()
        if seq is not None and seq != cached_seq:
            raise ValueError(f"Sequence mismatch between committed flatfile and cache for {acc}")
        seq = cached_seq
    if sv_file.exists():
        cached_sv = sv_file.read_text(encoding="utf-8").strip()
        if acc in committed and sv != cached_sv:
            raise ValueError(f"SV mismatch for {acc}: committed={sv}, cache={cached_sv}")
        sv = cached_sv
    if seq is None and acc in panther_full_by_acc:
        seq = panther_full_by_acc[acc]
    return seq, sv


def extract_window(seq: str, center_1based: int, left: int = 2, right: int = 2) -> str:
    """Format a 1-based residue window as start-SEQ-end and assert exact slice length."""
    start = max(1, center_1based - left)
    end = min(len(seq), center_1based + right)
    sub = seq[start - 1 : end]
    assert len(sub) == end - start + 1
    return f"{start}-{sub}-{end}"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    entries_csv = here.parent / f"{FAMILY_ID}-entries.csv"
    seq_cache_dir = repo_root / ".cache" / "uniprot_seq"
    release_db = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"

    committed = load_committed_uniprot_metadata(repo_root)

    sp_entries: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sp_entries[row["id"]] = row

    rel = PantherRelease(release_db)
    ftree = rel.tree(FAMILY_ID)
    assert ftree is not None
    msa_by_an = rel.alignment(FAMILY_ID)
    panther_seqs = rel.sequences(FAMILY_ID)
    panther_full_by_acc: dict[str, str] = {}
    for long_id, fseq in panther_seqs.items():
        m = re.search(r"UniProtKB=([A-Z0-9]+)", long_id)
        if m:
            panther_full_by_acc[m.group(1)] = fseq.upper()

    tree_leaves: dict[str, dict[str, str]] = {}
    acc_to_leaf: dict[str, tuple[str, str, str, dict[str, str]]] = {}
    ptn_to_acc: dict[str, str] = {}
    for an_id, node in sorted(ftree.nodes.items()):
        if node.event != LEAF:
            continue
        ptn_id = ftree.ptn_of[an_id]
        sf = ftree.subfamily_of.get(an_id, "")
        parsed = parse_long_id(node.long_id)
        acc = parsed.accession or ptn_id
        org = parsed.organism or node.taxon or ""
        row_str = msa_by_an[an_id]
        leaf_meta = {
            "sf": sf,
            "organism": org,
            "long_id": node.long_id,
            "gene_symbol": sp_entries.get(acc, {}).get("gene", ""),
        }
        tree_leaves[ptn_id] = leaf_meta
        ptn_to_acc[ptn_id] = acc
        acc_to_leaf[acc] = (ptn_id, an_id, row_str, leaf_meta)

    anchor_ptn, _, anchor_row, _ = acc_to_leaf[ANCHOR_ACC]
    anchor_seq, anchor_sv = get_seq_and_sv(ANCHOR_ACC, seq_cache_dir, committed, panther_full_by_acc)
    assert anchor_seq is not None and anchor_sv == "3"
    assert len(anchor_seq) == 839
    anchor_emb = embed_row(anchor_row, anchor_seq)
    assert anchor_emb is not None

    seg_cols: dict[str, list[int]] = {}
    print("=== Anchor Q7Z3C6 (SV=3, 839 aa) Cryo-EM Structural Segment Windows ===")
    for seg_name, start, end, expected_seq in Q7Z3C6_SEGMENTS:
        obs = anchor_seq[start - 1 : end]
        assert obs == expected_seq, f"{seg_name}: expected {expected_seq}, got {obs}"
        assert len(obs) == end - start + 1
        cols = [
            c
            for pos in range(start, end + 1)
            if (c := column_of_position(anchor_emb, pos)) is not None
        ]
        print(f"  {seg_name}: {start}-{obs}-{end} ({len(obs)} aa; {len(cols)}/{len(obs)} MSA match cols)")
        seg_cols[seg_name] = cols
    vgdtc_obs = anchor_seq[514:519]
    assert vgdtc_obs == "VGDTC"
    print(f"  Cterm_VGDTC: 515-{vgdtc_obs}-519 (5 aa)")

    key_cols: dict[str, int] = {}
    for label, pos, expected_aa in KEY_POSITIONS:
        assert anchor_seq[pos - 1] == expected_aa, f"{label}: {anchor_seq[pos - 1]} != {expected_aa}"
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"{label} at Q7Z3C6 pos {pos} is not in a match column"
        key_cols[label] = col

    out_rows: list[dict[str, str]] = []
    sf_leaf_counts: Counter[str] = Counter()
    intact_144 = 0
    truncated_leaves: list[tuple[str, str, str, int, list[str]]] = []

    for ptn_id in sorted(tree_leaves):
        leaf_meta = tree_leaves[ptn_id]
        acc = ptn_to_acc[ptn_id]
        an_id = ftree.an_of[ptn_id]
        row_str = msa_by_an[an_id]
        ungapped = "".join(ch for ch in row_str if ch != "-").upper()
        full_seq, sv_str = get_seq_and_sv(acc, seq_cache_dir, committed, panther_full_by_acc)
        seq_len = len(full_seq) if full_seq is not None else len(ungapped)
        emb = embed_row(row_str, full_seq) if full_seq is not None else None

        sf = leaf_meta.get("sf", "")
        sf_leaf_counts[sf] += 1
        org = leaf_meta.get("organism", "")
        gene_sym = leaf_meta.get("gene_symbol") or sp_entries.get(acc, {}).get("gene", "")

        missing_segs: list[str] = []
        seg_cov_strs: dict[str, str] = {}
        for seg_name, _, _, _ in Q7Z3C6_SEGMENTS:
            cols = seg_cols[seg_name]
            present = sum(1 for c in cols if row_str[c] != "-")
            frac = present / len(cols)
            seg_cov_strs[seg_name] = f"{present}/{len(cols)}"
            if frac < 0.5:
                missing_segs.append(seg_name)

        all_intact = len(missing_segs) == 0
        if all_intact:
            intact_144 += 1
        else:
            truncated_leaves.append((acc, ptn_id, org, seq_len, missing_segs))

        key_strs: dict[str, str] = {}
        for label, _, _ in KEY_POSITIONS:
            col = key_cols[label]
            aa = row_str[col].upper()
            if aa == "-":
                key_strs[label] = "-"
            elif emb is not None and emb[col][0] > 0:
                key_strs[label] = f"{aa}{emb[col][0]}"
            else:
                key_strs[label] = aa

        ap4_hit = "-"
        if full_seq is not None and sf in ("PTHR13038:SF13", "PTHR13038:SF14"):
            m_ap4 = re.search(r"Y[A-Z]{2}[LIVM]E", full_seq[:200])
            if m_ap4:
                ap4_hit = f"{m_ap4.start() + 1}-{m_ap4.group(0)}-{m_ap4.end()}"

        out_rows.append(
            {
                "set": "panther_tree_leaf",
                "ptn_id": ptn_id,
                "uniprot_id": acc,
                "sequence_version": sv_str,
                "gene_symbol": gene_sym,
                "organism": org,
                "subfamily": sf,
                "in_swissprot_entries": "true" if acc in sp_entries else "false",
                "length_aa": str(seq_len),
                "TM1_cov": seg_cov_strs["TM1"],
                "TM2_cov": seg_cov_strs["TM2"],
                "Reentrant_H1_cov": seg_cov_strs["Reentrant_H1"],
                "TM3_cov": seg_cov_strs["TM3"],
                "TM4_cov": seg_cov_strs["TM4"],
                "Reentrant_H2_cov": seg_cov_strs["Reentrant_H2"],
                "core_6seg_intact": "true" if all_intact else "false",
                "missing_segments": ",".join(missing_segs) if missing_segs else "-",
                "Thr412_eq": key_strs["Thr412"],
                "Gly415_eq": key_strs["Gly415"],
                "Thr419_eq": key_strs["Thr419"],
                "Arg422_eq": key_strs["Arg422"],
                "Gly516_eq": key_strs["Gly516"],
                "vertebrate_ap4_motif": ap4_hit,
            }
        )

    sp_not_in_tree = sorted(set(sp_entries) - set(acc_to_leaf))
    sp_intact_count = 0
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5

    # Fungal template leaves in the 144-leaf tree for projecting non-tree fungal Swiss-Prot strains
    fungal_templates = [
        acc_to_leaf["Q12142"],  # Saccharomycetales
        acc_to_leaf["Q7S4D7"],  # Pezizomycotina (Neurospora crassa)
        acc_to_leaf["P0CM40"],  # Basidiomycota (Cryptococcus deneoformans)
    ]

    for acc in sorted(sp_entries):
        sp_meta = sp_entries[acc]
        full_seq, sv_str = get_seq_and_sv(acc, seq_cache_dir, committed, panther_full_by_acc)
        assert full_seq is not None, f"Missing sequence for Swiss-Prot {acc}"
        if acc in acc_to_leaf:
            _, _, row_str, _ = acc_to_leaf[acc]
            missing_segs = [
                seg_name
                for seg_name, _, _, _ in Q7Z3C6_SEGMENTS
                if sum(1 for c in seg_cols[seg_name] if row_str[c] != "-") / len(seg_cols[seg_name])
                < 0.5
            ]
            if not missing_segs:
                sp_intact_count += 1
        else:
            # Pick highest-scoring fungal tree leaf template and project MSA columns
            best_score = float("-inf")
            best_t_seq = ""
            best_t_emb: list[tuple[int, bool]] = []
            best_aln = None
            for _, _, t_row, _ in fungal_templates:
                t_ungapped = "".join(c for c in t_row if c != "-").upper()
                score = aligner.score(t_ungapped, full_seq)
                if score > best_score:
                    best_score = score
                    best_t_seq = t_ungapped
                    t_emb = embed_row(t_row, t_ungapped)
                    assert t_emb is not None
                    best_t_emb = t_emb
                    best_aln = aligner.align(t_ungapped, full_seq)[0]
            assert best_aln is not None
            # Map 1-based position in best_t_seq -> 1-based position in full_seq
            t_to_q: dict[int, int] = {}
            for (t_s, t_e), (q_s, q_e) in zip(*best_aln.aligned):
                for offset in range(t_e - t_s):
                    t_to_q[t_s + offset + 1] = q_s + offset + 1
            assert len(best_t_seq) > 0

            missing_segs = []
            seg_cov_strs_sp: dict[str, str] = {}
            for seg_name, _, _, _ in Q7Z3C6_SEGMENTS:
                cols = seg_cols[seg_name]
                present = sum(
                    1
                    for c in cols
                    if best_t_emb[c][0] > 0 and best_t_emb[c][0] in t_to_q
                )
                seg_cov_strs_sp[seg_name] = f"{present}/{len(cols)}"
                if present / len(cols) < 0.5:
                    missing_segs.append(seg_name)
            all_intact_sp = len(missing_segs) == 0
            if all_intact_sp:
                sp_intact_count += 1

            key_strs_sp: dict[str, str] = {}
            for label, _, _ in KEY_POSITIONS:
                col = key_cols[label]
                t_pos = best_t_emb[col][0]
                q_pos = t_to_q.get(t_pos) if t_pos > 0 else None
                key_strs_sp[label] = f"{full_seq[q_pos - 1]}{q_pos}" if q_pos else "-"

            ap4_sp = "-"
            if sp_meta["subfamily"] in ("PTHR13038:SF13", "PTHR13038:SF14"):
                m_ap4_sp = re.search(r"Y[A-Z]{2}[LIVM]E", full_seq[:200])
                if m_ap4_sp:
                    ap4_sp = f"{m_ap4_sp.start() + 1}-{m_ap4_sp.group(0)}-{m_ap4_sp.end()}"

            out_rows.append(
                {
                    "set": "swissprot_non_tree",
                    "ptn_id": "-",
                    "uniprot_id": acc,
                    "sequence_version": sv_str,
                    "gene_symbol": sp_meta["gene"],
                    "organism": sp_meta["source_tax_name"],
                    "subfamily": sp_meta["subfamily"],
                    "in_swissprot_entries": "true",
                    "length_aa": str(len(full_seq)),
                    "TM1_cov": seg_cov_strs_sp["TM1"],
                    "TM2_cov": seg_cov_strs_sp["TM2"],
                    "Reentrant_H1_cov": seg_cov_strs_sp["Reentrant_H1"],
                    "TM3_cov": seg_cov_strs_sp["TM3"],
                    "TM4_cov": seg_cov_strs_sp["TM4"],
                    "Reentrant_H2_cov": seg_cov_strs_sp["Reentrant_H2"],
                    "core_6seg_intact": "true" if all_intact_sp else "false",
                    "missing_segments": ",".join(missing_segs) if missing_segs else "-",
                    "Thr412_eq": key_strs_sp["Thr412"],
                    "Gly415_eq": key_strs_sp["Gly415"],
                    "Thr419_eq": key_strs_sp["Thr419"],
                    "Arg422_eq": key_strs_sp["Arg422"],
                    "Gly516_eq": key_strs_sp["Gly516"],
                    "vertebrate_ap4_motif": ap4_sp,
                }
            )

    tsv_path = here / "member_architectures.tsv"
    fieldnames = list(out_rows[0].keys())
    with tsv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"\n=== PTHR13038 Survey Summary (Anchor: {ANCHOR_ACC} SV={anchor_sv}, {len(anchor_seq)} aa, {anchor_ptn}) ===")
    print(f"PANTHER 19.0 tree leaves: {len(tree_leaves)}; intact 6-segment core: {intact_144}/{len(tree_leaves)}")
    print(f"Subfamily leaf counts: {dict(sorted(sf_leaf_counts.items()))}")
    sp_sf_counts = Counter(r["subfamily"] for r in sp_entries.values())
    print(f"Swiss-Prot entries.csv total: {len(sp_entries)}; by subfamily: {dict(sorted(sp_sf_counts.items()))}")
    print(f"Swiss-Prot entries in 144-leaf tree: {len(sp_entries) - len(sp_not_in_tree)}; non-tree fungal strains: {len(sp_not_in_tree)}")
    print(f"Swiss-Prot intact core count: {sp_intact_count}/{len(sp_entries)}")
    print("\nTruncated/partial tree leaves (<50% coverage of >=1 core membrane segment):")
    for acc, ptn_id, org, seq_len, miss in truncated_leaves:
        print(f"  {acc}\t{ptn_id}\t{org}\t{seq_len} aa\tmissing={','.join(miss)}")

    print("\nConservation across 144 tree leaves at key Q7Z3C6 positions:")
    for label, pos, _ in KEY_POSITIONS:
        col = key_cols[label]
        aa_counts = Counter(msa_by_an[ftree.an_of[ptn]][col].upper() for ptn in tree_leaves)
        top_str = ", ".join(f"{k}:{v}" for k, v in aa_counts.most_common(6))
        print(f"  {label} (Q7Z3C6 pos {pos}, col {col}): {top_str}")

    print("\n=== Exact 1-Based Residue Coordinates Across 12 Clade/Subfamily Representatives ===")
    for acc, sym, org, sf in REPRESENTATIVES:
        ptn_id, _, row_str, _ = acc_to_leaf[acc]
        seq, sv_str = get_seq_and_sv(acc, seq_cache_dir, committed, panther_full_by_acc)
        assert seq is not None, f"Missing sequence for representative {acc}"
        emb = embed_row(row_str, seq)
        assert emb is not None, f"Could not embed {acc} (SV={sv_str}) onto PANTHER 19.0 row"
        coords: list[str] = []
        for label, _, _ in KEY_POSITIONS:
            col = key_cols[label]
            nat_pos = emb[col][0]
            if nat_pos == 0:
                coords.append(f"{label}=-")
            else:
                aa = seq[nat_pos - 1]
                coords.append(f"{label}={aa}{nat_pos}({extract_window(seq, nat_pos, 2, 2)})")
        tm4_s = emb[seg_cols["TM4"][0]][0]
        tm4_e = emb[seg_cols["TM4"][-1]][0]
        tm4_win = f"{tm4_s}-{seq[tm4_s - 1 : tm4_e]}-{tm4_e}" if tm4_s and tm4_e else "-"
        ap4_str = "-"
        if sf in ("PTHR13038:SF13", "PTHR13038:SF14"):
            m_ap4 = re.search(r"Y[A-Z]{2}[LIVM]E", seq[:200])
            if m_ap4:
                ap4_str = f"{m_ap4.start() + 1}-{m_ap4.group(0)}-{m_ap4.end()}"
        print(f"\n{acc} ({sym}, {org}, {sf}, SV={sv_str}, {len(seq)} aa, {ptn_id}):")
        print(f"  AP4={ap4_str} | TM4={tm4_win}")
        print("  " + "; ".join(coords))


if __name__ == "__main__":
    main()
