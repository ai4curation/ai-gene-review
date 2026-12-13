#!/usr/bin/env python3
"""Non-circular sequence, motif, domain-insertion, and tree survey of PANTHER:PTHR12866.

Surveys:
1. All 182 leaves and internal PTN nodes in the PANTHER 19.0 PTHR12866 tree and MSA
   (SF2 ATG3, SF11 Brassica ATG3-like, SF5 non-chordate ATG10, SF10 Caenorhabditis paralogs).
2. All 46 reviewed Swiss-Prot entries in PTHR12866-entries.csv plus key non-Swiss-Prot
   reviewed/control accessions against live UniProtKB sequences (cached in .cache/uniprot_seq).
3. Quantifies:
   - Catalytic E2 HPC motif (Q9NT62 His262-Pro263-Cys264; MSA 0-based cols 199-200-201)
   - Allosteric catalytic Thr (Q9NT62 Thr244; MSA col 182) and adjacent Lys243 (MSA col 181)
   - Flexible Region (FR) insertion length between core beta2 (MSA col 65) and KT/beta3 (MSA col 181)
   - N-terminal amphipathic helix extension upstream of core beta1 (MSA col 24) and Eisenberg
     alpha-helical hydrophobic moment mu_H (window 18 aa)
   - Viridiplantae and Caenorhabditis clade PTN node IDs for PAINT propagation audit.
"""

from __future__ import annotations

import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)
from ai_gene_review.validation.family_residue_validator import (
    InactiveEntryError,
    SequenceCache,
)

# Eisenberg consensus hydrophobicity scale for amphipathic helix moment
EISENBERG = {
    "I": 1.38, "F": 1.19, "V": 1.08, "L": 1.06, "W": 0.81,
    "M": 0.64, "A": 0.62, "G": 0.48, "C": 0.29, "Y": 0.26,
    "P": 0.12, "T": -0.05, "S": -0.18, "H": -0.40, "E": -0.74,
    "N": -0.78, "Q": -0.85, "D": -0.90, "K": -1.50, "R": -2.53,
}


def hydrophobic_moment(seq: str, angle_deg: float = 100.0) -> float:
    """Compute Eisenberg mean hydrophobic moment for an alpha-helical segment."""
    if not seq:
        return 0.0
    rad = math.radians(angle_deg)
    sum_cos = 0.0
    sum_sin = 0.0
    n = 0
    for i, aa in enumerate(seq):
        if aa in EISENBERG:
            h = EISENBERG[aa]
            sum_cos += h * math.cos(i * rad)
            sum_sin += h * math.sin(i * rad)
            n += 1
    if n == 0:
        return 0.0
    return math.hypot(sum_cos, sum_sin) / n


def max_nterm_mu_h(seq: str, max_end: int = 30, win: int = 18) -> tuple[float, str]:
    sub = seq[:max_end]
    if len(sub) < win:
        return round(hydrophobic_moment(sub), 3), f"1-{sub}-{len(sub)}"
    best_mu = -1.0
    best_win = ""
    for start in range(0, len(sub) - win + 1):
        seg = sub[start : start + win]
        mu = hydrophobic_moment(seg)
        if mu > best_mu:
            best_mu = mu
            best_win = f"{start + 1}-{seg}-{start + win}"
    return round(best_mu, 3), best_win


def window_str(seq: str, pos1: int, flank: int = 3) -> str:
    """Return 1-based start-SEQ-end window around 1-based pos1, verified against seq."""
    if pos1 <= 0 or pos1 > len(seq):
        return "-"
    s = max(1, pos1 - flank)
    e = min(len(seq), pos1 + flank)
    sub = seq[s - 1 : e]
    assert seq[s - 1 : e] == sub
    return f"{s}-{sub}-{e}"


def main() -> None:
    repo = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent
    pr = PantherRelease()
    tree = pr.tree("PTHR12866")
    seqs = pr.sequences("PTHR12866")
    aln = pr.alignment("PTHR12866")

    # Anchor on human Q9NT62 in PANTHER MSA
    human_an = tree.find_leaf("UniProtKB:Q9NT62")
    assert human_an is not None
    human_long = tree.nodes[human_an].long_id
    h_seq = seqs.get(human_long) or seqs[human_an]
    h_row = aln.get(human_an) or aln[human_long]
    h_emb = embed_row(h_row, h_seq)
    assert h_emb is not None

    col_beta1 = column_of_position(h_emb, 32)   # start of E2 core beta1 in human ATG3
    col_beta2 = column_of_position(h_emb, 75)   # end of core beta2 before FR insertion
    col_beta3 = column_of_position(h_emb, 196)  # start of conserved post-FR beta3 (Q196)
    col_lys = column_of_position(h_emb, 243)    # Lys243 auto-conjugation site
    col_thr = column_of_position(h_emb, 244)    # Thr244 allosteric catalytic residue
    col_his = column_of_position(h_emb, 262)    # His262 of HPC
    col_pro = column_of_position(h_emb, 263)    # Pro263 of HPC
    col_cys = column_of_position(h_emb, 264)    # Cys264 catalytic cysteine
    assert all(c is not None for c in [col_beta1, col_beta2, col_beta3, col_lys, col_thr, col_his, col_pro, col_cys])

    print(
        f"Anchor human Q9NT62 ({human_an}, {tree.ptn_of.get(human_an)}) MSA columns (0-based): "
        f"beta1(32)={col_beta1}, beta2(75)={col_beta2}, beta3(196)={col_beta3}, "
        f"K243={col_lys}, T244={col_thr}, H262={col_his}, P263={col_pro}, C264={col_cys}"
    )

    # Walk PANTHER 19.0 internal nodes directly from FamilyTree
    print("\n=== Key Internal PTN Nodes ===")
    for an, node in sorted(tree.nodes.items(), key=lambda kv: int(kv[0][2:]) if kv[0][2:].isdigit() else 999999):
        if tree.is_leaf(an):
            continue
        ptn = tree.ptn_of.get(an, "")
        lbl = node.taxon or ""
        leaves_here = tree.leaves_below(an)
        sfs_here = Counter(tree.subfamily_of.get(lf, "?") for lf in leaves_here)
        if (
            ptn in {"PTN000305307", "PTN000305308", "PTN001767506", "PTN007594750", "PTN004390441", "PTN007594771", "PTN008543524"}
            or lbl in {"Eukaryota", "Bikonts", "Viridiplantae", "Bryophyta-Tracheophyta", "Mesangiospermae", "Brassicales", "Brassicaceae", "Metazoa", "Chordata", "Fungi", "Saccharomycetales", "Caenorhabditis", "Alveolata", "Amoebozoa"}
        ):
            print(
                f"  {ptn} ({an}) | event={node.event} | taxon={lbl or '-'} | "
                f"leaves={len(leaves_here)} | subfamilies={dict(sfs_here)}"
            )

    # Analyze all 182 PANTHER 19.0 leaves
    leaf_stats = defaultdict(Counter)
    panther_leaf_by_acc = {}
    fr_spans_by_sf = defaultdict(list)
    lengths_by_sf = defaultdict(list)
    mu_by_sf = defaultdict(list)
    non_hpc_leaves = []

    for an in tree.leaves_below(tree.root):
        node = tree.nodes[an]
        lid = tree.leaf(an)
        acc = lid.accession
        sf = tree.subfamily_of.get(an, "UNKNOWN")
        ptn = tree.ptn_of.get(an, "")
        s = seqs.get(node.long_id) or seqs.get(an, "")
        r = aln.get(an) or aln.get(node.long_id, "")
        emb = embed_row(r, s) if (r and s) else None

        c_pos = emb[col_cys][0] if emb and col_cys < len(emb) else 0
        h_pos = emb[col_his][0] if emb and col_his < len(emb) else 0
        p_pos = emb[col_pro][0] if emb and col_pro < len(emb) else 0
        t_pos = emb[col_thr][0] if emb and col_thr < len(emb) else 0
        k_pos = emb[col_lys][0] if emb and col_lys < len(emb) else 0
        b1_pos = emb[col_beta1][0] if emb and col_beta1 < len(emb) else 0
        b2_pos = emb[col_beta2][0] if emb and col_beta2 < len(emb) else 0
        b3_pos = emb[col_beta3][0] if emb and col_beta3 < len(emb) else 0

        c_aa = s[c_pos - 1] if c_pos > 0 else "-"
        t_aa = s[t_pos - 1] if t_pos > 0 else "-"
        k_aa = s[k_pos - 1] if k_pos > 0 else "-"
        triad = (
            (s[h_pos - 1] if h_pos > 0 else "-")
            + (s[p_pos - 1] if p_pos > 0 else "-")
            + c_aa
        )
        fr_span = (k_pos - b2_pos) if (k_pos > 0 and b2_pos > 0) else -1
        pre_b3_len = (b3_pos - 1) if b3_pos > 0 else -1
        nterm_len = (b1_pos - 1) if b1_pos > 0 else -1
        mu_h, _ = max_nterm_mu_h(s)

        panther_leaf_by_acc[acc] = {
            "an": an,
            "long_id": node.long_id,
            "org": lid.organism,
            "ptn": ptn,
            "sf": sf,
            "panther_len": len(s),
            "panther_seq": s,
            "c_pos": c_pos,
            "c_aa": c_aa,
            "triad": triad,
            "t_pos": t_pos,
            "t_aa": t_aa,
            "k_pos": k_pos,
            "k_aa": k_aa,
            "fr_span": fr_span,
            "pre_b3_len": pre_b3_len,
            "nterm_len": nterm_len,
            "mu_h": mu_h,
        }
        leaf_stats[sf]["total"] += 1
        leaf_stats[sf][f"Cys={c_aa}"] += 1
        leaf_stats[sf][f"triad={triad}"] += 1
        leaf_stats[sf][f"Thr={t_aa == 'T'}"] += 1
        leaf_stats[sf][f"Lys={k_aa == 'K'}"] += 1
        lengths_by_sf[sf].append(len(s))
        mu_by_sf[sf].append(mu_h)
        if fr_span >= 0:
            fr_spans_by_sf[sf].append(fr_span)
        if c_aa != "C":
            non_hpc_leaves.append((sf, an, ptn, lid.organism, acc, len(s), triad, c_pos))

    print("\n=== PANTHER 19.0 Leaf Summary by Subfamily (N=182) ===")
    for sf in sorted(leaf_stats):
        lens = sorted(lengths_by_sf[sf])
        frs = sorted(fr_spans_by_sf[sf])
        mus = sorted(mu_by_sf[sf])
        med_len = lens[len(lens) // 2]
        med_fr = frs[len(frs) // 2] if frs else -1
        med_mu = mus[len(mus) // 2]
        print(
            f"  {sf}: {dict(leaf_stats[sf])} | "
            f"len={min(lens)}..{max(lens)} (med {med_len}) | "
            f"FR_span={min(frs) if frs else '-'}..{max(frs) if frs else '-'} (med {med_fr}) | "
            f"median_nterm_muH={med_mu}"
        )

    print("\n=== Leaves lacking catalytic Cys at MSA col 201 ===")
    for item in non_hpc_leaves:
        print(" ", item)

    # Load all 46 Swiss-Prot entries + key reviewed/control non-Swiss-Prot entries
    entries_csv = list(
        csv.DictReader((repo / "interpro/panther/PTHR12866/PTHR12866-entries.csv").open())
    )
    extra_controls = [
        {"id": "Q9VVS6", "gene": "Atg3", "source_tax_name": "Drosophila melanogaster", "subfamily": "PTHR12866:SF2", "entry_type": "SwissProt_reviewed_target"},
        {"id": "Q9N369", "gene": "atg-3", "source_tax_name": "Caenorhabditis elegans", "subfamily": "PTHR12866:SF2", "entry_type": "SwissProt_reviewed_member"},
        {"id": "Q8VZ52", "gene": "ATG10", "source_tax_name": "Arabidopsis thaliana", "subfamily": "PTHR12866:SF5", "entry_type": "SwissProt_SF5_control"},
        {"id": "Q55EL2", "gene": "atg10", "source_tax_name": "Dictyostelium discoideum", "subfamily": "PTHR12866:SF5", "entry_type": "SwissProt_SF5_control"},
        {"id": "Q4V6A8", "gene": "Atg10", "source_tax_name": "Drosophila melanogaster", "subfamily": "PTHR12866:SF5", "entry_type": "TrEMBL_reviewed_target"},
        {"id": "A0A3Q2L0A4", "gene": "ATG3", "source_tax_name": "Equus caballus", "subfamily": "PTHR12866:SF2", "entry_type": "TrEMBL_reviewed_member"},
        {"id": "A0A9L0IHI0", "gene": "ATG3", "source_tax_name": "Equus asinus", "subfamily": "PTHR12866:SF2", "entry_type": "TrEMBL_reviewed_member"},
        {"id": "A0A9L0J149", "gene": "ATG3", "source_tax_name": "Equus asinus", "subfamily": "PTHR12866:SF2", "entry_type": "TrEMBL_reviewed_member"},
        {"id": "Q18991", "gene": "atg-10", "source_tax_name": "Caenorhabditis elegans", "subfamily": "PTHR12866:SF5", "entry_type": "TrEMBL_SF5_control"},
        {"id": "Q18995", "gene": "D2085.7", "source_tax_name": "Caenorhabditis elegans", "subfamily": "PTHR12866:SF10", "entry_type": "TrEMBL_SF10_control"},
        {"id": "A8WNQ2", "gene": "CBG00516", "source_tax_name": "Caenorhabditis briggsae", "subfamily": "PTHR12866:SF10", "entry_type": "TrEMBL_SF10_control"},
        {"id": "A0A078FHY9", "gene": "BnaA09g08620D", "source_tax_name": "Brassica napus", "subfamily": "PTHR12866:SF11", "entry_type": "TrEMBL_SF11_intact"},
        {"id": "A0A078F6F4", "gene": "BnaC06g16160D", "source_tax_name": "Brassica napus", "subfamily": "PTHR12866:SF11", "entry_type": "TrEMBL_SF11_truncated"},
        {"id": "A0A078GHT4", "gene": "BnaA07g17420D", "source_tax_name": "Brassica napus", "subfamily": "PTHR12866:SF11", "entry_type": "TrEMBL_SF11_truncated"},
    ]

    seen_ids = {r["id"] for r in entries_csv}
    all_records = list(entries_csv) + [e for e in extra_controls if e["id"] not in seen_ids]

    cache = SequenceCache(repo / ".cache/uniprot_seq")
    out_rows = []

    for rec in all_records:
        acc = rec["id"]
        sf = rec["subfamily"]
        try:
            u_seq = cache.get(acc)
            sv = cache.sequence_version(acc)
            active = True
        except InactiveEntryError as ie:
            u_seq = ""
            sv = 0
            active = False
            print(f"WARNING inactive: {acc}: {ie}")

        pleaf = panther_leaf_by_acc.get(acc)
        if pleaf and pleaf["panther_seq"] == u_seq:
            c_pos = pleaf["c_pos"]
            t_pos = pleaf["t_pos"]
            k_pos = pleaf["k_pos"]
            fr_span = pleaf["fr_span"]
            pre_b3_len = pleaf["pre_b3_len"]
            nterm_len = pleaf["nterm_len"]
            ptn = pleaf["ptn"]
        else:
            ptn = pleaf["ptn"] if pleaf else "-"
            m_hpc = list(re.finditer(r"HPC", u_seq))
            if m_hpc:
                m = m_hpc[-1]
                c_pos = m.start() + 3
                t_pos = 0
                k_pos = 0
                if sf == "PTHR12866:SF2":
                    for cand_t in range(c_pos - 22, c_pos - 18):
                        if 1 <= cand_t <= len(u_seq) and u_seq[cand_t - 1] == "T":
                            t_pos = cand_t
                            k_pos = cand_t - 1
                            break
                else:
                    t_pos = max(0, c_pos - 19)
                    k_pos = max(0, c_pos - 20)
                pre_b3_len = max(0, c_pos - 69)
            else:
                c_pos = 0
                t_pos = 0
                k_pos = 0
                pre_b3_len = -1
            fr_span = -1
            nterm_len = -1

        c_aa = u_seq[c_pos - 1] if (u_seq and c_pos > 0) else "-"
        c_win = window_str(u_seq, c_pos, flank=3) if u_seq else "-"
        t_aa = u_seq[t_pos - 1] if (u_seq and t_pos > 0) else "-"
        t_win = window_str(u_seq, t_pos, flank=3) if u_seq else "-"
        k_aa = u_seq[k_pos - 1] if (u_seq and k_pos > 0) else "-"
        mu_h, mu_win = max_nterm_mu_h(u_seq) if u_seq else (0.0, "-")

        out_rows.append({
            "accession": acc,
            "gene": rec.get("gene", ""),
            "organism": rec.get("source_tax_name", ""),
            "subfamily": sf,
            "record_group": "SwissProt" if rec.get("entry_type") == "protein" else rec.get("entry_type", ""),
            "panther_leaf_ptn": ptn,
            "uniprot_active": active,
            "sequence_version": sv,
            "length": len(u_seq),
            "catalytic_pos": c_pos if c_pos > 0 else "-",
            "catalytic_aa": c_aa,
            "catalytic_window": c_win,
            "allosteric_pos": t_pos if t_pos > 0 else "-",
            "allosteric_aa": t_aa,
            "allosteric_window": t_win,
            "autoconj_lys_pos": k_pos if k_pos > 0 else "-",
            "autoconj_lys_aa": k_aa,
            "pre_beta3_aa": pre_b3_len if pre_b3_len >= 0 else "-",
            "fr_span_aa": fr_span if fr_span >= 0 else "-",
            "nterm_ext_aa": nterm_len if nterm_len >= 0 else "-",
            "nterm_mu_H": mu_h,
            "nterm_helix_window": mu_win,
        })

    tsv_path = out_dir / "member_architectures.tsv"
    with tsv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"\nWrote {len(out_rows)} rows to {tsv_path}")
    print("\n=== Spot-Check Key Members (Live UniProt Verified) ===")
    spot = {
        "Q9NT62", "Q9CPX6", "A0A3Q2L0A4", "A0A9L0IHI0", "A0A9L0J149",
        "Q9VVS6", "Q9N369", "P40344", "O43035", "Q0WWQ1", "Q550A8", "A0A7J6JYH3",
        "Q4V6A8", "Q18991", "Q5AEI2", "Q6BJP0", "Q8VZ52", "Q55EL2",
        "Q18995", "A8WNQ2", "A0A078FHY9", "A0A078F6F4", "A0A078GHT4",
    }
    for r in out_rows:
        if r["accession"] in spot:
            print(
                f"  {r['accession']:10s} | {r['subfamily']:13s} | SV={r['sequence_version']} | "
                f"len={r['length']:3d} | Cys={r['catalytic_aa']}@{r['catalytic_pos']} ({r['catalytic_window']}) | "
                f"Thr={r['allosteric_aa']}@{r['allosteric_pos']} ({r['allosteric_window']}) | "
                f"Lys={r['autoconj_lys_aa']}@{r['autoconj_lys_pos']} | preB3={r['pre_beta3_aa']} | nterm={r['nterm_ext_aa']}"
            )


if __name__ == "__main__":
    main()
