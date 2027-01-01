#!/usr/bin/env python3
"""Non-circular sequence and phylogenetic survey of PANTHER family PTHR24350.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (never reads
`PTHR24350-entries.csv`, `PTHR24350-paint.tsv`, or any `*-ai-review.yaml`).
Audits all 319 leaves across the 14 PANTHER 19.0 subfamilies for:
  - Subfamily monophyly vs paraphyly and deepest LCA `PTN` node IDs
  - Full-length protein length, N-terminal regulatory extension length, and
    aligned kinase-core coverage relative to canonical human AURKC (Q9UQB9, 309 aa)
  - Exact 1-based full-length residue identities and coordinates at the conserved
    eukaryotic protein kinase catalytic/regulatory sites mapped from human AURKC:
      * Gly-rich loop G1/G2/G3 (AURKC G50, G52, G55; AURKA G140, G142, G145; AURKB G84, G86, G89)
      * Beta3 VAIK/VALK ATP-orienting Lys (AURKC K72; AURKA K162; AURKB K106)
      * AlphaC-helix salt-bridge Glu (AURKC E91; AURKA E181; AURKB E125)
      * Catalytic loop HRD proton-acceptor Asp (AURKC D166; AURKA D256; AURKB D200)
      * Mg2+-chelating DFG Asp (AURKC D184; AURKA D274; AURKB D218)
      * RxT activation-loop phosphoacceptor Thr/Ser (AURKC T198; AURKA T288; AURKB T232)
  - Identification of truncated gene-model fragments and active-site substitutions
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    embed_row,
    parse_long_id,
)

FAMILY = "PTHR24350"
ANCHOR_ACCESSION = "Q9UQB9"  # Canonical human AURKC (309 aa, sequence version 1)
OUT_DIR = Path(__file__).resolve().parent
SURVEY_TSV = OUT_DIR / "survey.tsv"

# 1-based positions in canonical human AURKC (UniProtKB:Q9UQB9, 309 aa)
ANCHOR_SITES = {
    "gly1": 50,         # G50 in RPLGKGKFGNV (48..58)
    "gly2": 52,         # G52 in RPLGKGKFGNV
    "gly3": 55,         # G55 in RPLGKGKFGNV
    "vaik_lys": 72,     # K72 in VALKVLFK (ATP-binding catalytic Lys)
    "alphac_glu": 91,   # E91 in RREIEIQ (salt bridge to K72)
    "hrd_asp": 166,     # D166 in IHRDIKPEN (catalytic proton acceptor)
    "dfg_asp": 184,     # D184 in KIADFGWSV (Mg2+ chelator)
    "rxt_thr": 198,     # T198 in RKTMCGTLD (activation-loop phosphoacceptor)
    "kd_start": 43,     # D43 start of AURKC protein kinase domain (43..293)
    "kd_end": 293,      # W293 end of AURKC protein kinase domain (43..293)
}


def descendant_leaves(tree, node_an: str) -> set[str]:
    node = tree.nodes[node_an]
    if node.event == "LEAF":
        return {node_an}
    out: set[str] = set()
    for child in node.children:
        out |= descendant_leaves(tree, child)
    return out


def classify_catalytic_status(
    vaik_aa: str,
    alphac_aa: str,
    hrd_aa: str,
    dfg_aa: str,
    rxt_aa: str,
    kd_cov: float,
) -> str:
    core_aas = (vaik_aa, hrd_aa, dfg_aa)
    if "-" in core_aas or kd_cov < 0.70:
        return "TRUNCATED_FRAGMENT"
    if vaik_aa != "K" or hrd_aa != "D" or dfg_aa != "D":
        return "CATALYTIC_SUBSTITUTION"
    if alphac_aa != "E":
        return "ALPHAC_VARIANT"
    if rxt_aa not in ("T", "S"):
        return "ACTIVATION_LOOP_VARIANT"
    return "INTACT"


def main() -> None:
    rel = PantherRelease(DEFAULT_DB)
    tree = rel.tree(FAMILY)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY} not found in {DEFAULT_DB}")
    msa = rel.alignment(FAMILY)
    seqs = rel.sequences(FAMILY)

    # Locate human AURKC anchor leaf and map 1-based positions to alignment columns
    anchor_an = None
    for an, node in tree.nodes.items():
        if node.event == "LEAF" and parse_long_id(node.long_id).accession == ANCHOR_ACCESSION:
            anchor_an = an
            break
    if anchor_an is None:
        raise RuntimeError(f"Anchor {ANCHOR_ACCESSION} not found in {FAMILY}")

    anchor_seq = seqs[tree.nodes[anchor_an].long_id]
    anchor_emb = embed_row(msa[anchor_an], anchor_seq)
    if anchor_emb is None:
        raise RuntimeError(f"Failed to embed {ANCHOR_ACCESSION}")
    pos_to_col = {pos: col for col, (pos, _cert) in enumerate(anchor_emb) if pos > 0}

    site_cols = {name: pos_to_col[pos] for name, pos in ANCHOR_SITES.items()}
    kd_col_start = site_cols["kd_start"]
    kd_col_end = site_cols["kd_end"]
    anchor_kd_cols = [
        c for c in range(kd_col_start, kd_col_end + 1) if msa[anchor_an][c] != "-"
    ]

    rows_out: list[dict[str, str]] = []
    sf_leaves: dict[str, list[str]] = defaultdict(list)
    status_counts: Counter[str] = Counter()
    sf_status_counts: dict[str, Counter[str]] = defaultdict(Counter)
    sf_lengths: dict[str, list[int]] = defaultdict(list)
    sf_nterm: dict[str, list[int]] = defaultdict(list)

    leaf_ans = sorted(
        (an for an, n in tree.nodes.items() if n.event == "LEAF"),
        key=lambda a: int(a[2:]),
    )

    for an in leaf_ans:
        node = tree.nodes[an]
        lid = parse_long_id(node.long_id)
        sf = tree.subfamily_of.get(an, "")
        ptn = tree.ptn_of.get(an, "")
        fseq = seqs.get(node.long_id, "")
        arow = msa[an]
        emb = embed_row(arow, fseq) if fseq else None

        sf_leaves[sf].append(an)
        sf_lengths[sf].append(len(fseq))

        def fmt_site(col_idx: int) -> tuple[str, str]:
            aa = arow[col_idx]
            if aa == "-" or emb is None:
                return aa, "-"
            pos, _ = emb[col_idx]
            return aa, f"{aa}{pos}" if pos > 0 else aa

        g1_aa, g1_tok = fmt_site(site_cols["gly1"])
        g2_aa, g2_tok = fmt_site(site_cols["gly2"])
        g3_aa, g3_tok = fmt_site(site_cols["gly3"])
        k_aa, k_tok = fmt_site(site_cols["vaik_lys"])
        e_aa, e_tok = fmt_site(site_cols["alphac_glu"])
        hrd_aa, hrd_tok = fmt_site(site_cols["hrd_asp"])
        dfg_aa, dfg_tok = fmt_site(site_cols["dfg_asp"])
        rxt_aa, rxt_tok = fmt_site(site_cols["rxt_thr"])

        # Kinase domain aligned coverage & N-terminal extension length
        kd_present = sum(1 for c in anchor_kd_cols if arow[c] != "-")
        kd_cov = kd_present / len(anchor_kd_cols)

        nterm_len = 0
        if emb is not None:
            kd_positions = [emb[c][0] for c in anchor_kd_cols if arow[c] != "-" and emb[c][0] > 0]
            if kd_positions:
                nterm_len = min(kd_positions) - 1
        sf_nterm[sf].append(nterm_len)

        cat_status = classify_catalytic_status(k_aa, e_aa, hrd_aa, dfg_aa, rxt_aa, kd_cov)
        status_counts[cat_status] += 1
        sf_status_counts[sf][cat_status] += 1

        rows_out.append(
            {
                "an_id": an,
                "leaf_ptn": ptn,
                "subfamily": sf,
                "organism": lid.organism,
                "gene_db": lid.db,
                "gene_id": lid.gene_id,
                "uniprot": lid.accession,
                "seq_len": str(len(fseq)),
                "nterm_ext_len": str(nterm_len),
                "kd_coverage": f"{kd_cov:.3f}",
                "gly_loop": f"{g1_tok}/{g2_tok}/{g3_tok}",
                "vaik_lys": k_tok,
                "alphac_glu": e_tok,
                "hrd_asp": hrd_tok,
                "dfg_asp": dfg_tok,
                "rxt_site": rxt_tok,
                "catalytic_status": cat_status,
            }
        )

    fieldnames = [
        "an_id",
        "leaf_ptn",
        "subfamily",
        "organism",
        "gene_db",
        "gene_id",
        "uniprot",
        "seq_len",
        "nterm_ext_len",
        "kd_coverage",
        "gly_loop",
        "vaik_lys",
        "alphac_glu",
        "hrd_asp",
        "dfg_asp",
        "rxt_site",
        "catalytic_status",
    ]
    with SURVEY_TSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows to {SURVEY_TSV}")
    print("Overall catalytic status:", dict(status_counts))
    print("\nSubfamily summary:")
    for sf, leaves in sorted(sf_leaves.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        anc_sets = []
        for lan in leaves:
            ancs = []
            cur = lan
            while cur is not None:
                ancs.append(cur)
                cur = tree.nodes[cur].parent
            anc_sets.append(ancs)
        common = set(anc_sets[0])
        for a in anc_sets[1:]:
            common &= set(a)
        lca = min(common, key=lambda n: len(descendant_leaves(tree, n)))
        dl = descendant_leaves(tree, lca)
        mono = dl == set(leaves)
        med_len = int(median(sf_lengths[sf]))
        med_nt = int(median(sf_nterm[sf]))
        print(
            f"  {sf:16s} n={len(leaves):3d} lca={lca}/{tree.ptn_of.get(lca)} "
            f"mono={str(mono):5s} med_len={med_len:4d} med_nterm={med_nt:3d} "
            f"status={dict(sf_status_counts[sf])}"
        )


if __name__ == "__main__":
    main()
