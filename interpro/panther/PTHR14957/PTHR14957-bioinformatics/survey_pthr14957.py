#!/usr/bin/env python3
"""Reproducible, non-circular sequence and domain-architecture survey of PANTHER:PTHR14957.

Examines:
  1. All 42 leaves in the PANTHER 19.0 PTHR14957 phylogenetic tree (root AN0 = PTN001029551).
  2. All 7 reviewed Swiss-Prot entries in interpro/panther/PTHR14957/PTHR14957-entries.csv.
  3. All 10 reference-proteome members indexed for PTHR14957 in .cache/panther/panther-members-19.0.tsv.
  4. Five non-circular structural/evolutionary comparators outside the PTHR14957 42-leaf tree:
     S. cerevisiae Atg10 (Q07879, PDB 4EBR/4GSL), K. marxianus Atg10 (W0TH64, PDB 3VX7/3VX8),
     D. melanogaster Atg10 (Q4V6A8, PTHR12866:SF5 tree leaf), C. elegans atg-10 (Q18991,
     PTHR12866:SF5 tree leaf), and human paralogous E2 ATG3 (Q9NT62, PTHR12866:SF2).

Strictly non-circular: uses ONLY raw amino-acid sequences, sequence lengths, splice isoform
annotations, structural/domain signatures (Pfam, Gene3D, InterPro, PDB, UniProt FT topological/
active-site features), and PANTHER 19.0 tree/MSA coordinates. Zero GO, PAINT, or GOA labels
are read or used.
"""

from __future__ import annotations

import csv
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from ai_gene_review.etl.panther_release import (  # noqa: E402
    PantherRelease,
    column_of_position,
    embed_row,
)

FAMILY_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = Path(__file__).resolve().parent
UNIPROT_TXT_CACHE = REPO_ROOT / ".cache" / "uniprot_txt"
UNIPROT_SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"

COMPARATORS: list[tuple[str, str]] = [
    ("Q07879", "outgroup_saccharomycetaceae_atg10_pdb"),
    ("W0TH64", "outgroup_saccharomycetaceae_atg10_pdb"),
    ("Q4V6A8", "sister_tree_PTHR12866_SF5_drome_atg10"),
    ("Q18991", "sister_tree_PTHR12866_SF5_caeel_atg10"),
    ("Q9NT62", "paralog_PTHR12866_SF2_human_ATG3"),
]


def fetch_uniprot_txt(accession: str) -> str:
    """Return UniProt flatfile text for ``accession``, caching in ``.cache/uniprot_txt`` and ``.cache/uniprot_seq``."""
    UNIPROT_TXT_CACHE.mkdir(parents=True, exist_ok=True)
    UNIPROT_SEQ_CACHE.mkdir(parents=True, exist_ok=True)
    txt_path = UNIPROT_TXT_CACHE / f"{accession}.txt"
    if not txt_path.exists():
        # Check if already present in genes/*/*/*-uniprot.txt
        found_local = None
        for p in (REPO_ROOT / "genes").glob("*/*/*-uniprot.txt"):
            head = p.read_text(encoding="utf-8", errors="replace")[:600]
            if re.search(rf"^AC\s+.*\b{re.escape(accession)};", head, re.M):
                found_local = p
                break
        if found_local is not None:
            txt_path.write_text(found_local.read_text(encoding="utf-8"), encoding="utf-8")
        else:
            url = f"https://rest.uniprot.org/uniprotkb/{accession}.txt"
            for attempt in range(3):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review-survey/1.0"})
                    with urllib.request.urlopen(req, timeout=30) as resp:
                        text = resp.read().decode("utf-8")
                    txt_path.write_text(text, encoding="utf-8")
                    break
                except (urllib.error.URLError, TimeoutError):
                    if attempt == 2:
                        raise
                    time.sleep(1.0 * (attempt + 1))
    text = txt_path.read_text(encoding="utf-8")
    seq, sv = parse_seq_and_sv(text)
    seq_path = UNIPROT_SEQ_CACHE / f"{accession}.seq"
    sv_path = UNIPROT_SEQ_CACHE / f"{accession}.sv"
    if seq and not seq_path.exists():
        seq_path.write_text(seq, encoding="utf-8")
    if sv is not None and not sv_path.exists():
        sv_path.write_text(str(sv), encoding="utf-8")
    return text


def parse_seq_and_sv(txt: str) -> tuple[str, int | None]:
    """Extract canonical amino-acid sequence and sequence version from UniProt flatfile text."""
    sv: int | None = None
    in_sq = False
    seq_parts: list[str] = []
    for line in txt.splitlines():
        if line.startswith("DT   ") and "sequence version " in line:
            m = re.search(r"sequence version (\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("SQ   "):
            in_sq = True
        elif line.startswith("//"):
            in_sq = False
        elif in_sq:
            seq_parts.append(re.sub(r"[^A-Za-z]", "", line))
    return "".join(seq_parts), sv


def parse_uniprot_features(txt: str) -> dict[str, object]:
    """Parse non-circular sequence, taxonomic, structural, and domain metadata from UniProt text."""
    entry_name = ""
    reviewed = False
    gene_symbol = ""
    organism = ""
    taxon_id = ""
    pfam: list[str] = []
    gene3d: list[str] = []
    interpro: list[str] = []
    panther_hmm: list[str] = []
    pdbs: list[str] = []
    act_sites: list[int] = []
    transmem: list[str] = []
    isoforms = 1
    pe_level = ""

    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("ID   "):
            parts = line[5:].split()
            if parts:
                entry_name = parts[0]
            reviewed = "Reviewed;" in line
        elif line.startswith("GN   ") and not gene_symbol:
            m = re.search(r"(?:Name|OrderedLocusNames|ORFNames)=([^;{]+)", line)
            if m:
                gene_symbol = m.group(1).strip().split()[0]
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].rstrip(".")
        elif line.startswith("OX   ") and not taxon_id:
            m = re.search(r"NCBI_TaxID=(\d+)", line)
            if m:
                taxon_id = m.group(1)
        elif line.startswith("PE   "):
            pe_level = line[5:].strip().rstrip(";")
        elif line.startswith("CC   ") and "Named isoforms=" in line:
            m = re.search(r"Named isoforms=(\d+)", line)
            if m:
                isoforms = int(m.group(1))
        elif line.startswith("DR   Pfam;"):
            cols = [c.strip().rstrip(".") for c in line[5:].split(";")]
            if len(cols) >= 3:
                pfam.append(f"{cols[1]}({cols[2]})")
        elif line.startswith("DR   Gene3D;"):
            cols = [c.strip().rstrip(".") for c in line[5:].split(";")]
            if len(cols) >= 2:
                gene3d.append(cols[1])
        elif line.startswith("DR   InterPro;"):
            cols = [c.strip().rstrip(".") for c in line[5:].split(";")]
            if len(cols) >= 3:
                interpro.append(f"{cols[1]}({cols[2]})")
        elif line.startswith("DR   PANTHER;"):
            cols = [c.strip().rstrip(".") for c in line[5:].split(";")]
            if len(cols) >= 2:
                panther_hmm.append(cols[1])
        elif line.startswith("DR   PDB;"):
            cols = [c.strip().rstrip(".") for c in line[5:].split(";")]
            if len(cols) >= 2:
                pdbs.append(cols[1])
        elif line.startswith("FT   ACT_SITE"):
            m = re.search(r"FT   ACT_SITE\s+(\d+)", line)
            if m:
                act_sites.append(int(m.group(1)))
        elif line.startswith("FT   TRANSMEM"):
            m = re.search(r"FT   TRANSMEM\s+(\d+\.\.\d+)", line)
            if m:
                span = m.group(1)
                s, e = (int(x) for x in span.split(".."))
                transmem.append(span)
        elif line.startswith("FT   NON_TER") or line.startswith("FT   NON_CONS"):
            pass

    seq, sv = parse_seq_and_sv(txt)
    return {
        "entry_name": entry_name,
        "reviewed": reviewed,
        "gene_symbol": gene_symbol,
        "organism": organism,
        "taxon_id": taxon_id,
        "pe_level": pe_level,
        "seq": seq,
        "seq_length": len(seq),
        "seq_version": sv or 1,
        "isoforms": isoforms,
        "pfam": ";".join(pfam) if pfam else "-",
        "gene3d": ";".join(gene3d) if gene3d else "-",
        "interpro": ";".join(interpro) if interpro else "-",
        "panther_hmm": ";".join(panther_hmm) if panther_hmm else "-",
        "pdbs": ";".join(pdbs) if pdbs else "-",
        "uniprot_act_sites": ";".join(str(x) for x in act_sites) if act_sites else "-",
        "uniprot_transmem": ";".join(transmem) if transmem else "-",
    }


def locate_hpc_motif(seq: str, ft_act_sites: list[int] | None = None) -> tuple[int | None, str]:
    """Locate the non-canonical E2 catalytic cysteine (HPC motif or aligned NNC variant) in ``seq``."""
    matches = [m.start() for m in re.finditer(r"HPC", seq)]
    if matches:
        best = min(matches, key=lambda idx: abs((len(seq) - idx) - 55))
        cys_pos = best + 3  # 1-based position of C in HPC
        w_start = max(0, cys_pos - 4)
        w_end = min(len(seq), cys_pos + 3)
        return cys_pos, f"{w_start + 1}-{seq[w_start:w_end]}-{w_end}"
    if ft_act_sites:
        cys_pos = ft_act_sites[0]
        if 1 <= cys_pos <= len(seq):
            w_start = max(0, cys_pos - 4)
            w_end = min(len(seq), cys_pos + 3)
            return cys_pos, f"{w_start + 1}-{seq[w_start:w_end]}-{w_end}"
    for pat in (r"[IN]NCDT", r"[A-Z]PC"):
        ms = [m.start() for m in re.finditer(pat, seq)]
        if ms:
            best = min(ms, key=lambda idx: abs((len(seq) - idx) - 55))
            cys_pos = best + 3
            w_start = max(0, cys_pos - 4)
            w_end = min(len(seq), cys_pos + 3)
            return cys_pos, f"{w_start + 1}-{seq[w_start:w_end]}-{w_end}"
    return None, "-"


def locate_flanking_tyr(seq: str) -> tuple[int | None, str]:
    """Locate the conserved β-sheet active-site Tyr ([ACSTGKPQ][STNKY]Y[QKNEVRA][IVLMFHA][PA]) in ``seq``."""
    for pat in (
        r"[ACSTGKPQ][STNKY]Y[QKNEVRA][IVLMFHA][PL]",
        r"[DHV][VI]Y[HNQ][VE]P",
        r"YSK[VA]YN",
    ):
        m = re.search(pat, seq)
        if m:
            sub = seq[m.start() : m.end()]
            rel_y = sub.rfind("Y") if sub.startswith("YSK") else sub.find("Y")
            y_idx = m.start() + rel_y
            y_pos = y_idx + 1
            w_start = max(0, y_idx - 2)
            w_end = min(len(seq), y_idx + 5)
            return y_pos, f"{w_start + 1}-{seq[w_start:w_end]}-{w_end}"
    return None, "-"


def main() -> None:
    rel = PantherRelease()
    tree_14957 = rel.tree("PTHR14957")
    aln_14957 = rel.alignment("PTHR14957")
    tree_12866 = rel.tree("PTHR12866")
    aln_12866 = rel.alignment("PTHR12866")

    # 1. 42 tree leaves of PTHR14957
    tree_leaves: dict[str, tuple[str, str, str, str]] = {}
    for an in tree_14957.leaves_below(tree_14957.root):
        lid = tree_14957.leaf(an)
        tree_leaves[lid.accession] = (
            "PTHR14957",
            an,
            tree_14957.ptn_of.get(an, "-"),
            tree_14957.subfamily_of.get(an, "-"),
        )

    # 2. 7 Swiss-Prot entries in PTHR14957-entries.csv
    swissprot_entries: set[str] = set()
    with open(FAMILY_DIR / "PTHR14957-entries.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            swissprot_entries.add(row["id"].strip())

    # 3. 10 members in panther-members-19.0.tsv
    members_10: set[str] = set()
    with open(REPO_ROOT / ".cache" / "panther" / "panther-members-19.0.tsv", encoding="utf-8") as fh:
        for line in fh:
            if "\tPTHR14957:" in line or line.strip().endswith("\tPTHR14957"):
                acc = line.split("\t", 1)[0].strip()
                members_10.add(acc)

    # Locate PTHR12866 tree leaves for non-PTHR14957-tree proteins
    tree_12866_by_acc: dict[str, tuple[str, str, str, str]] = {}
    for an in tree_12866.leaves_below(tree_12866.root):
        lid = tree_12866.leaf(an)
        tree_12866_by_acc[lid.accession] = (
            "PTHR12866",
            an,
            tree_12866.ptn_of.get(an, "-"),
            tree_12866.subfamily_of.get(an, "-"),
        )

    # Map Q9H0Y0 MSA columns in PTHR14957
    human_an = tree_leaves["Q9H0Y0"][1]
    human_txt = fetch_uniprot_txt("Q9H0Y0")
    human_seq, _ = parse_seq_and_sv(human_txt)
    human_row = aln_14957[human_an]
    human_ungapped = human_row.replace("-", "")
    human_embed = embed_row(human_row, human_seq)
    assert human_embed is not None

    c166_col = column_of_position(human_embed, 166)
    h164_col = column_of_position(human_embed, 164)
    p165_col = column_of_position(human_embed, 165)
    y106_col = column_of_position(human_embed, 106)
    assert c166_col is not None and h164_col is not None and p165_col is not None and y106_col is not None
    print(
        f"Human Q9H0Y0 len={len(human_seq)}, aligned={len(human_ungapped)}, "
        f"Y106->col {y106_col}, H164-P165-C166->cols {h164_col},{p165_col},{c166_col}"
    )

    # Build ordered list of accessions
    ordered_accs: list[tuple[str, str]] = []
    for acc in tree_leaves:
        tags = ["tree42"]
        if acc in swissprot_entries:
            tags.append("swissprot7")
        if acc in members_10:
            tags.append("members10")
        ordered_accs.append((acc, "+".join(tags)))
    for acc in sorted(swissprot_entries - set(tree_leaves)):
        ordered_accs.append((acc, "swissprot7_only"))
    for acc, comp_tag in COMPARATORS:
        if acc not in tree_leaves and acc not in swissprot_entries:
            ordered_accs.append((acc, comp_tag))

    out_rows: list[dict[str, object]] = []
    for acc, membership in ordered_accs:
        txt = fetch_uniprot_txt(acc)
        info = parse_uniprot_features(txt)
        seq = str(info["seq"])
        uniprot_obsolete = False

        if acc in tree_leaves:
            tfam, tan, tptn, tsf = tree_leaves[acc]
            row_aln = aln_14957[tan]
            aligned_res = len(row_aln.replace("-", ""))
            if not seq:
                # Obsolete/archived TrEMBL entry retained in PANTHER 19.0 SQLite alignment
                uniprot_obsolete = True
                seq = row_aln.replace("-", "")
                lid = tree_14957.leaf(tan)
                info["entry_name"] = f"{acc}_{lid.organism}(archived)"
                info["gene_symbol"] = lid.gene_id
                info["organism"] = f"{lid.organism} (PANTHER 19.0 leaf)"
                info["seq_length"] = len(seq)
            shared = [(a, b) for a, b in zip(human_row, row_aln) if a != "-" and b != "-"]
            ident = sum(1 for a, b in shared if a == b) / len(shared) if shared else 0.0
            emb = embed_row(row_aln, seq)
            msa_c_res = row_aln[c166_col]
            msa_c_pos = emb[c166_col][0] if (emb and emb[c166_col][0] > 0) else None
            msa_y_res = row_aln[y106_col]
            msa_y_pos = emb[y106_col][0] if (emb and emb[y106_col][0] > 0) else None
        elif acc in tree_12866_by_acc:
            tfam, tan, tptn, tsf = tree_12866_by_acc[acc]
            row_aln = aln_12866[tan]
            aligned_res = len(row_aln.replace("-", ""))
            ident = 0.0
            msa_c_res = "?"
            msa_c_pos = None
            msa_y_res = "?"
            msa_y_pos = None
        else:
            tfam, tan, tptn, tsf = "-", "-", "-", "-"
            aligned_res = 0
            ident = 0.0
            msa_c_res = "-"
            msa_c_pos = None
            msa_y_res = "-"
            msa_y_pos = None

        act_site_ints = [int(x) for x in str(info["uniprot_act_sites"]).split(";") if x.isdigit()]
        seq_c_pos, seq_c_win = locate_hpc_motif(seq, act_site_ints)
        seq_y_pos, seq_y_win = locate_flanking_tyr(seq)

        msa_misaligned_hpc = False
        if msa_c_pos is not None and msa_c_res == "C":
            c_pos_final = msa_c_pos
        elif seq_c_pos is not None and seq[seq_c_pos - 1] == "C":
            c_pos_final = seq_c_pos
            if msa_c_pos is not None and msa_c_pos != seq_c_pos:
                msa_misaligned_hpc = True
        else:
            c_pos_final = msa_c_pos if msa_c_pos is not None else seq_c_pos

        c_res_final = (
            seq[c_pos_final - 1]
            if (c_pos_final and 1 <= c_pos_final <= len(seq))
            else (msa_c_res if msa_c_res != "-" else "MISSING")
        )
        if c_pos_final and 1 <= c_pos_final <= len(seq):
            ws = max(0, c_pos_final - 4)
            we = min(len(seq), c_pos_final + 3)
            c_win_final = f"{ws + 1}-{seq[ws:we]}-{we}"
        else:
            c_win_final = seq_c_win

        y_pos_final = msa_y_pos if (msa_y_pos is not None and msa_y_res == "Y") else (seq_y_pos or msa_y_pos)
        y_res_final = (
            seq[y_pos_final - 1]
            if (y_pos_final and 1 <= y_pos_final <= len(seq))
            else (msa_y_res if msa_y_res not in ("-", "?") else "-")
        )

        # Structural status classification (strictly sequence/architecture-based)
        if c_res_final != "C":
            status = f"c_terminal_isoform_lacks_catalytic_cys({c_res_final}{c_pos_final or ''})"
        elif msa_misaligned_hpc:
            status = f"intact_hpc_at_C{c_pos_final}_low_complexity_insertion_misaligned_in_msa(msa={msa_c_res}{msa_c_pos})"
        elif uniprot_obsolete:
            status = "intact_canonical_e2_core_archived_uniprot_leaf"
        elif ";" in str(info["pfam"]):
            status = "gene_model_chimera_with_intact_e2_core"
        elif len(seq) < 160:
            status = "compact_short_e2_core"
        elif info["uniprot_transmem"] != "-":
            status = "intact_e2_core_false_pos_transmem_feature"
        else:
            status = "intact_canonical_e2_core"

        out_rows.append(
            {
                "accession": acc,
                "entry_name": info["entry_name"],
                "reviewed": "Swiss-Prot" if info["reviewed"] else "TrEMBL",
                "gene_symbol": info["gene_symbol"] or "-",
                "organism": info["organism"],
                "taxon_id": info["taxon_id"],
                "membership_set": membership,
                "panther_tree_family": tfam,
                "panther_tree_an": tan,
                "panther_tree_ptn": tptn,
                "panther_tree_subfamily": tsf,
                "uniprot_panther_hmm": info["panther_hmm"],
                "seq_length": info["seq_length"],
                "seq_version": info["seq_version"],
                "isoforms": info["isoforms"],
                "tree_msa_aligned_aa": aligned_res,
                "msa_identity_to_Q9H0Y0": f"{ident:.3f}" if tfam == "PTHR14957" else "-",
                "pfam_domains": info["pfam"],
                "gene3d": info["gene3d"],
                "interpro_signatures": info["interpro"],
                "pdb_structures": info["pdbs"],
                "flanking_tyr_pos": f"{y_res_final}{y_pos_final}" if y_pos_final else y_res_final,
                "catalytic_cys_pos": f"{c_res_final}{c_pos_final}" if c_pos_final else c_res_final,
                "catalytic_motif_window": c_win_final,
                "uniprot_ft_act_site": info["uniprot_act_sites"],
                "uniprot_ft_transmem": info["uniprot_transmem"],
                "architecture_status": status,
            }
        )

    tsv_path = OUT_DIR / "member_architectures.tsv"
    fieldnames = list(out_rows[0].keys())
    with open(tsv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Wrote {len(out_rows)} rows to {tsv_path}")
    for r in out_rows:
        if r["architecture_status"] != "intact_canonical_e2_core" or "swissprot" in str(r["membership_set"]) or "outgroup" in str(r["membership_set"]) or "paralog" in str(r["membership_set"]) or r["accession"] == "Q3B7E0":
            print(
                f"  {r['accession']:10s} | {r['entry_name']:16s} | len={r['seq_length']:3d} | {r['membership_set']:24s} | "
                f"tree={r['panther_tree_family']}:{r['panther_tree_an']} | tyr={r['flanking_tyr_pos']:6s} | "
                f"cys={r['catalytic_cys_pos']:6s} ({r['catalytic_motif_window']}) | status={r['architecture_status']}"
            )


if __name__ == "__main__":
    main()
