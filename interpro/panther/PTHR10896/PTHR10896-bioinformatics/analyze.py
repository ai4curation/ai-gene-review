"""Non-circular sequence and tree analysis of PANTHER family PTHR10896.

Reads exclusively from the local PANTHER 19.0 release SQLite store
(``.cache/panther_release/PANTHER19.0.sqlite`` via ``PantherRelease``) with zero
access to GOA, PAINT, UniProt functional annotations, or review YAML files.

Generates ``survey.tsv`` (one row per leaf across all 410 family members) and
prints exact partition statistics, residue distributions, counterexamples, and
unaligned-stretch diagnostics used in ``RESULTS.md``.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import FamilyTree, PantherRelease, embed_row

FAMILY_ID = "PTHR10896"
ANCHOR_AN = "AN139"  # HUMAN|HGNC=923|UniProtKB=O94766 (B3GAT3 / GlcAT-I, 335 aa)

# Kyte-Doolittle hydropathy scale for N-terminal type II TM helix detection
KD_SCALE: dict[str, float] = {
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

# Structural positions in human B3GAT3 (O94766, 335 aa)
KEY_ANCHOR_POSITIONS: tuple[tuple[str, int], ...] = (
    ("Y84", 84),
    ("D113", 113),
    ("P140", 140),
    ("R156", 156),
    ("R161", 161),
    ("D194", 194),
    ("D195", 195),
    ("D196", 196),
    ("E227", 227),
    ("W243", 243),
    ("R247", 247),
    ("D252", 252),
    ("R277", 277),
    ("E281", 281),
    ("H308", 308),
    ("T309", 309),
    ("R310", 310),
    ("K317", 317),
)


def parse_long_id(long_id: str) -> tuple[str, str, str]:
    """Extract (organism_code, gene_token, uniprot_id) from a PANTHER long_id."""
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    gene_tok = parts[1] if len(parts) > 1 else ""
    m = re.search(r"UniProtKB=([A-Z0-9]+)", long_id)
    uniprot = m.group(1) if m else ""
    return org, gene_tok, uniprot


def nterm_max_kd19(seq: str, limit: int = 110, window: int = 19) -> tuple[float, int]:
    """Maximum mean Kyte-Doolittle score over a 19-aa window in the N-terminal region."""
    region = seq[:limit]
    if len(region) < window:
        if not region:
            return 0.0, 0
        mean_val = sum(KD_SCALE.get(ch, 0.0) for ch in region) / len(region)
        return round(mean_val, 3), 1
    best_score = -99.0
    best_start = 1
    for i in range(len(region) - window + 1):
        sub = region[i : i + window]
        score = sum(KD_SCALE.get(ch, 0.0) for ch in sub) / window
        if score > best_score:
            best_score = score
            best_start = i + 1
    return round(best_score, 3), best_start


def classify_clade(tree: FamilyTree) -> dict[str, str]:
    """Assign each leaf AN ID to its mutually exclusive phylogenetic clade."""
    clade_sets: list[tuple[str, set[str]]] = [
        ("fungi_pucgt_sf65", set(tree.leaves_below("AN219"))),
        ("choanoflagellate_monbe_sf65", set(tree.leaves_below("AN215"))),
        (
            "nonbilaterian_metazoa_sf65",
            set(tree.leaves_below("AN209")) | {"AN214"},
        ),
        ("nematode_glct_sf30", set(tree.leaves_below("AN180"))),
        (
            "bilaterian_glcati_sf65",
            set(tree.leaves_below("AN126")) - set(tree.leaves_below("AN180")),
        ),
        ("arthropod_glcat_ps_sf50_51", set(tree.leaves_below("AN109"))),
        (
            "vertebrate_glcat_ps_clade",
            set(tree.leaves_below("AN6")),
        ),
        ("streptophyte_irx14_clade", set(tree.leaves_below("AN225"))),
        ("angiosperm_irx9_clade", set(tree.leaves_below("AN385"))),
        (
            "streptophyte_irx9l_basal_clade",
            set(tree.leaves_below("AN380")) - set(tree.leaves_below("AN385")),
        ),
    ]
    assignment: dict[str, str] = {}
    for label, members in clade_sets:
        for an in members:
            if an in assignment:
                raise ValueError(f"Duplicate clade assignment for {an}")
            assignment[an] = label
    all_leaves = set(tree.leaves_below(tree.root))
    if set(assignment) != all_leaves:
        missing = all_leaves - set(assignment)
        raise ValueError(f"Unclassified leaves: {sorted(missing)}")
    return assignment


def main() -> None:
    rel = PantherRelease()
    tree = rel.tree(FAMILY_ID)
    aln = rel.alignment(FAMILY_ID)
    seqs = rel.sequences(FAMILY_ID)

    anchor_lid = tree.nodes[ANCHOR_AN].long_id
    anchor_seq = seqs[anchor_lid]
    anchor_emb = embed_row(aln[ANCHOR_AN], anchor_seq)
    if anchor_emb is None:
        raise RuntimeError("Failed to embed anchor sequence O94766")

    col_of_anchor_pos = {
        pos: col for col, (pos, _cert) in enumerate(anchor_emb) if pos > 0
    }
    print("=== Anchor O94766 (AN139) column mapping ===")
    active_cols: list[tuple[str, int, int]] = []
    for label, pos in KEY_ANCHOR_POSITIONS:
        col = col_of_anchor_pos.get(pos)
        aa = anchor_seq[pos - 1]
        print(f"  {label:6s} (O94766 {aa}{pos:3d}) -> match_col={col}")
        if col is not None:
            active_cols.append((label, pos, col))

    clade_of = classify_clade(tree)
    leaves = sorted(tree.leaves_below(tree.root), key=lambda x: int(x[2:]))

    out_path = Path(__file__).resolve().parent / "survey.tsv"
    fieldnames = [
        "an_id",
        "ptn_id",
        "uniprot_id",
        "organism",
        "gene_id",
        "subfamily",
        "phylo_clade",
        "seq_len",
        "aligned_cols",
        "dropped_unaligned_aa",
        "aligned_span",
        "nterm_kd19_max",
        "nterm_kd19_start",
        "dxd_tripeptide",
    ] + [f"{lbl}_res" for lbl, _, _ in active_cols]

    rows_out: list[dict[str, str | int | float]] = []
    for an in leaves:
        lid = tree.nodes[an].long_id
        org, gene_tok, up = parse_long_id(lid)
        full = seqs[lid]
        row_str = aln[an]
        emb = embed_row(row_str, full)
        aligned_n = sum(1 for c in row_str if c != "-")
        dropped_n = len(full) - aligned_n
        if emb is not None and aligned_n > 0:
            first_p = next(p for p, _ in emb if p > 0)
            last_p = next(p for p, _ in reversed(emb) if p > 0)
            span_str = f"{first_p}..{last_p}"
        else:
            span_str = "NA"
        kd_max, kd_start = nterm_max_kd19(full)
        c194 = col_of_anchor_pos[194]
        c195 = col_of_anchor_pos[195]
        c196 = col_of_anchor_pos[196]
        dxd_tri = f"{row_str[c194]}{row_str[c195]}{row_str[c196]}"

        rec: dict[str, str | int | float] = {
            "an_id": an,
            "ptn_id": tree.ptn_of.get(an, ""),
            "uniprot_id": up,
            "organism": org,
            "gene_id": gene_tok,
            "subfamily": tree.subfamily_of.get(an, ""),
            "phylo_clade": clade_of[an],
            "seq_len": len(full),
            "aligned_cols": aligned_n,
            "dropped_unaligned_aa": dropped_n,
            "aligned_span": span_str,
            "nterm_kd19_max": kd_max,
            "nterm_kd19_start": kd_start,
            "dxd_tripeptide": dxd_tri,
        }
        for lbl, _apos, col in active_cols:
            ch = row_str[col]
            if ch == "-" or emb is None:
                rec[f"{lbl}_res"] = "-"
            else:
                p_leaf, _cert = emb[col]
                rec[f"{lbl}_res"] = f"{ch}{p_leaf}"
        rows_out.append(rec)

    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"\nWrote {len(rows_out)} rows to {out_path}")

    # Summary statistics by clade
    print("\n=== Clade Summary ===")
    by_clade: dict[str, list[dict[str, str | int | float]]] = {}
    for r in rows_out:
        by_clade.setdefault(str(r["phylo_clade"]), []).append(r)

    for clade, rlist in by_clade.items():
        n = len(rlist)
        tm_ge_16 = sum(1 for r in rlist if float(r["nterm_kd19_max"]) >= 1.6)
        dede = sum(
            1
            for r in rlist
            if str(r["dxd_tripeptide"])[0] in "DE" and str(r["dxd_tripeptide"])[1] in "DE"
        )
        d113_d = sum(1 for r in rlist if str(r["D113_res"]).startswith("D"))
        r310_rk = sum(
            1 for r in rlist if str(r["R310_res"])[:1] in ("R", "K")
        )
        r310_de = sum(
            1 for r in rlist if str(r["R310_res"])[:1] in ("D", "E")
        )
        w243_cnt = Counter(str(r["W243_res"])[:1] for r in rlist)
        e281_e = sum(1 for r in rlist if str(r["E281_res"]).startswith("E"))
        print(
            f"  {clade:32s} n={n:3d} | KD19>=1.6: {tm_ge_16:3d}/{n:3d} | "
            f"D113=D: {d113_d:3d} | [DE][DE]x: {dede:3d} | E281=E: {e281_e:3d} | "
            f"R310=R/K:{r310_rk:3d} D/E:{r310_de:3d} | W243={dict(w243_cnt.most_common(4))}"
        )

    # Specifically inspect SF65 split: Opisthokont SF65 vs Streptophyta SF65
    sf65_rows = [r for r in rows_out if r["subfamily"] == "PTHR10896:SF65"]
    sf65_opi = [r for r in sf65_rows if not str(r["phylo_clade"]).startswith(("streptophyte", "angiosperm"))]
    sf65_plt = [r for r in sf65_rows if str(r["phylo_clade"]).startswith(("streptophyte", "angiosperm"))]
    print(f"\n=== SF65 Split: total={len(sf65_rows)}, opisthokont={len(sf65_opi)}, streptophyta={len(sf65_plt)} ===")
    for tag, sub in [("SF65_opisthokont", sf65_opi), ("SF65_streptophyta", sf65_plt)]:
        d113 = Counter(str(r["D113_res"])[:1] for r in sub)
        w243 = Counter(str(r["W243_res"])[:1] for r in sub)
        r310 = Counter(str(r["R310_res"])[:1] for r in sub)
        r277 = Counter(str(r["R277_res"])[:1] for r in sub)
        print(f"  {tag:18s}: D113={dict(d113)} W243={dict(w243)} R277={dict(r277)} R310={dict(r310)}")

    # Print counterexamples in streptophyte_irx9l_basal_clade lacking [DE][DE]x
    print("\n=== Counterexamples in streptophyte_irx9l_basal_clade lacking [DE][DE]x ===")
    for r in by_clade["streptophyte_irx9l_basal_clade"]:
        tri = str(r["dxd_tripeptide"])
        if not (tri[0] in "DE" and tri[1] in "DE"):
            print(f"  {r['an_id']} {r['organism']} UniProtKB:{r['uniprot_id']} {r['subfamily']} tri={tri} len={r['seq_len']}")


if __name__ == "__main__":
    main()
