#!/usr/bin/env python3
"""Deterministic, non-circular sequence and phylogenetic motif survey of PANTHER:PTHR15117.

Non-circularity guarantee:
  Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (PANTHER 19.0 tree topology,
  `.AN.fasta` MSA, leaf full-length sequences, and subfamily assignments) plus raw
  amino-acid sequences in `.cache/uniprot_seq/{Q9CZ05,Q3T136}.seq` for the two
  out-of-tree short reviewed Swiss-Prot SF9 isoforms (mouse Atxn7l1 Q9CZ05, 146 aa;
  bovine ATXN7L1 Q3T136, 145 aa). Reads ZERO GOA files, ZERO PAINT annotations, and
  ZERO UniProt functional comments, feature tables, or GO cross-references.

Quantifies across all 66 PANTHER 19.0 leaves + 2 out-of-tree Swiss-Prot SF9 isoforms:
  1. Sequence length, max 19-residue Kyte-Doolittle hydropathy window (verifying
     soluble non-transmembrane architecture), and max N-terminal polyglutamine (Q+)
     run length in residues 1..120 (human ATXN7 O15265 Q30-Q39 = 10Q).
  2. Block I — N-terminal SAGA-DUBm-docking zinc-finger module (PDB 3KKR/7KTR
     homolog; O15265 positions Cys139, His142, Cys150, Cys153, His165, Tyr166):
     classifies paralog-specific zinc-ligand remodeling (C139/C150/C153/H165 C3H in
     SF2, CHCC-HC in SF5, YHCC-HC with His142/Cys150/Cys153/His165/Cys166 in SF9).
  3. Block II — Central atypical SCA7 zinc-finger domain (PDB 2KKR, O15265 330-401;
     Bonnet et al. 2010 PMID:20634802):
       - C3H zinc-coordinating tetrad: Cys347, Cys358, Cys364, His367
       - Hydrophobic scaffold hooks: Val349 (Cys-Gly-Val motif) and Leu362
       - Helical-elbow nucleosome-binding tripeptide: Gly377-Arg378-Arg379
         (mutated to Ile-Tyr-Leu in PMID:20634802, abolishing nucleosome binding)
       - Alpha1/alpha2 packing and salt-bridge triad: Arg373, Phe382, Asp383
       - N-terminal SCA7 beta-hairpin entry & Cys-Gly-Val segment: Phe341..Ile350
         (FDPDIHCGVI in O15265; encompasses caspase-7 site Asp344 and the SCA7
         Cys347-Gly348-Val349 hook motif of PMID:20634802).
  4. Block III — Conserved C-terminal C3H/C2H2 zinc-binding module (PDB 7KTR;
     O15265 positions Cys509, His510, Cys522, Cys545, His554), tracking systematic
     loss of Cys545 (to Ser/Ala) in SF5 (ATXN7L2).
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import (
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY_ID = "PTHR15117"
ANCHOR_ACC = "O15265"  # Human ATXN7, 892 aa (UniProt sequence version 1)

# 1-based positions on human ATXN7 (UniProtKB:O15265, SV=1)
BLOCK1_POS = (139, 142, 150, 153, 165, 166)  # C139, H142, C150, C153, H165, Y166
SCA7_ZN_POS = (347, 358, 364, 367)           # C347, C358, C364, H367 (C-X10-C-X5-C-X2-H)
SCA7_HOOK_POS = (349, 362)                   # V349 (CGV), L362
SCA7_ELBOW_POS = (377, 378, 379)             # G377, R378, R379 (nucleosome-binding elbow)
SCA7_HELIX_POS = (373, 382, 383)             # R373-D383 salt bridge + F382 packing
SCA7_NTERM_POS = tuple(range(341, 351))      # F341-D342-P343-D344-I345-H346-C347-G348-V349-I350
BLOCK3_POS = (509, 510, 522, 545, 554)       # C509, H510, C522, C545, H554

OUT_OF_TREE_SF9 = (
    ("Q9CZ05", "MOUSE", "PTHR15117:SF9", "MOUSE|MGI=MGI=3584458|UniProtKB=Q9CZ05", "genes/mouse/Atxn7l1/Atxn7l1-uniprot.txt"),
    ("Q3T136", "BOVIN", "PTHR15117:SF9", "BOVIN|Gene=ATXN7L1|UniProtKB=Q3T136", "genes/BOVIN/ATXN7L1/ATXN7L1-uniprot.txt"),
)


def load_raw_sequence(repo_root: Path, seq_cache_dir: Path, acc: str, uniprot_relpath: str) -> str:
    """Load raw amino-acid sequence from .cache/uniprot_seq or the SQ block of a committed flat file (zero CC/FT/DR/KW lines read)."""
    seq_file = seq_cache_dir / f"{acc}.seq"
    if seq_file.exists():
        return seq_file.read_text().strip()
    flat_path = repo_root / uniprot_relpath
    in_sq = False
    aa_chunks: list[str] = []
    for line in flat_path.read_text().splitlines():
        if line.startswith("SQ   SEQUENCE"):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            aa_chunks.append(re.sub(r"[^A-Za-z]", "", line))
    seq = "".join(aa_chunks)
    if not seq:
        raise RuntimeError(f"Could not read raw sequence for {acc} from {seq_file} or {flat_path}")
    return seq

KD_SCALE = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,
    "Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,
    "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}
POLYQ_RE = re.compile(r"Q+")


def max_kd_window(seq: str, window: int = 19) -> float:
    """Maximum mean Kyte-Doolittle hydropathy across sliding windows of length `window`."""
    if len(seq) < window:
        vals = [KD_SCALE.get(aa, 0.0) for aa in seq]
        return round(sum(vals) / max(len(vals), 1), 3)
    scores = [KD_SCALE.get(aa, 0.0) for aa in seq]
    cur = sum(scores[:window])
    best = cur
    for idx in range(window, len(scores)):
        cur += scores[idx] - scores[idx - window]
        if cur > best:
            best = cur
    return round(best / window, 3)


def max_nterm_polyq(seq: str, nterm_limit: int = 120) -> tuple[int, str]:
    """Return (max consecutive Q length, 1-based span) within N-terminal `nterm_limit` aa."""
    sub = seq[:nterm_limit]
    best_len = 0
    best_span = "-"
    for m in POLYQ_RE.finditer(sub):
        qlen = len(m.group(0))
        if qlen > best_len:
            best_len = qlen
            best_span = f"{m.start() + 1}-{m.end()}" if qlen >= 2 else str(m.start() + 1)
    return best_len, best_span if best_len >= 2 else "-"


def make_aligner() -> PairwiseAligner:
    """Deterministic semi-global blastp-like pairwise aligner (free terminal gaps on short query isoforms)."""
    aligner = PairwiseAligner(scoring="blastp")
    aligner.mode = "global"
    aligner.query_left_open_gap_score = 0.0
    aligner.query_left_extend_gap_score = 0.0
    aligner.query_right_open_gap_score = 0.0
    aligner.query_right_extend_gap_score = 0.0
    return aligner


def pairwise_anchor_map(aligner: PairwiseAligner, anchor_subseq: str, anchor_offset_1b: int, target_seq: str) -> dict[int, int]:
    """Map 1-based anchor coordinates (within anchor_subseq starting at anchor_offset_1b) to 1-based target coords."""
    if not target_seq:
        return {}
    aln = aligner.align(anchor_subseq, target_seq)[0]
    mapping: dict[int, int] = {}
    for (a0, a1), (t0, t1) in zip(aln.aligned[0], aln.aligned[1]):
        span = min(a1 - a0, t1 - t0)
        for off in range(span):
            mapping[anchor_offset_1b + a0 + off] = t0 + off + 1
    return mapping


def read_pairwise_sites(
    pmap: dict[int, int],
    target_seq: str,
    positions_1b: tuple[int, ...],
) -> tuple[str, str]:
    """Extract aligned residues and 1-based target positions from a pairwise anchor map."""
    chars: list[str] = []
    coords: list[str] = []
    for apos in positions_1b:
        tpos = pmap.get(apos)
        if tpos is None or tpos < 1 or tpos > len(target_seq):
            chars.append("-")
            coords.append("-")
        else:
            chars.append(target_seq[tpos - 1])
            coords.append(str(tpos))
    return "".join(chars), ",".join(coords)


def read_msa_sites(
    anchor_cols: dict[int, int],
    leaf_emb: list[tuple[int, bool]],
    leaf_seq: str,
    positions_1b: tuple[int, ...],
) -> tuple[str, str]:
    """Extract aligned residues and 1-based target positions from PANTHER MSA columns."""
    chars: list[str] = []
    coords: list[str] = []
    for apos in positions_1b:
        col = anchor_cols[apos]
        tpos, _ = leaf_emb[col]
        if tpos <= 0 or tpos > len(leaf_seq):
            chars.append("-")
            coords.append("-")
        else:
            chars.append(leaf_seq[tpos - 1])
            coords.append(str(tpos))
    return "".join(chars), ",".join(coords)


def classify_block1(sig6: str) -> str:
    """Classify Block I 6-position signature (aligned to O15265 C139,H142,C150,C153,H165,Y166)."""
    if sig6 == "------":
        return "truncated_nterm"
    # Canonical C139-X10-C150-X2-C153-X11-H165 (positions 0, 2, 3, 4)
    c3h_canonical = sum(sig6[i] in "CH" for i in (0, 2, 3, 4)) == 4
    # Shifted SF9/SF5 H142-X7-C150-X2-C153-X11-H165/C166 (positions 1, 2, 3, and 4 or 5)
    shifted_c2h2 = (
        sig6[1] in "CH"
        and sig6[2] in "CH"
        and sig6[3] in "CH"
        and (sig6[4] in "CH" or sig6[5] in "CH")
    )
    total_ch = sum(ch in "CH" for ch in sig6)
    if c3h_canonical and sig6[1] == "H" and sig6[5] == "C":
        return "intact_CHCC_HC"
    if c3h_canonical:
        return "intact_C3H"
    if shifted_c2h2:
        return "intact_shifted_HCCH"
    if total_ch >= 4:
        return "intact_4lig_other"
    return "incomplete_or_diverged"


def classify_sca7(zn4: str, elbow3: str) -> str:
    """Classify Block II SCA7 Zn-tetrad + G377-R378-R379 nucleosome-binding elbow."""
    if zn4 == "----":
        return "absent_cterm_truncation"
    zn_intact = zn4[:3] == "CCC" and zn4[3] == "H"
    if not zn_intact:
        return f"zn_degraded_{zn4}"
    if elbow3[0] == "G" and elbow3[1] == "R" and elbow3[2] in ("R", "K"):
        return "CCCH_canonical_GRR_GRK"
    if elbow3[0] == "G" and elbow3[1] == "R":
        return f"CCCH_substituted_pos379_{elbow3}"
    return f"CCCH_diverged_elbow_{elbow3}"


def classify_block3(sig5: str) -> str:
    """Classify Block III 5-position signature (aligned to O15265 C509,H510,C522,C545,H554)."""
    if sig5 == "-----":
        return "absent_cterm_truncation"
    # Canonical 4-ligand core C509, C522, C545, H554 (indices 0, 2, 3, 4)
    if sig5[0] == "C" and sig5[2] == "C" and sig5[3] == "C" and sig5[4] == "H":
        return "intact_CCCH"
    if sig5[3] not in ("C", "H") and sig5[0] in ("C", "H") and sig5[2] == "C" and sig5[4] == "H":
        return f"lost_C545_{sig5}"
    total_ch = sum(ch in "CH" for ch in sig5)
    if total_ch >= 4:
        return f"variant_4lig_{sig5}"
    return f"degraded_{sig5}"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    seq_cache_dir = repo_root / ".cache" / "uniprot_seq"

    rel = PantherRelease(db_path)
    tree = rel.tree(FAMILY_ID)
    if tree is None:
        raise RuntimeError(f"{FAMILY_ID} missing from {db_path}")
    msa = rel.alignment(FAMILY_ID)
    raw_seqs = rel.sequences(FAMILY_ID)

    # Build lookup from leaf AN -> (long_id, uniprot_acc, organism, full_seq, msa_row)
    seq_by_key: dict[str, str] = {}
    for k, v in raw_seqs.items():
        seq_by_key[k] = v
        if "|" in k:
            parsed = parse_long_id(k)
            if parsed.accession:
                seq_by_key[parsed.accession] = v

    msa_by_an: dict[str, str] = {}
    for k, v in msa.items():
        an_key = k.split(":")[0] if ":" in k else k
        msa_by_an[an_key] = v

    leaf_ans = tree.leaves_below(tree.root)
    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    if anchor_an is None:
        raise RuntimeError(f"Anchor {ANCHOR_ACC} not found in {FAMILY_ID} tree")

    anchor_node = tree.nodes[anchor_an]
    anchor_seq = seq_by_key.get(anchor_node.long_id) or (seq_cache_dir / f"{ANCHOR_ACC}.seq").read_text().strip()
    anchor_msa = msa_by_an[anchor_an]
    anchor_emb = embed_row(anchor_msa, anchor_seq)

    all_anchor_positions = (
        BLOCK1_POS + SCA7_ZN_POS + SCA7_HOOK_POS + SCA7_ELBOW_POS + SCA7_HELIX_POS + SCA7_NTERM_POS + BLOCK3_POS
    )
    anchor_cols: dict[int, int] = {}
    for pos in set(all_anchor_positions):
        col = column_of_position(anchor_emb, pos)
        if col is None:
            raise RuntimeError(f"Anchor {ANCHOR_ACC} position {pos} ({anchor_seq[pos - 1]}) is unaligned in PANTHER MSA")
        anchor_cols[pos] = col

    rows: list[dict[str, str | int | float]] = []
    for an in leaf_ans:
        node = tree.nodes[an]
        if node.event != LEAF:
            continue
        lid = parse_long_id(node.long_id)
        acc = lid.accession
        ptn = tree.ptn_of.get(an, "-")
        sf = tree.subfamily_of.get(an, "-")
        seq = seq_by_key.get(node.long_id) or seq_by_key.get(acc) or (seq_cache_dir / f"{acc}.seq").read_text().strip()
        emb = embed_row(msa_by_an[an], seq)

        polyq_len, polyq_span = max_nterm_polyq(seq)
        kd19 = max_kd_window(seq, 19)

        b1_sig, b1_pos = read_msa_sites(anchor_cols, emb, seq, BLOCK1_POS)
        zn_sig, zn_pos = read_msa_sites(anchor_cols, emb, seq, SCA7_ZN_POS)
        hk_sig, hk_pos = read_msa_sites(anchor_cols, emb, seq, SCA7_HOOK_POS)
        el_sig, el_pos = read_msa_sites(anchor_cols, emb, seq, SCA7_ELBOW_POS)
        hx_sig, hx_pos = read_msa_sites(anchor_cols, emb, seq, SCA7_HELIX_POS)
        nt_sig, nt_pos = read_msa_sites(anchor_cols, emb, seq, SCA7_NTERM_POS)
        b3_sig, b3_pos = read_msa_sites(anchor_cols, emb, seq, BLOCK3_POS)

        cgv_intact = nt_sig != "-" * 10 and nt_sig[6:9] == "CGV"

        rows.append(
            {
                "ptn_id": ptn,
                "in_panther_tree": "yes",
                "subfamily": sf,
                "organism": lid.organism,
                "uniprot_acc": acc,
                "long_id": node.long_id,
                "length_aa": len(seq),
                "max_kd19": kd19,
                "nterm_polyq_max": polyq_len,
                "nterm_polyq_span": polyq_span,
                "block1_sig": b1_sig,
                "block1_pos": b1_pos,
                "block1_class": classify_block1(b1_sig),
                "sca7_zn_sig": zn_sig,
                "sca7_zn_pos": zn_pos,
                "sca7_hooks_V349_L362": hk_sig,
                "sca7_hooks_pos": hk_pos,
                "sca7_elbow_377_379": el_sig,
                "sca7_elbow_pos": el_pos,
                "sca7_helix_R373_F382_D383": hx_sig,
                "sca7_helix_pos": hx_pos,
                "sca7_class": classify_sca7(zn_sig, el_sig),
                "sca7_nterm_341_350": nt_sig,
                "sca7_nterm_pos": f"{nt_pos.split(',')[0]}-{nt_pos.split(',')[-1]}" if nt_sig != "-" * 10 else "-",
                "sca7_cgv_intact": "yes" if cgv_intact else "no",
                "block3_sig": b3_sig,
                "block3_pos": b3_pos,
                "block3_class": classify_block3(b3_sig),
            }
        )

    # Append the 2 out-of-tree short reviewed Swiss-Prot SF9 isoforms (Q9CZ05, Q3T136)
    # aligned semi-globally against full-length O15265 so every site group (Block I,
    # SCA7 Block II, and Block III) is computed dynamically rather than hardcoded.
    aligner = make_aligner()
    for acc, org, sf, pseudo_long_id, uniprot_relpath in OUT_OF_TREE_SF9:
        seq = load_raw_sequence(repo_root, seq_cache_dir, acc, uniprot_relpath)
        pmap = pairwise_anchor_map(aligner, anchor_seq, 1, seq)
        b1_sig, b1_pos = read_pairwise_sites(pmap, seq, BLOCK1_POS)
        zn_sig, zn_pos = read_pairwise_sites(pmap, seq, SCA7_ZN_POS)
        hk_sig, hk_pos = read_pairwise_sites(pmap, seq, SCA7_HOOK_POS)
        el_sig, el_pos = read_pairwise_sites(pmap, seq, SCA7_ELBOW_POS)
        hx_sig, hx_pos = read_pairwise_sites(pmap, seq, SCA7_HELIX_POS)
        nt_sig, nt_pos = read_pairwise_sites(pmap, seq, SCA7_NTERM_POS)
        b3_sig, b3_pos = read_pairwise_sites(pmap, seq, BLOCK3_POS)
        cgv_intact = nt_sig != "-" * 10 and nt_sig[6:9] == "CGV"
        polyq_len, polyq_span = max_nterm_polyq(seq)
        kd19 = max_kd_window(seq, 19)
        rows.append(
            {
                "ptn_id": "out_of_tree",
                "in_panther_tree": "no",
                "subfamily": sf,
                "organism": org,
                "uniprot_acc": acc,
                "long_id": pseudo_long_id,
                "length_aa": len(seq),
                "max_kd19": kd19,
                "nterm_polyq_max": polyq_len,
                "nterm_polyq_span": polyq_span,
                "block1_sig": b1_sig,
                "block1_pos": b1_pos,
                "block1_class": classify_block1(b1_sig),
                "sca7_zn_sig": zn_sig,
                "sca7_zn_pos": zn_pos,
                "sca7_hooks_V349_L362": hk_sig,
                "sca7_hooks_pos": hk_pos,
                "sca7_elbow_377_379": el_sig,
                "sca7_elbow_pos": el_pos,
                "sca7_helix_R373_F382_D383": hx_sig,
                "sca7_helix_pos": hx_pos,
                "sca7_class": classify_sca7(zn_sig, el_sig),
                "sca7_nterm_341_350": nt_sig,
                "sca7_nterm_pos": f"{nt_pos.split(',')[0]}-{nt_pos.split(',')[-1]}" if nt_sig != "-" * 10 else "-",
                "sca7_cgv_intact": "yes" if cgv_intact else "no",
                "block3_sig": b3_sig,
                "block3_pos": b3_pos,
                "block3_class": classify_block3(b3_sig),
            }
        )

    out_tsv = here / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows ({len(leaf_ans)} PANTHER 19.0 leaves + {len(OUT_OF_TREE_SF9)} out-of-tree Swiss-Prot SF9 isoforms) to {out_tsv}")
    by_sf: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        if r["in_panther_tree"] == "yes":
            by_sf[str(r["subfamily"])].append(r)

    print("\nSubfamily summary (66 PANTHER 19.0 tree leaves):")
    for sf in sorted(by_sf):
        srows = by_sf[sf]
        b1c = Counter(r["block1_class"] for r in srows)
        s7c = Counter(r["sca7_class"] for r in srows)
        b3c = Counter(r["block3_class"] for r in srows)
        cgvc = Counter(r["sca7_cgv_intact"] for r in srows)
        max_kd = max(float(r["max_kd19"]) for r in srows)
        print(f"  {sf} (n={len(srows)}, max_KD19={max_kd}):")
        print(f"    Block I : {dict(b1c)}")
        print(f"    SCA7    : {dict(s7c)}")
        print(f"    CGV hook: {dict(cgvc)}")
        print(f"    BlockIII: {dict(b3c)}")

    print("\nReviewed / curated target members:")
    target_accs = {"O15265", "Q8R4I1", "E7F640", "Q5T6C5", "Q8C8K6", "Q9ULK2", "Q9CZ05", "Q3T136"}
    for r in rows:
        if r["uniprot_acc"] in target_accs:
            print(
                f"  {r['uniprot_acc']} ({r['organism']}, {r['subfamily']}, len={r['length_aa']}, tree={r['in_panther_tree']}): "
                f"polyQ={r['nterm_polyq_max']}({r['nterm_polyq_span']}) | "
                f"B1={r['block1_sig']}@{r['block1_pos']} [{r['block1_class']}] | "
                f"SCA7_Zn={r['sca7_zn_sig']}@{r['sca7_zn_pos']} elbow={r['sca7_elbow_377_379']}@{r['sca7_elbow_pos']} [{r['sca7_class']}] | "
                f"Nterm341_350={r['sca7_nterm_341_350']}@{r['sca7_nterm_pos']} | "
                f"B3={r['block3_sig']}@{r['block3_pos']} [{r['block3_class']}]"
            )


if __name__ == "__main__":
    main()
