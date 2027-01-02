"""Intrinsic sequence, domain-architecture, and Ca2+/headpiece residue survey of PANTHER family PTHR11977.

Reads ONLY the local PANTHER 19.0 SQLite release (.cache/panther_release/PANTHER19.0.sqlite)
to classify all 518 leaves across modular architectures (3-G-domain severin/CapG/fragmin,
6-G-domain gelsolin/scinderin, 6-G-domain + villin headpiece VHP villin/advillin/plant villins,
LRR + 6-G-domain Flightless-I, N-terminal extension + degenerate 6-G + supervillin headpiece SVHP,
and multi-domain/truncated variants) and to map 1-based residue identities at the 16 canonical
Ca2+-coordinating columns of human gelsolin (UniProtKB:P06396) and 2 canonical headpiece columns
of human villin-1 (UniProtKB:P09327).
"""

from __future__ import annotations

from collections import Counter
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

FAMILY_ID = "PTHR11977"
GSN_ACC = "P06396"
VIL1_ACC = "P09327"

# Canonical domain boundaries on full-length human GSN (P06396, 782 aa; signal peptide 1..27)
# and VHP boundary on full-length human VIL1 (P09327, 827 aa).
GSN_DOMAINS: list[tuple[str, int, int]] = [
    ("g1", 53, 163),
    ("g2", 179, 286),
    ("g3", 300, 398),
    ("g4", 444, 552),
    ("g5", 562, 661),
    ("g6", 678, 768),
]
VIL1_VHP_RANGE = (768, 827)

# 16 Ca2+-coordinating positions on full-length human GSN (P06396, 1-based; mature chain = pos - 27):
# G1 type-II (D93, E124) & type-I (D136); G2 type-II / FAF amyloidosis latch (D214, E236, D286);
# G3 type-II (D330, E354); G4 type-II (D472, E502) & type-I (D514);
# G5 type-II (D592, E614); G6 type-II latch partner (D696, D697, E719).
GSN_CA_SITES: list[tuple[str, int]] = [
    ("g1_d93", 93),
    ("g1_e124", 124),
    ("g1_d136", 136),
    ("g2_d214", 214),
    ("g2_e236", 236),
    ("g2_d286", 286),
    ("g3_d330", 330),
    ("g3_e354", 354),
    ("g4_d472", 472),
    ("g4_e502", 502),
    ("g4_d514", 514),
    ("g5_d592", 592),
    ("g5_e614", 614),
    ("g6_d696", 696),
    ("g6_d697", 697),
    ("g6_e719", 719),
]

# Key C-terminal villin headpiece (VHP) positions on full-length human VIL1 (P09327, 1-based):
# K789 (surface basic F-actin-binding residue, substituted by L2176 in human SVIL SVHP)
# and W815 (conserved core/WLK motif residue corresponding to headpiece W64).
VIL1_VHP_SITES: list[tuple[str, int]] = [
    ("vhp_k789", 789),
    ("vhp_w815", 815),
]

# Major phylogenetic clades defined solely by internal PTN nodes in PANTHER 19.0.
MAJOR_CLADES: list[tuple[str, str]] = [
    ("PTN002633431", "Vertebrate_GSN_SF29"),
    ("PTN002633418", "Vertebrate_SCIN_SF78_SF27_SF135"),
    ("PTN008334357", "Vertebrate_CAPG_3G_SF127"),
    ("PTN002633461", "Vertebrate_VIL1_SF35"),
    ("PTN002633446", "Vertebrate_AVIL_SF33"),
    ("PTN002633454", "Vertebrate_VILL_SF30"),
    ("PTN008531932", "Insect_Quail_SF57"),
    ("PTN000240340", "Ecdysozoa_Gelsolin_SF123"),
    ("PTN007555146", "Basal_Metazoa_Gelsolin_Villin"),
    ("PTN000944458", "Metazoa_Supervillin_SF45_rel"),
    ("PTN000944520", "Metazoa_Choano_FlightlessI_SF51"),
    ("PTN001736138", "Fungi_Basal_Opisthokont_PTN001736138"),
    ("PTN008987603", "Opisthokont_DUF4045_SF133"),
    ("PTN000944588", "Amoebozoa_Protovillin_Villidin_Kinase"),
    ("PTN000240164", "Basal_Unikont_PTN000240164"),
    ("PTN008531886", "Unikont_Severin_3G_SF130_SF137"),
    ("PTN000240366", "Angiosperm_Villin_GroupI_VLN1_SF25"),
    ("PTN000240369", "Angiosperm_Villin_GroupII_VLN2_VLN3"),
    ("PTN000240374", "Angiosperm_Villin_GroupIII_VLN4_VLN5"),
    ("PTN008987661", "Basal_Viridiplantae_Protist_Bikont"),
]


def classify_architecture(
    major_clade: str,
    seq_len: int,
    pre_g1_ext: int,
    g_counts: list[int],
    vhp_res: int,
) -> str:
    """Assign an intrinsic modular architecture label from aligned domain occupancy and extensions."""
    n_half = sum(1 for c in g_counts[:3] if c >= 40)
    c_half = sum(1 for c in g_counts[3:] if c >= 40)
    has_vhp = vhp_res >= 20

    if major_clade == "Metazoa_Supervillin_SF45_rel":
        if pre_g1_ext >= 400 and has_vhp:
            return "N_EXT+DEG_6G+SVHP"
        if pre_g1_ext >= 400:
            return "N_EXT+DEG_6G"
        return "DEG_6G+SVHP_FRAGMENT"

    if major_clade == "Metazoa_Choano_FlightlessI_SF51":
        if pre_g1_ext >= 250 and n_half >= 2 and c_half >= 2:
            return "LRR+6G"
        return "FLII_TRUNCATED"

    if n_half >= 2 and c_half == 0 and sum(g_counts[3:]) < 25:
        return "3G+VHP" if has_vhp else "3G"

    if n_half >= 2 and c_half == 1 and g_counts[4] < 20 and g_counts[5] < 20:
        return "4G"

    if pre_g1_ext >= 250 and n_half >= 2 and c_half >= 2:
        return "N_FUSION+6G+VHP" if has_vhp else "N_FUSION+6G"

    if seq_len >= 1150 and n_half >= 2 and c_half >= 2 and not has_vhp:
        return "6G+C_FUSION"

    if n_half >= 2 and c_half >= 2:
        return "6G+VHP" if has_vhp else "6G"

    return "TRUNCATED_OR_ATYPICAL"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    rel = PantherRelease(db_path)

    tree = rel.tree(FAMILY_ID)
    aln = rel.alignment(FAMILY_ID)
    seqs_raw = rel.sequences(FAMILY_ID)
    leaves = tree.leaves_below(tree.root)

    seqs: dict[str, str] = {}
    acc_to_an: dict[str, str] = {}
    for an in leaves:
        lid = tree.leaf(an)
        acc_to_an[lid.accession] = an
        long_id = tree.nodes[an].long_id
        if long_id in seqs_raw:
            seqs[an] = seqs_raw[long_id]
        elif an in seqs_raw:
            seqs[an] = seqs_raw[an]
        else:
            seqs[an] = seqs_raw[lid.accession]

    # Map GSN domain column spans and Ca2+ columns
    gsn_an = acc_to_an[GSN_ACC]
    gsn_emb = embed_row(aln[gsn_an], seqs[gsn_an])
    domain_col_spans: dict[str, tuple[int, int]] = {}
    for dname, start_pos, end_pos in GSN_DOMAINS:
        cols = [
            c
            for p in range(start_pos, end_pos + 1)
            if (c := column_of_position(gsn_emb, p)) is not None
        ]
        domain_col_spans[dname] = (min(cols), max(cols))

    ca_site_cols: list[tuple[str, int]] = []
    for sname, pos in GSN_CA_SITES:
        col = column_of_position(gsn_emb, pos)
        if col is None:
            raise RuntimeError(f"Unaligned GSN site {sname} at {pos}")
        ca_site_cols.append((sname, col))

    # Map VIL1 headpiece column span and VHP columns
    vil1_an = acc_to_an[VIL1_ACC]
    vil1_emb = embed_row(aln[vil1_an], seqs[vil1_an])
    vhp_cols = [
        c
        for p in range(VIL1_VHP_RANGE[0], VIL1_VHP_RANGE[1] + 1)
        if (c := column_of_position(vil1_emb, p)) is not None
    ]
    vhp_span = (min(vhp_cols), max(vhp_cols))

    vhp_site_cols: list[tuple[str, int]] = []
    for sname, pos in VIL1_VHP_SITES:
        col = column_of_position(vil1_emb, pos)
        if col is None:
            raise RuntimeError(f"Unaligned VIL1 site {sname} at {pos}")
        vhp_site_cols.append((sname, col))

    # Precompute leaf sets per major clade (first match in MAJOR_CLADES wins: specific -> general)
    clade_leaf_sets: list[tuple[str, set[str]]] = []
    for ptn, cname in MAJOR_CLADES:
        if ptn in tree.an_of:
            clade_leaf_sets.append((cname, set(tree.leaves_below(tree.an_of[ptn]))))

    # Anchor pre-G1 N-terminal extension length at the conserved G1 core beta-strand (GSN N84, col 72),
    # avoiding greedy leader-character matches in unaligned N-terminal LRR or myosin-binding regions.
    g1_core_col = column_of_position(gsn_emb, 84)
    if g1_core_col is None:
        g1_core_col = domain_col_spans["g1"][0]
    g6_end_col = domain_col_spans["g6"][1]

    out_path = here / "survey.tsv"
    fieldnames = [
        "leaf_an",
        "organism",
        "gene_db",
        "gene_id",
        "accession",
        "subfamily",
        "major_clade",
        "seq_length",
        "pre_g1_ext_len",
        "post_g6_ext_len",
        "g1_res",
        "g2_res",
        "g3_res",
        "g4_res",
        "g5_res",
        "g6_res",
        "vhp_res",
        "architecture_class",
        *[s for s, _ in GSN_CA_SITES],
        "g1_ca_acidic",
        "g2_ca_acidic",
        "g4_ca_acidic",
        "g6_ca_acidic",
        "total_ca_acidic",
        *[s for s, _ in VIL1_VHP_SITES],
    ]

    rows_written = 0
    clade_arch_counts: dict[str, Counter[str]] = {}
    clade_ca_summary: dict[str, list[tuple[int, int, int, int, int]]] = {}

    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()

        for an in leaves:
            lid = tree.leaf(an)
            sf = tree.subfamily_of.get(an, "UNASSIGNED")
            seq = seqs[an]
            row = aln[an]
            emb = embed_row(row, seq)

            major_clade = "Unclassified_Root"
            for cname, lset in clade_leaf_sets:
                if an in lset:
                    major_clade = cname
                    break

            # N-terminal pre-G1 core and C-terminal post-G6 extension lengths
            first_core_pos = None
            for col in range(g1_core_col, len(row)):
                if row[col] != "-" and emb[col][0] is not None:
                    first_core_pos = emb[col][0]
                    break
            pre_g1_ext = (first_core_pos - 1) if first_core_pos is not None else 0

            last_g6_pos = None
            for col in range(g6_end_col, -1, -1):
                if row[col] != "-" and emb[col][0] is not None:
                    last_g6_pos = emb[col][0]
                    break
            post_g6_ext = (len(seq) - last_g6_pos) if last_g6_pos is not None else 0

            g_counts: list[int] = []
            domain_vals: dict[str, int] = {}
            for dname, _s, _e in GSN_DOMAINS:
                c0, c1 = domain_col_spans[dname]
                cnt = sum(1 for ch in row[c0 : c1 + 1] if ch != "-")
                g_counts.append(cnt)
                domain_vals[f"{dname}_res"] = cnt

            vhp_res = sum(1 for ch in row[vhp_span[0] : vhp_span[1] + 1] if ch != "-")
            arch = classify_architecture(
                major_clade, len(seq), pre_g1_ext, g_counts, vhp_res
            )

            site_calls: dict[str, str] = {}
            site_aas: dict[str, str] = {}
            for sname, col in ca_site_cols:
                ch = row[col]
                pos = emb[col][0]
                if ch == "-" or pos is None:
                    site_calls[sname] = "-"
                    site_aas[sname] = "-"
                else:
                    site_calls[sname] = f"{ch}{pos}"
                    site_aas[sname] = ch

            vhp_calls: dict[str, str] = {}
            for sname, col in vhp_site_cols:
                ch = row[col]
                pos = emb[col][0]
                vhp_calls[sname] = "-" if (ch == "-" or pos is None) else f"{ch}{pos}"

            g1_ac = sum(1 for s in ("g1_d93", "g1_e124", "g1_d136") if site_aas[s] in ("D", "E"))
            g2_ac = sum(1 for s in ("g2_d214", "g2_e236", "g2_d286") if site_aas[s] in ("D", "E"))
            g4_ac = sum(1 for s in ("g4_d472", "g4_e502", "g4_d514") if site_aas[s] in ("D", "E"))
            g6_ac = sum(1 for s in ("g6_d696", "g6_d697", "g6_e719") if site_aas[s] in ("D", "E"))
            tot_ac = sum(1 for s, _ in GSN_CA_SITES if site_aas[s] in ("D", "E"))

            writer.writerow(
                {
                    "leaf_an": an,
                    "organism": lid.organism,
                    "gene_db": lid.db,
                    "gene_id": lid.gene_id,
                    "accession": lid.accession,
                    "subfamily": sf,
                    "major_clade": major_clade,
                    "seq_length": len(seq),
                    "pre_g1_ext_len": pre_g1_ext,
                    "post_g6_ext_len": post_g6_ext,
                    **domain_vals,
                    "vhp_res": vhp_res,
                    "architecture_class": arch,
                    **site_calls,
                    "g1_ca_acidic": g1_ac,
                    "g2_ca_acidic": g2_ac,
                    "g4_ca_acidic": g4_ac,
                    "g6_ca_acidic": g6_ac,
                    "total_ca_acidic": tot_ac,
                    **vhp_calls,
                }
            )
            rows_written += 1
            clade_arch_counts.setdefault(major_clade, Counter())[arch] += 1
            clade_ca_summary.setdefault(major_clade, []).append(
                (g1_ac, g2_ac, g4_ac, g6_ac, tot_ac)
            )

    print(f"Wrote {rows_written} rows to {out_path}")
    print(f"GSN domain MSA 0-based spans: {domain_col_spans}, VIL1 VHP span: {vhp_span}")
    print(f"GSN Ca2+ MSA cols: {ca_site_cols}")
    print(f"VIL1 VHP MSA cols: {vhp_site_cols}")
    print("\n=== CLADE ARCHITECTURE & CA2+ CONSERVATION SUMMARY ===")
    for ptn, cname in MAJOR_CLADES:
        if cname not in clade_arch_counts:
            continue
        archs = dict(clade_arch_counts[cname])
        vals = clade_ca_summary[cname]
        n = len(vals)
        g1_full = sum(1 for x in vals if x[0] == 3)
        g2_full = sum(1 for x in vals if x[1] == 3)
        g4_full = sum(1 for x in vals if x[2] == 3)
        g6_full = sum(1 for x in vals if x[3] == 3)
        mean_tot = sum(x[4] for x in vals) / n
        print(
            f"{ptn} {cname:38s} | n={n:3d} | arch={archs} "
            f"| G1_3/3={g1_full}/{n} G2_3/3={g2_full}/{n} G4_3/3={g4_full}/{n} G6_3/3={g6_full}/{n} mean_Ca={mean_tot:.1f}/16"
        )


if __name__ == "__main__":
    main()
