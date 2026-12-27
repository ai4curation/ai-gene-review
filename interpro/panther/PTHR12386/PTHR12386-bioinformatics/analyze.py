#!/usr/bin/env python3
"""Reproducible, non-circular sequence & structural-motif survey of PANTHER:PTHR12386.

Inputs (strictly sequence, phylogenetic tree, and InterPro member lists; ZERO GOA or PAINT
annotations or UniProt functional text read):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and native sequences)
  - interpro/panther/PTHR12386/PTHR12386-entries.csv (reviewed UniProtKB/Swiss-Prot entries)
  - .cache/uniprot_seq (cached ungapped live UniProtKB sequences & sequence versions)

Outputs:
  - interpro/panther/PTHR12386/PTHR12386-bioinformatics/survey.tsv
  - summary statistics to stdout for RESULTS.md verification

All reported residue coordinates and motif strings are extracted strictly from native UNGAPPED
protein sequences (1-based Met1-inclusive numbering; zero '-' gap characters). Note that in
human ATP5MG (UniProtKB:O75964, 103 aa, sequence version 3), initiator Met1 is cleaved in vivo
to yield mature chain 2-103 (PDB 8H9S chain S), so mature cryo-EM numbering in bovine/human
structures equals Met1-inclusive numbering minus 1 (e.g. Gly90-X3-Gly94 = mature gGly89-X3-gGly93).
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY = "PTHR12386"
ANCHOR_ACC = "O75964"  # Human ATP5MG (103 aa, UniProt sequence version 3; mature 2-103)

# Kyte-Doolittle hydropathy scale for 18-aa single-pass Fo inner-membrane gH3 detection
KD: dict[str, float] = {
    "I": 4.5,
    "V": 4.2,
    "L": 3.8,
    "F": 2.8,
    "C": 2.5,
    "M": 1.9,
    "A": 1.8,
    "G": -0.4,
    "T": -0.7,
    "S": -0.8,
    "W": -0.9,
    "Y": -1.3,
    "P": -1.6,
    "H": -3.2,
    "E": -3.5,
    "Q": -3.5,
    "D": -3.5,
    "N": -3.5,
    "K": -3.9,
    "R": -4.5,
}

# Structurally defined anchor positions on human ATP5MG (UniProtKB:O75964, seq v3, 103 aa;
# PDB 8H9S chain S=2-103; mature numbering in Spikes et al. PMID:32900941 & Lai et al.
# PMID:37244256 is Met1-inclusive minus 1):
#   F4              : conserved N-terminal matrix leader anchor (HMM match start)
#   P25 / F30       : matrix amphipathic wedge helix gH1 (20-36)
#   P43 / K54       : matrix amphipathic wedge helix gH2 (42-61)
#   V70 / E72       : matrix N-cap of tilted transmembrane helix gH3 (70-94)
#   E82             : conserved membrane-interior acidic residue in gH3 (mature gGlu81)
#   W86 / F87       : conserved gH3 aromatic belt (mature gTrp85 / gPhe86)
#   G90 / E91 / G94 : invariant transmembrane GxxxG (GEIIG) dimerization/packing motif
#                     (mature gGly89 / gGlu90 / gGly93)
#   K95 / R96       : basic IMS stop-transfer C-cap flanking GxxxG
#   G100 / Y101     : conserved C-terminal IMS beta-hook (-GIIGYDV)
ANCHOR_SITES: dict[str, int] = {
    "nt_f4": 4,
    "gh1_p25": 25,
    "gh1_f30": 30,
    "gh2_p43": 43,
    "gh2_k54": 54,
    "gh3_v70": 70,
    "gh3_e72": 72,
    "gh3_e82": 82,
    "gh3_w86": 86,
    "gh3_f87": 87,
    "gh3_g90": 90,
    "gh3_e91": 91,
    "gh3_g94": 94,
    "ims_k95": 95,
    "ims_r96": 96,
    "ims_g100": 100,
    "ims_y101": 101,
}


def best_kd_window(seq: str, window: int = 18) -> tuple[int, int, float]:
    """Return (1-based start, 1-based end, mean KD score) of best hydrophobic window."""
    if len(seq) < window:
        return (0, 0, -99.0)
    best_start = 1
    best_score = -99.0
    for i in range(len(seq) - window + 1):
        sub = seq[i : i + window]
        score = sum(KD.get(aa, -1.0) for aa in sub) / window
        if score > best_score:
            best_score = score
            best_start = i + 1
    return (best_start, best_start + window - 1, round(best_score, 3))


def map_panther_native_seqs(raw_seqs: dict[str, str], tree) -> dict[str, str]:
    """Index native ungapped PANTHER 19.0 sequences by AN node id."""
    by_an: dict[str, str] = {}
    by_acc: dict[str, str] = {}
    for header, seq in raw_seqs.items():
        clean = seq.replace("-", "").replace(".", "").strip().upper()
        tok = header.split()[0]
        if "|" in tok:
            lid = parse_long_id(tok)
            if lid.accession:
                by_acc[lid.accession] = clean
            an = tree.find_leaf(f"UniProtKB:{lid.accession}") if lid.accession else None
            if an:
                by_an[an] = clean
        elif tok.startswith("AN"):
            by_an[tok] = clean
    for an, node in tree.nodes.items():
        if node.event == LEAF and an not in by_an:
            lid = parse_long_id(node.long_id)
            if lid.accession in by_acc:
                by_an[an] = by_acc[lid.accession]
    return by_an


def map_via_msa(
    anchor_seq: str,
    target_seq: str,
    msa_anchor: str | None,
    msa_target: str | None,
) -> tuple[dict[str, int], int]:
    """Map human O75964 1-based sites onto target 1-based sequence via PANTHER MSA."""
    if msa_anchor is None or msa_target is None:
        return ({}, 0)
    emb_a = embed_row(msa_anchor, anchor_seq)
    emb_t = embed_row(msa_target, target_seq)
    if emb_a is None or emb_t is None:
        return ({}, 0)
    aligned_cols = 0
    for pos in range(1, len(anchor_seq) + 1):
        col = column_of_position(emb_a, pos)
        if col is not None and emb_t[col][0] > 0:
            aligned_cols += 1
    mapped: dict[str, int] = {}
    for name, apos in ANCHOR_SITES.items():
        col = column_of_position(emb_a, apos)
        mapped[name] = emb_t[col][0] if col is not None else 0
    return (mapped, aligned_cols)


def fallback_global_align(
    anchor_seq: str, target_seq: str
) -> tuple[dict[str, int], int]:
    """Needleman-Wunsch ungapped coordinate map for non-tree Swiss-Prot entries."""
    m, n = len(anchor_seq), len(target_seq)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    bt = [[0] * (n + 1) for _ in range(m + 1)]
    conservative = (
        {"Y", "F"},
        {"Y", "W"},
        {"F", "W"},
        {"K", "R"},
        {"D", "E"},
        {"I", "L"},
        {"I", "V"},
        {"L", "V"},
        {"S", "T"},
        {"A", "G"},
    )
    for i in range(1, m + 1):
        dp[i][0] = -2 * i
        bt[i][0] = 2
    for j in range(1, n + 1):
        dp[0][j] = -2 * j
        bt[0][j] = 3
    for i in range(1, m + 1):
        ai = anchor_seq[i - 1]
        for j in range(1, n + 1):
            bj = target_seq[j - 1]
            sub = 3 if ai == bj else (1 if {ai, bj} in conservative else -1)
            s_diag = dp[i - 1][j - 1] + sub
            s_up = dp[i - 1][j] - 2
            s_left = dp[i][j - 1] - 2
            if s_diag >= s_up and s_diag >= s_left:
                dp[i][j] = s_diag
                bt[i][j] = 1
            elif s_up >= s_left:
                dp[i][j] = s_up
                bt[i][j] = 2
            else:
                dp[i][j] = s_left
                bt[i][j] = 3
    pos_map: dict[int, int] = {}
    i, j = m, n
    while i > 0 or j > 0:
        move = bt[i][j]
        if move == 1:
            pos_map[i] = j
            i -= 1
            j -= 1
        elif move == 2:
            i -= 1
        else:
            j -= 1
    mapped = {name: pos_map.get(apos, 0) for name, apos in ANCHOR_SITES.items()}
    return (mapped, len(pos_map))


def residue_str(seq: str, pos: int) -> str:
    """Format 1-based residue token like 'G90' or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return f"{seq[pos - 1]}{pos}"


def residue_aa(seq: str, pos: int) -> str:
    """Return single-letter AA at 1-based pos or '-' if unmapped."""
    if pos <= 0 or pos > len(seq):
        return "-"
    return seq[pos - 1]


def extract_gxxxg_pentamer(seq: str, g90_pos: int, g94_pos: int) -> str:
    """Extract native ungapped 5-mer spanning the G90..G94 dimerization motif."""
    if g90_pos > 0 and g90_pos + 4 <= len(seq):
        if g94_pos == 0 or g94_pos == g90_pos + 4:
            return f"{seq[g90_pos - 1 : g90_pos + 4]}({g90_pos}-{g90_pos + 4})"
    if g94_pos >= 5 and g94_pos <= len(seq):
        return f"{seq[g94_pos - 5 : g94_pos]}({g94_pos - 4}-{g94_pos})"
    return "-"


def tryptic_peptides(seq: str, min_len: int = 5) -> set[str]:
    """In silico trypsin cleavage after K/R (not before P) yielding peptides >= min_len aa."""
    cuts = [0]
    for m in re.finditer(r"[KR](?!P)", seq):
        cuts.append(m.end())
    if cuts[-1] != len(seq):
        cuts.append(len(seq))
    return {
        seq[cuts[i] : cuts[i + 1]]
        for i in range(len(cuts) - 1)
        if len(seq[cuts[i] : cuts[i + 1]]) >= min_len
    }


def classify_architecture(
    seq: str,
    mapped: dict[str, int],
    ntail_len: int,
    aligned_cols: int,
) -> str:
    """Non-circular sequence-based structural class for PTHR12386 proteins."""
    g90_aa = residue_aa(seq, mapped.get("gh3_g90", 0))
    g94_aa = residue_aa(seq, mapped.get("gh3_g94", 0))
    e82_aa = residue_aa(seq, mapped.get("gh3_e82", 0))
    p25_pos = mapped.get("gh1_p25", 0)
    p43_pos = mapped.get("gh2_p43", 0)

    # C-terminally truncated models missing the gH3 GxxxG transmembrane segment
    if g90_aa == "-" and g94_aa == "-":
        return "TRUNCATED_NO_GH3"
    # N-terminally truncated short fragments missing gH1+gH2 matrix wedge helices
    if len(seq) < 75 and p25_pos == 0 and p43_pos == 0:
        return "TRUNCATED_NO_MATRIX_WEDGE"
    # Intact gH3 GxxxG motif (strict G-x3-G; allow canonical G90+G94)
    if g90_aa == "G" and g94_aa == "G":
        if ntail_len >= 55 or len(seq) >= 160:
            return "EXTENDED_N_FO_G"
        return "CANONICAL_FO_G"
    # Full-length/near-full-length paralog or retrocopy with disrupted GxxxG motif
    if aligned_cols >= 70 and (
        g90_aa != "G" or g94_aa != "G" or e82_aa not in {"E", "D"}
    ):
        return "GXXXG_DISRUPTED_VARIANT"
    return "DIVERGENT_VARIANT"


def determine_clade_group(
    an: str,
    sf: str,
    opisthokont_leaves: set[str],
    streptophyta_leaves: set[str],
) -> str:
    """Assign high-level phylogenetic group from PANTHER 19.0 tree topology."""
    if sf == "PTHR12386:SF47":
        return "Streptophyta_SF47_TIGR_misnamed"
    if an in opisthokont_leaves:
        if sf == "PTHR12386:SF13":
            return "Caenorhabditis_SF13_asg1"
        return "Opisthokonta_SF12"
    if an in streptophyta_leaves:
        return f"Streptophyta_{sf.split(':')[-1] if ':' in sf else 'other'}"
    return sf or "other"


def load_cached_live_seq(cache_dir: Path, acc: str) -> tuple[str | None, str]:
    """Read cached live UniProt sequence & sequence version without network calls."""
    seq_file = cache_dir / f"{acc}.seq"
    sv_file = cache_dir / f"{acc}.sv"
    if not seq_file.exists():
        return (None, "inactive_or_deleted")
    seq = seq_file.read_text(encoding="utf-8").replace("-", "").strip().upper()
    sv = sv_file.read_text(encoding="utf-8").strip() if sv_file.exists() else "?"
    return (seq, f"active_v{sv}")


def score_protein(
    *,
    dataset: str,
    leaf_ptn: str,
    accession: str,
    organism: str,
    gene_id: str,
    subfamily: str,
    clade_group: str,
    is_reviewed: bool,
    seq: str,
    live_seq: str | None,
    uniprot_status: str,
    mapped: dict[str, int],
    aligned_cols: int,
) -> dict[str, object]:
    """Compute ungapped structural features for one PTHR12386 member."""
    kd_start, kd_end, kd_score = best_kd_window(seq, 18)
    cterm45 = seq[-45:] if len(seq) >= 45 else seq
    _, _, ct_kd = best_kd_window(cterm45, 18)

    f4_pos = mapped.get("nt_f4", 0)
    p25_pos = mapped.get("gh1_p25", 0)
    ntail_len = (
        max(0, f4_pos - 1)
        if f4_pos > 0
        else (max(0, p25_pos - 25) if p25_pos > 0 else 0)
    )
    y101_pos = mapped.get("ims_y101", 0)
    ctail_ext = max(0, len(seq) - (y101_pos + 2)) if y101_pos > 0 else 0

    g90_pos = mapped.get("gh3_g90", 0)
    g94_pos = mapped.get("gh3_g94", 0)
    pentamer = extract_gxxxg_pentamer(seq, g90_pos, g94_pos)
    arch_class = classify_architecture(seq, mapped, ntail_len, aligned_cols)

    live_diff = "same"
    if live_seq is None:
        live_diff = "deleted_in_uniprot"
    elif live_seq != seq:
        live_diff = f"updated_len_{len(seq)}_to_{len(live_seq)}"

    row: dict[str, object] = {
        "dataset": dataset,
        "leaf_ptn": leaf_ptn,
        "accession": accession,
        "organism": organism,
        "gene": gene_id,
        "subfamily": subfamily or "-",
        "clade_group": clade_group,
        "reviewed_swissprot": "yes" if is_reviewed else "no",
        "uniprot_status": uniprot_status,
        "live_seq_comparison": live_diff,
        "length": len(seq),
        "aligned_anchor_cols": aligned_cols,
        "ntail_len": ntail_len,
        "ctail_ext": ctail_ext,
        "architecture_class": arch_class,
        "gh3_kd18_start": kd_start,
        "gh3_kd18_end": kd_end,
        "gh3_kd18_score": kd_score,
        "cterm45_kd18_score": ct_kd,
        "gxxxg_pentamer": pentamer,
    }
    for site_name in ANCHOR_SITES:
        row[f"{site_name}_eq"] = residue_str(seq, mapped.get(site_name, 0))
    return row


def print_summary(
    rows: list[dict[str, object]], anchor_seq: str, retro_seq: str
) -> None:
    """Print deterministic verification summary for RESULTS.md."""
    tree_rows = [r for r in rows if r["dataset"] == "panther19_tree_leaf"]
    extra_rows = [r for r in rows if r["dataset"] == "swissprot_extra"]
    print(
        f"Total surveyed proteins: {len(rows)} "
        f"(PANTHER 19.0 tree leaves: {len(tree_rows)}; extra Swiss-Prot: {len(extra_rows)})"
    )

    cls_counts = Counter(str(r["architecture_class"]) for r in tree_rows)
    print("\n--- Architecture Class Counts (184 PANTHER 19.0 Tree Leaves) ---")
    for k, v in sorted(cls_counts.items()):
        print(f"  {k:30s}: {v}")

    status_counts = Counter(str(r["live_seq_comparison"]) for r in tree_rows)
    print("\n--- Live UniProt Status Comparison (184 Tree Leaves) ---")
    for k, v in sorted(status_counts.items()):
        print(f"  {k:30s}: {v}")

    print("\n--- Subfamily Breakdown (184 Tree Leaves) ---")
    by_sf: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in tree_rows:
        by_sf[str(r["subfamily"])].append(r)
    for sf in sorted(by_sf):
        grp = by_sf[sf]
        lens = sorted(int(str(r["length"])) for r in grp)
        g90_ok = sum(1 for r in grp if str(r["gh3_g90_eq"]).startswith("G"))
        g94_ok = sum(1 for r in grp if str(r["gh3_g94_eq"]).startswith("G"))
        both_ok = sum(
            1
            for r in grp
            if str(r["gh3_g90_eq"]).startswith("G")
            and str(r["gh3_g94_eq"]).startswith("G")
        )
        e82_ok = sum(1 for r in grp if str(r["gh3_e82_eq"])[:1] in {"E", "D"})
        e91_ok = sum(1 for r in grp if str(r["gh3_e91_eq"]).startswith("E"))
        print(
            f"  {sf:16s} n={len(grp):3d} len={lens[0]:3d}-{lens[-1]:3d} "
            f"G90={g90_ok}/{len(grp)} G94={g94_ok}/{len(grp)} "
            f"GxxxG={both_ok}/{len(grp)} E82(D/E)={e82_ok}/{len(grp)} E91={e91_ok}/{len(grp)}"
        )

    print(
        "\n--- Conservation Across All 184 Tree Leaves & 175 Non-Defective Leaves ---"
    )
    intact_rows = [
        r
        for r in tree_rows
        if r["architecture_class"] in {"CANONICAL_FO_G", "EXTENDED_N_FO_G"}
    ]
    print(f"  Intact gH3 GxxxG leaves: {len(intact_rows)}/{len(tree_rows)}")
    for site in ANCHOR_SITES:
        col = f"{site}_eq"
        aas_all = Counter(
            str(r[col])[0] if str(r[col]) != "-" else "-" for r in tree_rows
        )
        aas_ok = Counter(
            str(r[col])[0] if str(r[col]) != "-" else "-" for r in intact_rows
        )
        top_all = ", ".join(f"{k}:{v}" for k, v in aas_all.most_common(4))
        top_ok = ", ".join(f"{k}:{v}" for k, v in aas_ok.most_common(4))
        print(
            f"  {site:10s} | all184=[{top_all}] | intact{len(intact_rows)}=[{top_ok}]"
        )

    print("\n--- SF47 ('COPIA-LIKE RETROELEMENT POL POLYPROTEIN') Audit ---")
    for r in by_sf.get("PTHR12386:SF47", []):
        print(
            f"  {str(r['leaf_ptn']):12s} {str(r['accession']):10s} {str(r['organism']):6s} "
            f"gene={str(r['gene']):22s} len={r['length']} class={r['architecture_class']} "
            f"KD18={r['gh3_kd18_score']} E82={r['gh3_e82_eq']} W86={r['gh3_w86_eq']} "
            f"F87={r['gh3_f87_eq']} motif={r['gxxxg_pentamer']} G100={r['ims_g100_eq']} Y101={r['ims_y101_eq']}"
        )

    print("\n--- Non-Canonical / Truncated / GxxxG-Disrupted Leaves ---")
    for r in rows:
        if r["architecture_class"] not in {"CANONICAL_FO_G", "EXTENDED_N_FO_G"}:
            print(
                f"  {str(r['leaf_ptn']):12s} {str(r['accession']):10s} {str(r['organism']):6s} "
                f"{str(r['subfamily']):15s} len={r['length']:3d} status={r['uniprot_status']:10s} "
                f"class={r['architecture_class']:26s} KD18={r['gh3_kd18_score']:6.3f} "
                f"E82={r['gh3_e82_eq']:5s} G90={r['gh3_g90_eq']:5s} G94={r['gh3_g94_eq']:5s} "
                f"motif={r['gxxxg_pentamer']} Y101={r['ims_y101_eq']}"
            )

    print("\n--- Focal Curated Proteins & Key Orthologs ---")
    focal = {
        "O75964",
        "Q7Z4Y8",
        "Q9CPQ8",
        "Q28852",
        "Q9VKM3",
        "P90921",
        "Q18803",
        "Q12233",
        "Q9STR3",
        "Q9M0D5",
        "O82209",
        "B5FVB8",
        "C0HK63",
        "Q5RFH0",
    }
    for r in rows:
        if r["accession"] in focal:
            print(
                f"  {str(r['accession']):8s} {str(r['gene']):10s} {str(r['organism']):18s} "
                f"{str(r['subfamily']):15s} len={r['length']:3d} KD18={r['gh3_kd18_score']:5.3f}"
                f"({r['gh3_kd18_start']}-{r['gh3_kd18_end']}) P25={r['gh1_p25_eq']} "
                f"P43={r['gh2_p43_eq']} E72={r['gh3_e72_eq']} E82={r['gh3_e82_eq']} "
                f"W86={r['gh3_w86_eq']} F87={r['gh3_f87_eq']} motif={r['gxxxg_pentamer']} "
                f"K95={r['ims_k95_eq']} R96={r['ims_r96_eq']} G100={r['ims_g100_eq']} Y101={r['ims_y101_eq']}"
            )

    # Tryptic peptide ambiguity check between human O75964 (ATP5MG) and Q7Z4Y8 (ATP5MGL)
    pep_mg = tryptic_peptides(anchor_seq, min_len=5)
    pep_mgl = tryptic_peptides(retro_seq, min_len=5)
    shared_peps = sorted(pep_mg & pep_mgl)
    unique_mgl = sorted(pep_mgl - pep_mg)
    ident_positions = sum(
        1 for a, b in zip(anchor_seq[:100], retro_seq[:100], strict=True) if a == b
    )
    print("\n--- Human O75964 (ATP5MG) vs Q7Z4Y8 (ATP5MGL) Retrocopy Comparison ---")
    print(
        f"  Positional identity over 1-100: {ident_positions}/100 ({ident_positions}%)"
    )
    print(f"  Shared tryptic peptides (>=5 aa): {shared_peps}")
    print(f"  ATP5MGL-unique tryptic peptides (>=5 aa): {unique_mgl}")


def main() -> None:
    """Run full PTHR12386 sequence survey and write survey.tsv."""
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    entries_csv = out_dir.parent / f"{FAMILY}-entries.csv"
    seq_cache_dir = repo_root / ".cache" / "uniprot_seq"

    rel = PantherRelease(repo_root / DEFAULT_DB)
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Missing {FAMILY} tree in {DEFAULT_DB}"
    msa = rel.alignment(FAMILY)
    panther_seqs = map_panther_native_seqs(rel.sequences(FAMILY), tree)

    opis_an = tree.an_of["PTN000273105"]
    strep_an = tree.an_of["PTN008537208"]
    opisthokont_leaves = set(tree.leaves_below(opis_an))
    streptophyta_leaves = set(tree.leaves_below(strep_an))

    anchor_an = tree.find_leaf(f"UniProtKB:{ANCHOR_ACC}")
    assert anchor_an is not None
    anchor_seq = panther_seqs[anchor_an]
    anchor_msa = msa[anchor_an]

    retro_an = tree.find_leaf("UniProtKB:Q7Z4Y8")
    assert retro_an is not None
    retro_seq = panther_seqs[retro_an]

    reviewed_meta: dict[str, dict[str, str]] = {}
    with entries_csv.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            reviewed_meta[row["id"]] = row

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    # 1. Survey all 184 PANTHER 19.0 reference-proteome tree leaves
    for an in tree.leaves_below(tree.root):
        lid = tree.leaf(an)
        acc = lid.accession
        seen_accs.add(acc)
        live_seq, u_status = load_cached_live_seq(seq_cache_dir, acc)
        seq = panther_seqs.get(an) or (live_seq or "")
        assert seq and "-" not in seq, f"Invalid or gapped native sequence for {acc}"
        sf = tree.subfamily_of.get(an) or ""
        clade_grp = determine_clade_group(
            an, sf, opisthokont_leaves, streptophyta_leaves
        )
        mapped, aligned_cols = map_via_msa(anchor_seq, seq, anchor_msa, msa.get(an))
        if not mapped:
            mapped, aligned_cols = fallback_global_align(anchor_seq, seq)
        rows_out.append(
            score_protein(
                dataset="panther19_tree_leaf",
                leaf_ptn=tree.ptn_of.get(an, an),
                accession=acc,
                organism=lid.organism,
                gene_id=reviewed_meta.get(acc, {}).get("gene") or lid.gene_id,
                subfamily=sf,
                clade_group=clade_grp,
                is_reviewed=acc in reviewed_meta,
                seq=seq,
                live_seq=live_seq,
                uniprot_status=u_status,
                mapped=mapped,
                aligned_cols=aligned_cols,
            )
        )

    # 2. Survey reviewed Swiss-Prot entries outside the 184-leaf PANTHER tree (C0HK63, Q5RFH0)
    for acc, meta in sorted(reviewed_meta.items()):
        if acc in seen_accs:
            continue
        live_seq, u_status = load_cached_live_seq(seq_cache_dir, acc)
        assert live_seq is not None, f"Missing live cached sequence for reviewed {acc}"
        sf = meta["subfamily"] or "PTHR12386:SF12"
        mapped, aligned_cols = fallback_global_align(anchor_seq, live_seq)
        rows_out.append(
            score_protein(
                dataset="swissprot_extra",
                leaf_ptn="-",
                accession=acc,
                organism=meta["source_tax_name"],
                gene_id=meta["gene"] or "-",
                subfamily=sf,
                clade_group="Opisthokonta_SF12_extra",
                is_reviewed=True,
                seq=live_seq,
                live_seq=live_seq,
                uniprot_status=u_status,
                mapped=mapped,
                aligned_cols=aligned_cols,
            )
        )

    out_tsv = out_dir / "survey.tsv"
    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print_summary(rows_out, anchor_seq, retro_seq)


if __name__ == "__main__":
    main()
