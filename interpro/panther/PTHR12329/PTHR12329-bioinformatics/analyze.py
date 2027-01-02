"""Non-circular sequence and motif survey of PANTHER family PTHR12329 (BAG cochaperones).

Reads strictly from the local PANTHER 19.0 release bundle
(`.cache/panther_release/PANTHER19.0.sqlite`) and `PTHR12329-entries.csv`.
Does NOT read GOA, QuickGO, or PAINT annotations.
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row
from ai_gene_review.validation.family_residue_validator import _subfamily_roots

FAMILY_ID = "PTHR12329"
DB_PATH = Path(".cache/panther_release/PANTHER19.0.sqlite")
ENTRIES_CSV = Path("interpro/panther/PTHR12329/PTHR12329-entries.csv")
OUT_DIR = Path("interpro/panther/PTHR12329/PTHR12329-bioinformatics")
OUT_TSV = OUT_DIR / "member_motifs.tsv"

# 0-based MSA match column ranges in PTHR12329 (238 total match columns):
# - UBL beta-grasp region: cols 60..130 (71 columns; Q99933 E149..L223, Q0WUQ1 V67..R140)
# - C-terminal 3-helix BAG bundle: cols 137..220 (84 columns; O95429 S375..K454)
# - Hsp70-NBD-binding alpha2-alpha3 hairpin: cols 175..220 (46 columns; O95429 K407..K454)
UBL_COLS = range(60, 131)
BAG_COLS = range(137, 221)
A2A3_COLS = range(175, 221)

# 0-based MSA columns of the 5 structurally/mutagenically validated Hsp70-NBD contacts
# (anchored on human BAG4 O95429 PDB:1M62 PMID:12058034, human BAG1 Q99933 PDB:1HX1
# PMID:11222862, human BAG5 BD5 Q9UL15 PDB:3A8Y PMID:20223214, and AtBAG1 Q0WUQ1
# PDB:4HWC PMID:23695238):
KEY_SITES: tuple[tuple[str, int, set[str]], ...] = (
    ("a2_glu", 182, {"E", "D"}),      # O95429 E414 / Q99933 E283 / Q9UL15 E400 / Q0WUQ1 E198
    ("a2_asp", 192, {"D", "E"}),      # O95429 D424 / Q99933 D293 / Q9UL15 D410 / Q0WUQ1 D208
    ("a3_arg", 204, {"R", "K"}),      # O95429 R438 / Q99933 R308 / Q9UL15 R424 / Q0WUQ1 R220
    ("a3_basic", 205, {"K", "R"}),    # O95429 K439 / Q99933 K309 / O95817 R481 / Q9UL15 K425
    ("a3_gln", 212, {"Q", "E", "N"}), # O95429 Q446 / Q99933 Q316 / Q9UL15 Q432 / Q0WUQ1 Q228
)

WW_RE = re.compile(r"W[A-Z]{9,13}[FYW]{2,3}[A-Z]{7,10}W[A-Z]{2}P")
IPV_STRICT_RE = re.compile(r"IPV")
ILVPV_RE = re.compile(r"[ILV]PV")
IQ_CAM_RE = re.compile(r"[ILV]Q[^P][AFILVWY]R[^P]{4}[RK]")
# Amphipathic helical bundle repeat upstream of the C-terminal BAG domain
# (captures tandem divergent BAG domains BD1-BD4 in SF2 BAG5, where 4 consecutive
# ~75-85 aa 3-helix bundles precede BD5 in a Pro-poor <7% Pro N-terminal region):
UPSTREAM_BAG_RE = re.compile(
    r"[LIVMF][A-Z]{2,3}[LIVMF][A-Z]{2,4}[LIVMF][A-Z]{4,16}"
    r"[LIVMF][A-Z]{2,3}[LIVMF][A-Z]{2,4}[RKQEDN]"
)

KD_SCALE: dict[str, float] = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}


def max_kd19_with_pos(seq: str) -> tuple[float, int]:
    """Return (max 19-aa Kyte-Doolittle hydropathy, 1-based window start)."""
    if len(seq) < 19:
        score = sum(KD_SCALE.get(c, 0.0) for c in seq) / max(len(seq), 1)
        return round(score, 3), 1
    best = -99.0
    best_pos = 1
    for i in range(len(seq) - 18):
        window = seq[i : i + 19]
        score = sum(KD_SCALE.get(c, 0.0) for c in window) / 19.0
        if score > best:
            best = score
            best_pos = i + 1
    return round(best, 3), best_pos


def has_canonical_ubl(row: str) -> bool:
    """Detect canonical N-terminal ubiquitin-like beta-grasp core in MSA cols 60..130.

    True UBL domains (animal/fungal SF16 BAG1/bag-1/bag101 and plant AtBAG1-4 clades)
    combine moderate-to-high occupancy across cols 60..130, low Pro+Gln composition
    (<0.22, excluding the disordered Pro/Gln-rich N-termini of BAG4 SF10 and stv SF5),
    and the conserved beta3 hydrophobic-aromatic core (cols 90..95) + beta5 hydrophobic
    strand (cols 117..122).
    """
    seg = "".join(row[c] for c in UBL_COLS if row[c] != "-")
    if len(seg) < 35:
        return False
    pq_frac = sum(1 for c in seg if c in ("P", "Q")) / len(seg)
    if pq_frac >= 0.22:
        return False
    b3 = row[90:95]
    b5 = row[117:122]
    b3_hydro = sum(1 for c in b3 if c in "LIVMFYWH") >= 2
    b5_hydro = sum(1 for c in b5 if c in "LIVMFCA") >= 2
    return b3_hydro and b5_hydro


def load_swissprot_entries(csv_path: Path) -> dict[str, dict[str, str]]:
    """Load reviewed UniProt metadata from PTHR12329-entries.csv."""
    out: dict[str, dict[str, str]] = {}
    if not csv_path.exists():
        return out
    with csv_path.open(newline="") as fh:
        for row in csv.DictReader(fh):
            out[row["id"]] = row
    return out


def main() -> None:
    pr = PantherRelease(DB_PATH)
    tree = pr.tree(FAMILY_ID)
    assert tree is not None, f"{FAMILY_ID} not found in {DB_PATH}"
    msa = pr.alignment(FAMILY_ID)
    seqs = pr.sequences(FAMILY_ID)
    sp_entries = load_swissprot_entries(ENTRIES_CSV)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    leaves = tree.leaves_below(tree.root)

    rows_out: list[dict[str, str | int | float]] = []
    sf_counts: Counter[str] = Counter()
    sf_high_cov: Counter[str] = Counter()
    sf_intact_pentad: Counter[str] = Counter()
    sf_strict_eadrkq: Counter[str] = Counter()
    sf_ubl: Counter[str] = Counter()
    sf_ww: Counter[str] = Counter()
    sf_ipv2: Counter[str] = Counter()
    sf_tandem_bag: Counter[str] = Counter()
    sf_cterm_tm: Counter[str] = Counter()
    site_counts_all: dict[str, Counter[str]] = defaultdict(Counter)
    site_counts_high_cov: dict[str, Counter[str]] = defaultdict(Counter)

    for an in leaves:
        node = tree.nodes[an]
        leaf = tree.leaf(an)
        acc = leaf.accession
        sf = tree.subfamily_of.get(an, "")
        sf_counts[sf] += 1

        row = msa[an]
        full = seqs.get(node.long_id, "")
        emb = embed_row(row, full) if full else None

        bag_cov = sum(1 for c in BAG_COLS if row[c] != "-") / len(BAG_COLS)
        a2a3_cov = sum(1 for c in A2A3_COLS if row[c] != "-") / len(A2A3_COLS)
        high_cov = a2a3_cov >= 0.80
        if high_cov:
            sf_high_cov[sf] += 1

        site_vals: dict[str, str] = {}
        intact_count = 0
        strict_canonical = True
        canonical_map = {
            "a2_glu": {"E"},
            "a2_asp": {"D"},
            "a3_arg": {"R"},
            "a3_basic": {"K", "R"},
            "a3_gln": {"Q"},
        }

        for name, col, allowed in KEY_SITES:
            ch = row[col]
            pos = emb[col][0] if (emb is not None and ch != "-") else 0
            site_vals[f"{name}_aa"] = ch
            site_vals[f"{name}_pos"] = str(pos) if pos > 0 else "-"
            site_counts_all[name][ch] += 1
            if high_cov:
                site_counts_high_cov[name][ch] += 1
            if ch in allowed:
                intact_count += 1
            if ch not in canonical_map[name]:
                strict_canonical = False

        if high_cov and intact_count == len(KEY_SITES):
            sf_intact_pentad[sf] += 1
        if high_cov and strict_canonical:
            sf_strict_eadrkq[sf] += 1

        ubl = has_canonical_ubl(row)
        if ubl:
            sf_ubl[sf] += 1

        # Scan N-terminal accessory region upstream of the C-terminal BAG bundle.
        # Helix alpha1 of the C-terminal BAG bundle begins ~35-40 aa upstream of a2_glu;
        # anchoring on a2_glu avoids truncation when PANTHER scatters isolated N-terminal
        # residues into upstream match columns.
        a2_pos_int = int(site_vals["a2_glu_pos"]) if site_vals["a2_glu_pos"] != "-" else 0
        bag_start_pos = max(1, a2_pos_int - 42) if a2_pos_int > 45 else max(0, len(full) - 90)
        nterm = full[:bag_start_pos]

        ww_hits = [f"{m.start() + 1}-{m.end()}" for m in WW_RE.finditer(nterm)]
        ipv_strict = [f"{m.start() + 1}:{m.group()}" for m in IPV_STRICT_RE.finditer(nterm)]
        ilvpv_hits = [f"{m.start() + 1}:{m.group()}" for m in ILVPV_RE.finditer(nterm)]
        iq_hits = [f"{m.start() + 1}:{m.group()}" for m in IQ_CAM_RE.finditer(full)]
        # Non-overlapping upstream amphipathic helical bundle repeats in Pro-poor (<7% P) N-termini
        nterm_pro_frac = nterm.count("P") / max(len(nterm), 1)
        upstream_bags = (
            len(UPSTREAM_BAG_RE.findall(nterm))
            if (not ubl and len(nterm) >= 250 and nterm_pro_frac < 0.07)
            else 0
        )

        if ww_hits:
            sf_ww[sf] += 1
        if len(ilvpv_hits) >= 2:
            sf_ipv2[sf] += 1
        if upstream_bags >= 3:
            sf_tandem_bag[sf] += 1

        kd19, kd19_pos = max_kd19_with_pos(full)
        cterm_tm = kd19 >= 1.8 and kd19_pos >= max(1, len(full) - 45)
        if cterm_tm:
            sf_cterm_tm[sf] += 1

        sp_gene = sp_entries.get(acc, {}).get("gene", "")
        rows_out.append(
            {
                "an": an,
                "ptn": tree.ptn_of.get(an, ""),
                "accession": acc,
                "organism": leaf.organism,
                "gene_id": f"{leaf.db}:{leaf.gene_id}",
                "swissprot_gene": sp_gene,
                "reviewed": "yes" if acc in sp_entries else "no",
                "subfamily": sf,
                "seq_len": len(full),
                "bag_cov": f"{bag_cov:.3f}",
                "a2a3_cov": f"{a2a3_cov:.3f}",
                "high_cov": "yes" if high_cov else "no",
                "a2_glu": f"{site_vals['a2_glu_aa']}{site_vals['a2_glu_pos']}",
                "a2_asp": f"{site_vals['a2_asp_aa']}{site_vals['a2_asp_pos']}",
                "a3_arg": f"{site_vals['a3_arg_aa']}{site_vals['a3_arg_pos']}",
                "a3_basic": f"{site_vals['a3_basic_aa']}{site_vals['a3_basic_pos']}",
                "a3_gln": f"{site_vals['a3_gln_aa']}{site_vals['a3_gln_pos']}",
                "intact_pentad_count": intact_count,
                "strict_EDRKQ": "yes" if strict_canonical else "no",
                "has_ubl": "yes" if ubl else "no",
                "has_ww": ";".join(ww_hits) if ww_hits else "no",
                "nterm_ipv": ";".join(ipv_strict) if ipv_strict else "no",
                "nterm_ilvpv": ";".join(ilvpv_hits) if ilvpv_hits else "no",
                "upstream_bag_repeats": upstream_bags,
                "iq_cam": ";".join(iq_hits) if iq_hits else "no",
                "max_kd19": f"{kd19:.3f}",
                "max_kd19_pos": kd19_pos,
                "cterm_tm": "yes" if cterm_tm else "no",
            }
        )

    fieldnames = list(rows_out[0].keys())
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    total = len(rows_out)
    n_high = sum(1 for r in rows_out if r["high_cov"] == "yes")
    n_low = total - n_high
    print(f"Total leaves: {total} | high_cov (a2a3_cov >= 0.80): {n_high} | low_cov (<0.80): {n_low}")
    print("\n=== RESIDUE CONSERVATION (ALL 356 vs HIGH-COV) ===")
    for name, col, _ in KEY_SITES:
        top_all = site_counts_all[name].most_common(6)
        top_hc = site_counts_high_cov[name].most_common(6)
        print(f"  {name:10s} (col {col}): all={top_all} | high_cov({n_high})={top_hc}")

    print("\n=== SUBFAMILY SUMMARY ===")
    for sf in sorted(sf_counts):
        roots = _subfamily_roots(tree, sf)
        root_ptn = f"PANTHER:{tree.ptn_of.get(roots[0], roots[0])}" if len(roots) == 1 else "MULTI"
        print(
            f"  {sf:16s} | root={root_ptn:22s} | n={sf_counts[sf]:3d} | hc={sf_high_cov[sf]:3d} | "
            f"strict_EDRKQ={sf_strict_eadrkq[sf]:3d} | pentad={sf_intact_pentad[sf]:3d} | "
            f"ubl={sf_ubl[sf]:3d} | ww={sf_ww[sf]:2d} | ilvpv>=2={sf_ipv2[sf]:2d} | "
            f"tandem_bag={sf_tandem_bag[sf]:2d} | cterm_tm={sf_cterm_tm[sf]:2d}"
        )

    print("\n=== LOW-COVERAGE LEAVES (a2a3_cov < 0.80) ===")
    for r in rows_out:
        if r["high_cov"] == "no":
            print(
                f"  {r['accession']:10s} ({r['organism']:6s}, {r['subfamily']}, len={r['seq_len']}, "
                f"a2a3_cov={r['a2a3_cov']}): {r['a2_glu']} {r['a2_asp']} {r['a3_arg']} {r['a3_basic']} {r['a3_gln']}"
            )

    print("\n=== HIGH-COVERAGE LEAVES DIVERGING FROM STRICT E-D-R-[KR]-Q ===")
    for r in rows_out:
        if r["high_cov"] == "yes" and r["strict_EDRKQ"] == "no":
            print(
                f"  {r['accession']:10s} ({r['organism']:6s}, {r['subfamily']}, rev={r['reviewed']}): "
                f"{r['a2_glu']} {r['a2_asp']} {r['a3_arg']} {r['a3_basic']} {r['a3_gln']}"
            )

    print("\n=== IQ MOTIF HITS & C-TERM TM HITS ===")
    for r in rows_out:
        if r["iq_cam"] != "no" or r["cterm_tm"] == "yes":
            print(
                f"  {r['accession']:10s} ({r['organism']:6s}, {r['subfamily']}, gene={r['swissprot_gene']}): "
                f"iq={r['iq_cam']}, max_kd19={r['max_kd19']}@{r['max_kd19_pos']}/{r['seq_len']}, cterm_tm={r['cterm_tm']}"
            )


if __name__ == "__main__":
    main()
