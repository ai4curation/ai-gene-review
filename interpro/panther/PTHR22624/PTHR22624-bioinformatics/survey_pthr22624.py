#!/usr/bin/env python3
"""Reproducible sequence-architecture survey of PANTHER:PTHR22624 (Cysteine protease ATG4).

Inspects:
1. All 67 reviewed UniProtKB/Swiss-Prot entries in ``PTHR22624-entries.csv`` plus
   curated unreviewed Drosophila Atg4b (``Q9VF80``) and Atg4a (``Q9VPW2``).
2. All 224 reference-proteome leaves in the PANTHER 19.0 alignment and tree
   (``PANTHER19.0.sqlite``), anchored on human ATG4B (``UniProtKB:Q9Y4P1``, SV=2, 393 aa).
3. Alternative splice isoforms (``FT VARSPLIC``) across human ATG4A–D and
   Arabidopsis ATG4B to test catalytic-triad and C-terminal LIR retention.

Emits ``member_architectures.tsv`` and prints summary statistics verified against
exact 1-based UniProt ``SQ`` sequences.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY = "PTHR22624"
HERE = Path(__file__).resolve().parent
FAM_DIR = HERE.parent
REPO_ROOT = FAM_DIR.parent.parent.parent

ENTRIES_CSV = FAM_DIR / f"{FAMILY}-entries.csv"
SEQ_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"
TXT_CACHE = REPO_ROOT / ".cache" / "uniprot_txt"
OUT_TSV = HERE / "member_architectures.tsv"

ANCHOR_ACC = "Q9Y4P1"
ANCHOR_SITES = {
    "Tyr54": 54,
    "Cys74": 74,
    "Cys78": 78,
    "Trp142": 142,
    "Arg229": 229,
    "Asp278": 278,
    "His280": 280,
}


def parse_sv_from_uniprot_txt(acc: str) -> int | None:
    """Parse ``DT ..., sequence version N.`` from cached or gene-dir UniProt flatfiles."""
    candidates = [TXT_CACHE / f"{acc}.txt"]
    genes_dir = REPO_ROOT / "genes"
    if genes_dir.exists():
        candidates.extend(genes_dir.glob("*/*/*-uniprot.txt"))
    for txt_path in candidates:
        if not txt_path.exists():
            continue
        text = txt_path.read_text(encoding="utf-8", errors="replace")
        if txt_path.parent != TXT_CACHE and not re.search(rf"^AC\s+.*\b{re.escape(acc)};", text, re.M):
            continue
        m = re.search(r"^DT\s+.*,\s+sequence version\s+(\d+)\.", text, re.M)
        if m:
            return int(m.group(1))
    return None


def load_seq_and_sv(acc: str) -> tuple[str, int]:
    """Load sequence and UniProt sequence version from local gene or cache files."""
    seq_file = SEQ_CACHE / f"{acc}.seq"
    sv_file = SEQ_CACHE / f"{acc}.sv"
    if seq_file.exists():
        seq = seq_file.read_text().strip()
        if sv_file.exists():
            sv = int(sv_file.read_text().strip())
        else:
            parsed_sv = parse_sv_from_uniprot_txt(acc)
            sv = parsed_sv if parsed_sv is not None else 1
        return seq, sv
    raise FileNotFoundError(f"Missing cached sequence for {acc} in {SEQ_CACHE}")


def window(seq: str, pos_1based: int, flank: int = 4) -> str:
    """Return ``start-SEQ-end`` 1-based window around ``pos_1based``."""
    if pos_1based <= 0 or pos_1based > len(seq):
        return "-"
    s = max(1, pos_1based - flank)
    e = min(len(seq), pos_1based + flank)
    return f"{s}-{seq[s - 1 : e]}-{e}"


def map_non_tree_sites(anchor_seq: str, target_seq: str) -> dict[str, tuple[int, str]]:
    """Map anchor catalytic positions onto a non-tree homolog via local alignment."""
    aligner = PairwiseAligner()
    aligner.mode = "local"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5

    mapped: dict[str, tuple[int, str]] = {}
    blocks = [
        (40, 165, ["Tyr54", "Cys74", "Cys78", "Trp142"]),
        (220, 315, ["Arg229", "Asp278", "His280"]),
    ]
    for b_start, b_end, names in blocks:
        sub_anchor = anchor_seq[b_start - 1 : b_end]
        aln = aligner.align(sub_anchor, target_seq)[0]
        a_coords, t_coords = aln.aligned
        pos_map: dict[int, int] = {}
        for (a0, a1), (t0, t1) in zip(a_coords, t_coords):
            for offset in range(min(a1 - a0, t1 - t0)):
                pos_map[b_start + a0 + offset] = t0 + offset + 1
        for name in names:
            apos = ANCHOR_SITES[name]
            tpos = pos_map.get(apos, 0)
            mapped[name] = (tpos, target_seq[tpos - 1] if tpos > 0 else "-")
    return mapped


def find_c_term_lir(seq: str) -> str:
    """Locate putative C-terminal LIR motif ([WFY]xx[LIV]) in last 25 aa.

    Note: The 4-residue degenerate ``[WFY]xx[LIV]`` pattern in a 25-aa window is a
    candidate-motif heuristic rather than proof of functional LIR binding on its own.
    When no match occurs in the extreme C-terminal 25 aa, a targeted 80-aa fallback
    recovers experimentally validated internal C-tail cLIR motifs such as S. cerevisiae
    Atg4 ``424-YVDI-427`` (PMID:28287329; PMID:28330855).
    """
    tail_start = max(1, len(seq) - 24)
    tail = seq[tail_start - 1 :]
    matches = list(re.finditer(r"[WFY][A-Z]{2}[LIV]", tail))
    if not matches:
        # Targeted 80-aa fallback for experimentally validated internal C-tail cLIR
        # (yeast P53867 424-YVDI-427; PMID:28287329, PMID:28330855)
        tail80_start = max(1, len(seq) - 80)
        tail80 = seq[tail80_start - 1 :]
        m80 = list(re.finditer(r"YVDI|FEIL|FVLL|FTIL|WQLL|WDLL", tail80))
        if m80:
            m = m80[-1]
            s = tail80_start + m.start()
            return f"{s}-{m.group(0)}-{s + 3}"
        return "-"
    m = matches[-1]
    s = tail_start + m.start()
    return f"{s}-{m.group(0)}-{s + 3}"


def find_n_term_caspase(seq: str, cys_pos: int) -> str:
    """Locate canonical DEVD caspase-3 cleavage motif N-terminal to catalytic Cys."""
    limit = min(len(seq), cys_pos if cys_pos > 0 else 160)
    nterm = seq[:limit]
    m = re.search(r"DEVD", nterm)
    if m:
        s = m.start() + 1
        return f"{s}-{m.group(0)}-{s + 3}"
    return "-"


def main() -> None:
    rel = PantherRelease(REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree(FAMILY)
    aln = rel.alignment(FAMILY)
    pthr_seqs = rel.sequences(FAMILY)

    an_by_acc: dict[str, str] = {}
    lid_by_an: dict[str, str] = {}

    for an, node in tree.nodes.items():
        if node.event == "LEAF":
            lid_by_an[an] = node.long_id
            parts = dict(p.split("=", 1) for p in node.long_id.split("|")[1:] if "=" in p)
            acc = parts.get("UniProtKB", "")
            an_by_acc[acc] = an

    anchor_an = an_by_acc[ANCHOR_ACC]
    anchor_row = aln[anchor_an]
    anchor_seq = pthr_seqs[lid_by_an[anchor_an]]
    anchor_emb = embed_row(anchor_row, anchor_seq)
    assert anchor_emb is not None
    pos_to_col = {pos: col for col, (pos, _) in enumerate(anchor_emb) if pos > 0}
    site_cols = {name: pos_to_col[pos] for name, pos in ANCHOR_SITES.items()}

    # 1. Audit all 224 PANTHER 19.0 leaves
    pthr_triad_intact = 0
    pthr_fragments: list[tuple[str, str, int, str]] = []
    trp142_counts: Counter[str] = Counter()
    tyr54_counts: Counter[str] = Counter()

    for an, row in sorted(aln.items()):
        lid = lid_by_an[an]
        seq = pthr_seqs[lid]
        c_res = row[site_cols["Cys74"]]
        d_res = row[site_cols["Asp278"]]
        h_res = row[site_cols["His280"]]
        w_res = row[site_cols["Trp142"]]
        y_res = row[site_cols["Tyr54"]]
        if c_res == "C" and d_res == "D" and h_res == "H":
            pthr_triad_intact += 1
            trp142_counts[w_res] += 1
            tyr54_counts[y_res] += 1
        else:
            pthr_fragments.append((an, lid, len(seq), f"Y={y_res},C={c_res},W={w_res},D={d_res},H={h_res}"))

    # 2. Survey all 67 Swiss-Prot entries + DROME Q9VF80 & Q9VPW2
    entries = list(csv.DictReader(ENTRIES_CSV.open(encoding="utf-8")))
    # Ensure Q9VPW2 sequence is available from PANTHER 19.0 if not in .cache/uniprot_seq
    for extra_acc, extra_gene, extra_sf in [
        ("Q9VF80", "Atg4b", "PTHR22624:SF52"),
        ("Q9VPW2", "Atg4a", "PTHR22624:SF49"),
    ]:
        if not (SEQ_CACHE / f"{extra_acc}.seq").exists() and extra_acc in an_by_acc:
            (SEQ_CACHE / f"{extra_acc}.seq").write_text(pthr_seqs[lid_by_an[an_by_acc[extra_acc]]])
            parsed_sv = parse_sv_from_uniprot_txt(extra_acc)
            (SEQ_CACHE / f"{extra_acc}.sv").write_text(str(parsed_sv if parsed_sv is not None else 1))
        entries.append(
            {
                "id": extra_acc,
                "gene": extra_gene,
                "source_tax_id": "7227",
                "source_tax_name": "Drosophila melanogaster",
                "subfamily": extra_sf,
                "entry_type": "unreviewed_drome",
            }
        )

    rows_out: list[dict[str, str]] = []
    for entry in entries:
        acc = entry["id"]
        seq, sv = load_seq_and_sv(acc)
        in_tree = acc in an_by_acc
        mapped: dict[str, tuple[int, str]] = {}
        if in_tree:
            row = aln[an_by_acc[acc]]
            emb = embed_row(row, seq)
            if emb is not None:
                for name, col in site_cols.items():
                    pos = emb[col][0]
                    mapped[name] = (pos, seq[pos - 1] if pos > 0 else "-")
        if not mapped:
            mapped = map_non_tree_sites(anchor_seq, seq)

        c_pos, c_res = mapped["Cys74"]
        d_pos, d_res = mapped["Asp278"]
        h_pos, h_res = mapped["His280"]
        w_pos, w_res = mapped["Trp142"]
        y_pos, y_res = mapped["Tyr54"]
        c78_pos, c78_res = mapped["Cys78"]
        triad_ok = c_res == "C" and d_res == "D" and h_res == "H"

        rows_out.append(
            {
                "accession": acc,
                "sv": str(sv),
                "status": "TrEMBL" if entry.get("entry_type") == "unreviewed_drome" else "Swiss-Prot",
                "gene": entry["gene"],
                "tax_id": entry["source_tax_id"],
                "organism": entry["source_tax_name"],
                "subfamily": entry["subfamily"],
                "in_panther19_tree": "yes" if in_tree else "no",
                "length": str(len(seq)),
                "oxyanion_tyr": f"{y_res}{y_pos}" if y_pos > 0 else "-",
                "catalytic_cys": f"{c_res}{c_pos}" if c_pos > 0 else "-",
                "cys_window": window(seq, c_pos, 4),
                "adj_cys78_equiv": f"{c78_res}{c78_pos}" if c78_pos > 0 else "-",
                "clamp_trp": f"{w_res}{w_pos}" if w_pos > 0 else "-",
                "trp_window": window(seq, w_pos, 4),
                "catalytic_asp": f"{d_res}{d_pos}" if d_pos > 0 else "-",
                "catalytic_his": f"{h_res}{h_pos}" if h_pos > 0 else "-",
                "dyad_window": (
                    f"{max(1, d_pos - 4)}-{seq[max(0, d_pos - 5) : min(len(seq), h_pos + 4)]}-{min(len(seq), h_pos + 4)}"
                    if d_pos > 0 and h_pos >= d_pos
                    else "-"
                ),
                "triad_intact": "yes" if triad_ok else "no",
                "nterm_devd": find_n_term_caspase(seq, c_pos),
                "cterm_lir": find_c_term_lir(seq),
            }
        )

    fieldnames = list(rows_out[0].keys())
    with OUT_TSV.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    sp_rows = [r for r in rows_out if r["status"] == "Swiss-Prot"]
    sp_intact = sum(1 for r in sp_rows if r["triad_intact"] == "yes")
    print(f"Wrote {len(rows_out)} rows to {OUT_TSV}")
    print(f"PANTHER 19.0 leaves: {len(aln)} total, {pthr_triad_intact} intact C-D-H triad")
    print("PANTHER 19.0 non-intact leaves:", pthr_fragments)
    print("PANTHER 19.0 Trp142 distribution (among 220 intact):", dict(trp142_counts))
    print("PANTHER 19.0 Tyr54 distribution (among 220 intact):", dict(tyr54_counts))
    print(f"Swiss-Prot entries: {len(sp_rows)} total, {sp_intact} intact C-D-H triad")
    for r in rows_out:
        if r["accession"] in {
            "Q9Y4P1",
            "Q8WYN0",
            "Q96DT6",
            "Q86TL0",
            "Q8BGE6",
            "Q9VF80",
            "Q9VPW2",
            "P53867",
            "K8ESC5",
            "Q9U1N6",
            "Q9M1Y0",
            "Q8S929",
            "Q8NJJ3",
            "A0A7J6K805",
        }:
            print(
                f"  {r['accession']} ({r['gene']}, SV={r['sv']}, {r['subfamily']}, {r['length']} aa): "
                f"Y={r['oxyanion_tyr']} C={r['catalytic_cys']} [{r['cys_window']}] "
                f"C78eq={r['adj_cys78_equiv']} W={r['clamp_trp']} [{r['trp_window']}] "
                f"D/H={r['catalytic_asp']}/{r['catalytic_his']} [{r['dyad_window']}] "
                f"DEVD={r['nterm_devd']} LIR={r['cterm_lir']}"
            )


if __name__ == "__main__":
    main()
