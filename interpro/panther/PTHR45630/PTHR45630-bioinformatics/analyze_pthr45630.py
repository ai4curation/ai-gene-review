#!/usr/bin/env python3
"""Reproducible sequence, motif, and phylogenetic architecture survey for PANTHER:PTHR45630.

Strictly non-circular: reads ZERO *-goa.tsv files. Uses only:
- interpro/panther/PTHR45630/PTHR45630-entries.csv
- genes/<org>/<gene>/<gene>-uniprot.txt (for sequence version SV & canonical sequence)
- .cache/uniprot_seq/<acc>.{seq,sv} (cached UniProtKB sequences & sequence versions)
- .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and full leaf sequences)
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_families import panther_artifacts
from ai_gene_review.etl.panther_release import (
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

REPO_ROOT = Path(__file__).resolve().parents[4]
FAM_DIR = REPO_ROOT / "interpro" / "panther" / "PTHR45630"
OUT_DIR = FAM_DIR / "PTHR45630-bioinformatics"
SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"

LOCAL_UNIPROT_FILES = {
    "Q9HD20": REPO_ROOT / "genes/human/ATP13A1/ATP13A1-uniprot.txt",
    "Q9NQ11": REPO_ROOT / "genes/human/ATP13A2/ATP13A2-uniprot.txt",
    "Q9H7F0": REPO_ROOT / "genes/human/ATP13A3/ATP13A3-uniprot.txt",
    "Q4VNC1": REPO_ROOT / "genes/human/ATP13A4/ATP13A4-uniprot.txt",
    "Q4VNC0": REPO_ROOT / "genes/human/ATP13A5/ATP13A5-uniprot.txt",
    "P39986": REPO_ROOT / "genes/yeast/SPF1/SPF1-uniprot.txt",
    "Q21286": REPO_ROOT / "genes/worm/catp-5/catp-5-uniprot.txt",
}

DT_SV_RE = re.compile(r"^DT\s+.*,\s+sequence version\s+(\d+)\.", re.MULTILINE)


def parse_uniprot_txt(path: Path) -> tuple[str, int]:
    text = path.read_text(encoding="utf-8")
    m = DT_SV_RE.search(text)
    if not m:
        raise ValueError(f"Could not parse sequence version from {path}")
    sv = int(m.group(1))
    in_sq = False
    seq_parts: list[str] = []
    for line in text.splitlines():
        if line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            seq_parts.append(re.sub(r"[^A-Za-z]", "", line))
    return "".join(seq_parts).upper(), sv


def load_seq_and_sv(acc: str) -> tuple[str, int]:
    if acc in LOCAL_UNIPROT_FILES and LOCAL_UNIPROT_FILES[acc].exists():
        return parse_uniprot_txt(LOCAL_UNIPROT_FILES[acc])
    seq_path = SEQ_CACHE / f"{acc}.seq"
    sv_path = SEQ_CACHE / f"{acc}.sv"
    if seq_path.exists() and sv_path.exists():
        return seq_path.read_text(encoding="utf-8").strip(), int(
            sv_path.read_text(encoding="utf-8").strip()
        )
    raise FileNotFoundError(f"Missing cached sequence/SV for {acc} in {SEQ_CACHE}")


def find_motif_pos(seq: str, regex: str) -> tuple[int | None, str]:
    m = re.search(regex, seq)
    if not m:
        return None, "-"
    return m.start() + 1, m.group(0)


def main() -> None:
    rel = PantherRelease(REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree("PTHR45630")
    assert tree is not None
    msa = rel.alignment("PTHR45630")
    pthr_seqs = rel.sequences("PTHR45630")
    _, indexed_members, _, alternates = panther_artifacts(REPO_ROOT / "interpro" / "panther")

    # Map every accession in tree to AN leaf
    acc_to_an: dict[str, str] = {}
    an_to_full: dict[str, str] = {}
    an_to_emb: dict[str, list[tuple[int, bool]] | None] = {}
    for an, node in tree.nodes.items():
        if node.event != LEAF:
            continue
        lid = parse_long_id(node.long_id)
        if lid.accession:
            acc_to_an[lid.accession] = an
        full_seq = pthr_seqs.get(node.long_id, "")
        an_to_full[an] = full_seq
        row = msa.get(an, "")
        an_to_emb[an] = embed_row(row, full_seq) if (row and full_seq) else None

    # Anchor reference proteins: SPF1 (P39986, P5A) and ATP13A2 (Q9NQ11, P5B)
    spf1_seq, spf1_sv = load_seq_and_sv("P39986")
    atp13a2_seq, atp13a2_sv = load_seq_and_sv("Q9NQ11")
    atp13a1_seq, atp13a1_sv = load_seq_and_sv("Q9HD20")

    spf1_an = acc_to_an["P39986"]
    atp13a2_an = acc_to_an["Q9NQ11"]
    spf1_emb = embed_row(msa[spf1_an], spf1_seq)
    atp13a2_emb = embed_row(msa[atp13a2_an], atp13a2_seq)
    assert spf1_emb is not None and atp13a2_emb is not None

    # Locate exact canonical positions in SPF1 and ATP13A2 and their MSA columns
    key_sites = {
        # Universal P-type catalytic machinery (ATP13A2 Q9NQ11-1 1180 aa numbering)
        "tges_thr": ("Q9NQ11", atp13a2_seq.index("TGES") + 1),
        "dktgt_asp": ("Q9NQ11", atp13a2_seq.index("DKTGT") + 1),
        # TM4 signature PPxLP central residue (position +2 in PPxLP)
        "tm4_ppxlp_x": ("Q9NQ11", atp13a2_seq.index("PPALP") + 3),
        "spf1_ppelp_e": ("P39986", spf1_seq.index("PPELP") + 3),
        "spf1_tm4_e450": ("P39986", spf1_seq.index("PPELP") + 7),
        # ATP13A2 cryo-EM polyamine channel & gating sites (PMID:34715013, PMID:34728622)
        "p5b_tm2_w251": ("Q9NQ11", 251),
        "p5b_tm2_d254": ("Q9NQ11", 254),
        "p5b_tm2_y256": ("Q9NQ11", 256),
        "p5b_tm4_e456": ("Q9NQ11", 456),
        "p5b_tm4_d463": ("Q9NQ11", 463),
        "p5b_tm6_d960": ("Q9NQ11", 960),
        "p5b_tm6_f963": ("Q9NQ11", 963),
        "p5b_tm6_d967": ("Q9NQ11", 967),
        # SPF1 cryo-EM lateral cradle sites (PMID:32973005)
        "p5a_tm2_d215": ("P39986", 215),
        "p5a_tm2_e232": ("P39986", 232),
        "p5a_tm4_d434": ("P39986", 434),
    }

    site_cols: dict[str, int] = {}
    for name, (anchor_acc, pos) in key_sites.items():
        emb = atp13a2_emb if anchor_acc == "Q9NQ11" else spf1_emb
        seq = atp13a2_seq if anchor_acc == "Q9NQ11" else spf1_seq
        col = column_of_position(emb, pos)
        assert col is not None, f"{name} ({anchor_acc}:{pos}={seq[pos - 1]}) not in MSA!"
        site_cols[name] = col

    # Also verify arm-domain insertion length between P-domain (DKTGT) and TM5 (around ATP13A2 ~900)
    # Find MSA column of conserved GDGxND (hinge Mg2+-binding motif at C-end of P-domain) and TM5 start
    gdg_pos_a2 = re.search(r"GDG.ND", atp13a2_seq)
    assert gdg_pos_a2 is not None
    gdg_col = column_of_position(atp13a2_emb, gdg_pos_a2.start() + 1)
    tm6_d960_col = site_cols["p5b_tm6_d960"]
    assert gdg_col is not None

    # Survey all 25 reviewed entries in PTHR45630-entries.csv + key PAINT/subfamily members
    entries = list(csv.DictReader((FAM_DIR / "PTHR45630-entries.csv").open(encoding="utf-8")))
    extra_accs = [
        ("F1MAA4", "Atp13a2", "Rattus norvegicus", "PTHR45630:SF2"),
        ("Q54X63", "DDB_G0279183", "Dictyostelium discoideum", "PTHR45630:SF8"),
        ("Q8I461", "ATPase2", "Plasmodium falciparum", "PTHR45630:SF11"),
        ("Q59Q34", "SPF1", "Candida albicans", "PTHR45630:SF7"),
    ]

    survey_rows: list[dict[str, object]] = []
    seen_accs: set[str] = set()
    for row in entries:
        acc = row["id"]
        seen_accs.add(acc)
        seq, sv = load_seq_and_sv(acc)
        an = acc_to_an.get(acc)
        emb = embed_row(msa[an], seq) if (an and an in msa) else None
        # Fallback if UniProt sequence version differs from PANTHER 19.0 (e.g. Q21286)
        pthr_len = len(an_to_full[an]) if an else None

        def col_res(col: int) -> str:
            if an and an in msa:
                ch = msa[an][col]
                if ch == "-":
                    return "-"
                if emb is not None:
                    p, _ = emb[col]
                    return f"{ch}{p}"
                # Map via PANTHER full sequence snippet onto current UniProt seq
                p_emb = an_to_emb.get(an)
                if p_emb is not None:
                    p_pos, _ = p_emb[col]
                    p_full = an_to_full[an]
                    flank = p_full[max(0, p_pos - 5) : min(len(p_full), p_pos + 4)]
                    idx = seq.find(flank)
                    if idx >= 0:
                        u_pos = idx + (p_pos - max(0, p_pos - 5))
                        return f"{seq[u_pos - 1]}{u_pos}"
                return f"{ch}?"
            return "NA"

        dktgt_pos, _ = find_motif_pos(seq, r"DKTGT[LI]T")
        tges_pos, tges_str = find_motif_pos(seq, r"[TS]GES")
        ppxlp_pos, ppxlp_str = find_motif_pos(seq, r"PP[A-Z][LIVM]P")
        gdg_m = re.search(r"GDG[A-Z]ND", seq)
        gdg_pos = gdg_m.start() + 1 if gdg_m else None

        # Arm-domain gap: distance between GDGxND and TM6 D960-homolog (or P5A TM5/6 region)
        tm6_tok = col_res(tm6_d960_col)
        tm6_pos_m = re.match(r"^[A-Z](\d+)$", tm6_tok)
        post_p_span = (int(tm6_pos_m.group(1)) - gdg_pos) if (tm6_pos_m and gdg_pos) else None

        survey_rows.append(
            {
                "accession": acc,
                "gene": row["gene"] or acc,
                "organism": row["source_tax_name"],
                "subfamily": row["subfamily"],
                "in_panther_index": acc in indexed_members,
                "in_tree": an is not None,
                "sv": sv,
                "uniprot_len": len(seq),
                "panther_len": pthr_len or "-",
                "tges": f"{tges_str}@{tges_pos}" if tges_pos else "-",
                "dktgt_asp": f"D{dktgt_pos}" if dktgt_pos else col_res(site_cols["dktgt_asp"]),
                "tm4_ppxlp": f"{ppxlp_str}@{ppxlp_pos}" if ppxlp_pos else "-",
                "tm4_x_col": col_res(site_cols["tm4_ppxlp_x"]),
                "p5a_e450_col": col_res(site_cols["spf1_tm4_e450"]),
                "p5b_w251": col_res(site_cols["p5b_tm2_w251"]),
                "p5b_d254": col_res(site_cols["p5b_tm2_d254"]),
                "p5b_y256": col_res(site_cols["p5b_tm2_y256"]),
                "p5b_e456": col_res(site_cols["p5b_tm4_e456"]),
                "p5b_d463": col_res(site_cols["p5b_tm4_d463"]),
                "p5b_d960": col_res(site_cols["p5b_tm6_d960"]),
                "p5b_f963": col_res(site_cols["p5b_tm6_f963"]),
                "p5b_d967": col_res(site_cols["p5b_tm6_d967"]),
                "gdgxnd_pos": gdg_pos or "-",
                "gdg_to_tm6_span": post_p_span or "-",
            }
        )

    for acc, gene, org, sf in extra_accs:
        if acc in seen_accs:
            continue
        seq, sv = load_seq_and_sv(acc)
        an = acc_to_an.get(acc)
        emb = embed_row(msa[an], seq) if (an and an in msa) else None
        pthr_len = len(an_to_full[an]) if an else None

        def col_res_extra(col: int) -> str:
            if an and an in msa:
                ch = msa[an][col]
                if ch == "-":
                    return "-"
                if emb is not None:
                    p, _ = emb[col]
                    return f"{ch}{p}"
                return f"{ch}?"
            return "NA"

        dktgt_pos, _ = find_motif_pos(seq, r"DKTGT[LI]T")
        tges_pos, tges_str = find_motif_pos(seq, r"[TS]GES")
        ppxlp_pos, ppxlp_str = find_motif_pos(seq, r"PP[A-Z][LIVM]P")
        gdg_m = re.search(r"GDG[A-Z]ND", seq)
        gdg_pos = gdg_m.start() + 1 if gdg_m else None
        tm6_tok = col_res_extra(tm6_d960_col)
        tm6_pos_m = re.match(r"^[A-Z](\d+)$", tm6_tok)
        post_p_span = (int(tm6_pos_m.group(1)) - gdg_pos) if (tm6_pos_m and gdg_pos) else None
        survey_rows.append(
            {
                "accession": acc,
                "gene": gene,
                "organism": org,
                "subfamily": sf,
                "in_panther_index": acc in indexed_members,
                "in_tree": an is not None,
                "sv": sv,
                "uniprot_len": len(seq),
                "panther_len": pthr_len or "-",
                "tges": f"{tges_str}@{tges_pos}" if tges_pos else "-",
                "dktgt_asp": f"D{dktgt_pos}" if dktgt_pos else col_res_extra(site_cols["dktgt_asp"]),
                "tm4_ppxlp": f"{ppxlp_str}@{ppxlp_pos}" if ppxlp_pos else "-",
                "tm4_x_col": col_res_extra(site_cols["tm4_ppxlp_x"]),
                "p5a_e450_col": col_res_extra(site_cols["spf1_tm4_e450"]),
                "p5b_w251": col_res_extra(site_cols["p5b_tm2_w251"]),
                "p5b_d254": col_res_extra(site_cols["p5b_tm2_d254"]),
                "p5b_y256": col_res_extra(site_cols["p5b_tm2_y256"]),
                "p5b_e456": col_res_extra(site_cols["p5b_tm4_e456"]),
                "p5b_d463": col_res_extra(site_cols["p5b_tm4_d463"]),
                "p5b_d960": col_res_extra(site_cols["p5b_tm6_d960"]),
                "p5b_f963": col_res_extra(site_cols["p5b_tm6_f963"]),
                "p5b_d967": col_res_extra(site_cols["p5b_tm6_d967"]),
                "gdgxnd_pos": gdg_pos or "-",
                "gdg_to_tm6_span": post_p_span or "-",
            }
        )

    # Subfamily-wide statistics across all 322 PANTHER 19.0 leaves
    sf_leaves: dict[str, list[str]] = defaultdict(list)
    for an, node in tree.nodes.items():
        if node.event == LEAF:
            sf_leaves[tree.subfamily_of.get(an, "UNASSIGNED")].append(an)

    sf_stats: dict[str, dict[str, object]] = {}
    non_asp_leaves: list[dict[str, object]] = []
    for sf in sorted(sf_leaves, key=lambda x: int(x.split(":SF")[1]) if ":SF" in x else 999):
        ans = sf_leaves[sf]
        # Compute MRCA of all leaves in subfamily
        mrca_an = ans[0]
        for other_an in ans[1:]:
            mrca_an = tree.mrca(mrca_an, other_an)
        mrca_ptn = tree.ptn_of.get(mrca_an, mrca_an)
        mrca_node = tree.nodes[mrca_an]

        # Indexed member accessions in this subfamily
        idx_accs = []
        all_accs = []
        for an in ans:
            acc = parse_long_id(tree.nodes[an].long_id).accession
            if acc:
                all_accs.append(acc)
                if acc in indexed_members and acc not in alternates:
                    idx_accs.append(acc)

        counts_by_site: dict[str, Counter[str]] = {}
        for sname, col in site_cols.items():
            counts_by_site[sname] = Counter(msa[an][col] for an in ans)

        for an in ans:
            obs_d = msa[an][site_cols["dktgt_asp"]]
            if obs_d != "D":
                lid = parse_long_id(tree.nodes[an].long_id)
                non_asp_leaves.append(
                    {
                        "subfamily": sf,
                        "an": an,
                        "ptn": tree.ptn_of.get(an, ""),
                        "accession": lid.accession,
                        "organism": lid.organism,
                        "in_panther_index": lid.accession in indexed_members,
                        "panther_len": len(an_to_full[an]),
                        "observed_dktgt_col": obs_d,
                    }
                )

        lengths = [len(an_to_full[an]) for an in ans if an_to_full[an]]
        sf_stats[sf] = {
            "leaves": len(ans),
            "mrca_an": mrca_an,
            "mrca_ptn": mrca_ptn,
            "mrca_event": mrca_node.event,
            "mrca_taxon": mrca_node.taxon,
            "mrca_total_leaves_under": sum(
                1 for x in tree.nodes if tree.nodes[x].event == LEAF and tree.is_ancestor(mrca_an, x)
            ),
            "min_len": min(lengths) if lengths else 0,
            "max_len": max(lengths) if lengths else 0,
            "indexed_members": idx_accs,
            "sample_accessions": all_accs[:6],
            "dktgt_asp": dict(counts_by_site["dktgt_asp"]),
            "tges_thr": dict(counts_by_site["tges_thr"]),
            "tm4_ppxlp_x": dict(counts_by_site["tm4_ppxlp_x"]),
            "spf1_tm4_e450": dict(counts_by_site["spf1_tm4_e450"]),
            "p5b_w251": dict(counts_by_site["p5b_tm2_w251"]),
            "p5b_d254": dict(counts_by_site["p5b_tm2_d254"]),
            "p5b_y256": dict(counts_by_site["p5b_tm2_y256"]),
            "p5b_e456": dict(counts_by_site["p5b_tm4_e456"]),
            "p5b_d463": dict(counts_by_site["p5b_tm4_d463"]),
            "p5b_d960": dict(counts_by_site["p5b_tm6_d960"]),
            "p5b_f963": dict(counts_by_site["p5b_tm6_f963"]),
            "p5b_d967": dict(counts_by_site["p5b_tm6_d967"]),
        }

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tsv_path = OUT_DIR / "member_architectures.tsv"
    with tsv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(survey_rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(survey_rows)

    summary_path = OUT_DIR / "survey_summary.json"
    summary_data = {
        "site_msa_columns_0based": site_cols,
        "gdgxnd_msa_column_0based": gdg_col,
        "subfamily_stats": sf_stats,
        "non_asp_dktgt_leaves": non_asp_leaves,
    }
    summary_path.write_text(json.dumps(summary_data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {tsv_path} ({len(survey_rows)} rows) and {summary_path}")


if __name__ == "__main__":
    main()
