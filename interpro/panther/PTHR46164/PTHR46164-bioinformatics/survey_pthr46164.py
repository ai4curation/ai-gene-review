"""Non-circular sequence, domain, transmembrane, and MSA architecture survey for PANTHER:PTHR46164.

Inputs (strictly GO-free):
  - interpro/panther/PTHR46164/PTHR46164-entries.csv (8 reviewed Swiss-Prot entries)
  - .cache/panther/panther-members-19.0.tsv (25 indexed PANTHER 19.0 reference-proteome rows)
  - .cache/panther_release/PANTHER19.0.sqlite (54 tree leaves, 660-column family MSA, full sequences)
  - .cache/uniprot_seq/*.seq (current UniProtKB sequences for indexed accessions)
  - genes/*/*/*-uniprot.txt (local UniProt FT DOMAIN / TRANSMEM / SITE / CARBOHYD / DISULFID lines)

Outputs:
  - interpro/panther/PTHR46164/PTHR46164-bioinformatics/member_architectures.tsv
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    LEAF,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)
from ai_gene_review.validation.family_residue_validator import SequenceCache

# Kyte-Doolittle hydropathy scale (Kyte & Doolittle 1982) for 19-residue TM window scanning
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

# Full-sequence regexes (independent of MSA column placement)
BZIP_BASIC_RE = re.compile(r"N[A-Z][A-Z][ASCR][A-Z][A-Z][CS]R")
VN8_TAD_RE = re.compile(r"[DN]F[DN]L[DN]L[MV]P")
S1P_JUXTA_RE = re.compile(r"R[A-Z]{2}[LR]")

UNIPROT_TXT_PATHS: dict[str, str] = {
    "P18850": "genes/human/ATF6/ATF6-uniprot.txt",
    "Q99941": "genes/human/ATF6B/ATF6B-uniprot.txt",
    "F6VAN0": "genes/mouse/Atf6/Atf6-uniprot.txt",
    "O35451": "genes/mouse/Atf6b/Atf6b-uniprot.txt",
    "Q8SX87": "genes/DROME/Atf6/Atf6-uniprot.txt",
    "Q20435": "genes/worm/atf-6/atf-6-uniprot.txt",
    "Q54Q90": "genes/DICDI/bzpL/bzpL-uniprot.txt",
    "Q54WU0": "genes/DICDI/bzpC/bzpC-uniprot.txt",
}


def parse_uniprot_ft(txt_path: Path) -> dict[str, str]:
    """Extract non-GO sequence features (DOMAIN, TRANSMEM, SITE, CARBOHYD) from local UniProt flatfiles."""
    if not txt_path.exists():
        return {"ft_bzip": "", "ft_transmem": "", "ft_sites": "", "ft_nglyco_count": "0"}
    bzip_spans: list[str] = []
    tm_spans: list[str] = []
    sites: list[str] = []
    nglyco = 0
    lines = txt_path.read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("FT   DOMAIN"):
            coords = line.split()[-1]
            note = ""
            j = i + 1
            while j < len(lines) and lines[j].startswith("FT                   "):
                note += " " + lines[j].strip()[3:].strip()
                j += 1
            if "bzip" in note.lower():
                bzip_spans.append(coords)
            i = j
            continue
        if line.startswith("FT   TRANSMEM"):
            tm_spans.append(line.split()[-1])
        elif line.startswith("FT   SITE"):
            sites.append(line.split()[-1])
        elif line.startswith("FT   CARBOHYD"):
            coords = line.split()[-1]
            j = i + 1
            note = ""
            while j < len(lines) and lines[j].startswith("FT                   "):
                note += " " + lines[j].strip()[3:].strip()
                j += 1
            if "N-linked" in note:
                nglyco += 1
            i = j
            continue
        i += 1
    return {
        "ft_bzip": ";".join(bzip_spans) or "none",
        "ft_transmem": ";".join(tm_spans) or "none",
        "ft_sites": ";".join(sites) or "none",
        "ft_nglyco_count": str(nglyco),
    }


def max_kd_window_after(seq: str, start_1based: int, window: int = 19) -> tuple[float, int, int, str]:
    """Return (max_mean_kd, win_start_1based, win_end_1based, peptide) over seq[start_1based-1:]."""
    idx0 = max(0, start_1based - 1)
    if len(seq) - idx0 < window:
        return (-9.9, 0, 0, "")
    best_kd = -9.9
    best_pos = 0
    best_pep = ""
    for i in range(idx0, len(seq) - window + 1):
        pep = seq[i : i + window]
        score = sum(KD_SCALE.get(ch, 0.0) for ch in pep) / window
        if score > best_kd:
            best_kd = score
            best_pos = i + 1
            best_pep = pep
    return (round(best_kd, 3), best_pos, best_pos + window - 1, best_pep)


def main() -> None:
    repo_root = Path(__file__).resolve().parents[4]
    out_dir = Path(__file__).resolve().parent

    entries_csv = repo_root / "interpro/panther/PTHR46164/PTHR46164-entries.csv"
    members_tsv = repo_root / ".cache/panther/panther-members-19.0.tsv"
    db_path = repo_root / ".cache/panther_release/PANTHER19.0.sqlite"
    seq_cache = SequenceCache(repo_root / ".cache/uniprot_seq")

    entries: dict[str, dict[str, str]] = {}
    with entries_csv.open() as fh:
        for row in csv.DictReader(fh):
            entries[row["id"]] = row

    indexed_members: dict[str, str] = {}
    with members_tsv.open() as fh:
        for line in fh:
            if "\tPTHR46164:" in line or line.endswith("\tPTHR46164\n"):
                cols = line.rstrip("\n").split("\t")
                indexed_members[cols[0]] = cols[1]

    pr = PantherRelease(db_path)
    ft = pr.tree("PTHR46164")
    assert ft is not None
    msa = pr.alignment("PTHR46164")
    pseqs = pr.sequences("PTHR46164")

    # Determine exact 0-based MSA columns anchored on human ATF6 (UniProtKB:P18850, AN16)
    acc_to_an: dict[str, str] = {}
    for an, node in ft.nodes.items():
        if node.event == LEAF:
            acc_to_an[parse_long_id(node.long_id).accession] = an

    an_ref = acc_to_an["P18850"]
    seq_ref = pseqs[ft.nodes[an_ref].long_id]
    emb_ref = embed_row(msa[an_ref], seq_ref)

    anchor_positions = {
        "vn8_d61": 61,
        "vn8_m67": 67,
        "bzip_n316": 316,
        "bzip_r317": 317,
        "bzip_a320": 320,
        "bzip_s323": 323,
        "bzip_r324": 324,
        "lz_l334": 334,
        "lz_l348": 348,
        "lz_l355": 355,
        "tm_n391": 391,
        "tm_p394": 394,
        "s1p_r416": 416,
        "s1p_l419": 419,
        "lum_c467": 467,
        "lum_c618": 618,
    }
    anchor_cols: dict[str, int] = {}
    for key, pos in anchor_positions.items():
        col = column_of_position(emb_ref, pos)
        assert col is not None, f"Anchor position {pos} unaligned"
        anchor_cols[key] = col

    an_eumetazoa = ft.an_of["PTN001882766"]
    an_amoebozoa = ft.an_of["PTN005284914"]

    rows_out: list[dict[str, str]] = []

    # Process all 54 PANTHER 19.0 tree leaves in deterministic AN numerical order
    leaf_ans = sorted(
        (an for an, node in ft.nodes.items() if node.event == LEAF),
        key=lambda x: int(x.removeprefix("AN")),
    )

    for an in leaf_ans:
        node = ft.nodes[an]
        lid = parse_long_id(node.long_id)
        acc = lid.accession
        ptn = ft.ptn_of[an]
        sf = ft.subfamily_of[an]
        clade = (
            "PTN001882766_Eumetazoa"
            if ft.is_ancestor(an_eumetazoa, an)
            else "PTN005284914_Dictyostelia"
            if ft.is_ancestor(an_amoebozoa, an)
            else "other"
        )
        pseq = pseqs[node.long_id]
        row_msa = msa[an]
        emb = embed_row(row_msa, pseq)

        # Reconcile against current UniProtKB sequence if in entries or indexed_members
        uniprot_len_note = "same_as_panther"
        if acc in entries or acc in indexed_members:
            useq = seq_cache.get(acc)
            if useq != pseq:
                uniprot_len_note = f"uniprot_sv_len={len(useq)}_vs_panther_len={len(pseq)}"

        def msa_site(col_key: str) -> str:
            c = anchor_cols[col_key]
            ch = row_msa[c]
            pos_s, _ = emb[c]
            return f"{ch}{pos_s}" if ch != "-" else "-"

        # Full-sequence motif scans
        bzip_hits = [f"{m.group(0)}@{m.start() + 1}" for m in BZIP_BASIC_RE.finditer(pseq)]
        vn8_hits = [f"{m.group(0)}@{m.start() + 1}" for m in VN8_TAD_RE.finditer(pseq[:150])]

        # Start hydropathy scan after bZIP basic motif + 45 aa (leucine zipper end)
        bzip_r_pos = emb[anchor_cols["bzip_r324"]][0]
        scan_start = (bzip_r_pos + 45) if bzip_r_pos > 0 else 1
        kd_max, kd_start, kd_end, kd_pep = max_kd_window_after(pseq, scan_start, window=19)
        has_post_bzip_tm = kd_max >= 1.6

        # Juxtamembrane S1P scan within 10..60 aa C-terminal to putative TM end
        juxta_s1p = "none"
        if has_post_bzip_tm and kd_end > 0:
            j_region = pseq[kd_end + 5 : kd_end + 55]
            m_s1p = S1P_JUXTA_RE.search(j_region)
            if m_s1p:
                s1p_pos = kd_end + 6 + m_s1p.start()
                juxta_s1p = f"{m_s1p.group(0)}@{s1p_pos}"

        ft_info = (
            parse_uniprot_ft(repo_root / UNIPROT_TXT_PATHS[acc])
            if acc in UNIPROT_TXT_PATHS
            else {"ft_bzip": "n/a", "ft_transmem": "n/a", "ft_sites": "n/a", "ft_nglyco_count": "n/a"}
        )

        rows_out.append(
            {
                "accession": acc,
                "organism": lid.organism,
                "gene_db_id": f"{lid.db}:{lid.gene_id}",
                "panther_an": an,
                "panther_ptn": ptn,
                "subfamily": sf,
                "primary_clade": clade,
                "in_entries_csv": str(acc in entries),
                "in_members_index": str(acc in indexed_members),
                "in_panther_tree": "True",
                "panther_seq_len": str(len(pseq)),
                "seq_reconciliation": uniprot_len_note,
                "msa_bzip_core_N_R_A_S_R": "/".join(
                    msa_site(k) for k in ("bzip_n316", "bzip_r317", "bzip_a320", "bzip_s323", "bzip_r324")
                ),
                "fullseq_bzip_basic": ";".join(bzip_hits) or "none",
                "fullseq_vn8_tad": ";".join(vn8_hits) or "none",
                "msa_lz_L334_L348_L355": "/".join(
                    msa_site(k) for k in ("lz_l334", "lz_l348", "lz_l355")
                ),
                "post_bzip_kd19_max": f"{kd_max:.3f}",
                "post_bzip_kd19_span": f"{kd_start}..{kd_end}:{kd_pep}" if kd_start else "none",
                "has_type2_tm_candidate": str(has_post_bzip_tm),
                "msa_tm_N391_P394": f"{msa_site('tm_n391')}/{msa_site('tm_p394')}",
                "msa_s1p_R416_L419": f"{msa_site('s1p_r416')}/{msa_site('s1p_l419')}",
                "fullseq_juxta_s1p": juxta_s1p,
                "msa_luminal_C467_C618": f"{msa_site('lum_c467')}/{msa_site('lum_c618')}",
                "uniprot_ft_bzip": ft_info["ft_bzip"],
                "uniprot_ft_transmem": ft_info["ft_transmem"],
                "uniprot_ft_sites": ft_info["ft_sites"],
                "uniprot_ft_nglyco": ft_info["ft_nglyco_count"],
            }
        )

    # Append the 4 indexed secondary accessions merged into P18850 so all 25 indexed rows are explicit
    ref_row = next(r for r in rows_out if r["accession"] == "P18850")
    for acc in sorted(indexed_members):
        if acc not in acc_to_an:
            useq = seq_cache.get(acc)
            assert useq == seq_ref
            merged_row = dict(ref_row)
            merged_row.update(
                {
                    "accession": acc,
                    "gene_db_id": "HGNC:791_secondary_accession_of_P18850",
                    "panther_an": f"merged->{ref_row['panther_an']}",
                    "panther_ptn": f"merged->{ref_row['panther_ptn']}",
                    "in_entries_csv": "False",
                    "in_members_index": "True",
                    "in_panther_tree": "False",
                    "seq_reconciliation": "secondary_accession_identical_to_P18850_670aa",
                }
            )
            rows_out.append(merged_row)

    tsv_path = out_dir / "member_architectures.tsv"
    fieldnames = list(rows_out[0].keys())
    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Print summary counts for verification
    tree_rows = [r for r in rows_out if r["in_panther_tree"] == "True"]
    eum_rows = [r for r in tree_rows if r["primary_clade"] == "PTN001882766_Eumetazoa"]
    amo_rows = [r for r in tree_rows if r["primary_clade"] == "PTN005284914_Dictyostelia"]
    print(f"Wrote {len(rows_out)} rows to {tsv_path.relative_to(repo_root)}")
    print(f"  Tree leaves: {len(tree_rows)} (Eumetazoa={len(eum_rows)}, Dictyostelia={len(amo_rows)})")
    print(f"  Entries CSV covered: {sum(r['in_entries_csv'] == 'True' for r in rows_out)}/8")
    print(f"  Indexed members covered: {sum(r['in_members_index'] == 'True' for r in rows_out)}/25")
    print(
        "  Post-bZIP KD>=1.6 TM candidate:",
        f"Eumetazoa={sum(r['has_type2_tm_candidate'] == 'True' for r in eum_rows)}/{len(eum_rows)},",
        f"Dictyostelia={sum(r['has_type2_tm_candidate'] == 'True' for r in amo_rows)}/{len(amo_rows)}",
    )


if __name__ == "__main__":
    main()
