#!/usr/bin/env python3
"""Deterministic sequence and motif survey of PANTHER family PTHR46367 (SGF11 / ATXN7L3).

Reads local cached inputs only (zero network calls):
  1. .cache/panther_release/PANTHER19.0.sqlite (38 tree leaves, MSA, and full sequences)
  2. genes/<org>/<gene>/<gene>-uniprot.txt for out-of-tree reviewed orthologs in this batch
     (yeast SGF11 UniProtKB:Q03067 and Drosophila Sgf11 UniProtKB:Q9VVR6)

Emits `survey.tsv` in the same directory and prints summary counts to stdout.
"""

from __future__ import annotations

import csv
import pathlib
import re
import sqlite3
import zlib

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]
SQLITE_PATH = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
OUT_TSV = HERE / "survey.tsv"

EXTRA_UNIPROT_FILES = [
    ("YEAST", "SGF11", REPO_ROOT / "genes" / "yeast" / "SGF11" / "SGF11-uniprot.txt"),
    ("DROME", "Sgf11", REPO_ROOT / "genes" / "DROME" / "Sgf11" / "Sgf11-uniprot.txt"),
]

ZNF_SGF11_RE = re.compile(r"(C)..(C).{11}(H).{3}(C)")
SCA7_C3H_RE = re.compile(r"(C).{10}(C).{5}(C)..(H)")
LINKER_RE = re.compile(r"(?:PG[LV]D[IV]FG|PNLDIFG|DING)")


def parse_fasta(text: str) -> dict[str, str]:
    records: dict[str, str] = {}
    header: str | None = None
    chunks: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records[header] = "".join(chunks)
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append(line)
    if header is not None:
        records[header] = "".join(chunks)
    return records


def parse_uniprot_flatfile(path: pathlib.Path) -> tuple[str, int, str]:
    txt = path.read_text()
    acc = re.search(r"^AC\s+([A-Z0-9]+);", txt, re.M).group(1)
    ver = int(re.search(r"sequence version (\d+)\.", txt).group(1))
    sq_block = re.search(r"^SQ\s+SEQUENCE[^\n]*\n(.*?)\n//", txt, re.M | re.S).group(1)
    seq = re.sub(r"\s+", "", sq_block)
    return acc, ver, seq


def msa_column_map(aligned: str, full_seq: str) -> dict[int, int]:
    """Map 0-based MSA column index -> 1-based residue index in `full_seq` where uppercase residues align."""
    ungapped_aln = "".join(ch.upper() for ch in aligned if ch != "-")
    offset = full_seq.find(ungapped_aln)
    col_to_pos: dict[int, int] = {}
    if offset >= 0:
        seq_idx = offset
        for col, ch in enumerate(aligned):
            if ch != "-":
                seq_idx += 1
                col_to_pos[col] = seq_idx
        return col_to_pos
    # Fallback when PANTHER MSA trimmed internal lowercase inserts: walk characters greedily
    pos = 0
    for col, ch in enumerate(aligned):
        if ch == "-":
            continue
        target = ch.upper()
        nxt = full_seq.find(target, pos)
        if nxt >= 0:
            col_to_pos[col] = nxt + 1
            pos = nxt + 1
    return col_to_pos


def inspect_sequence(seq: str) -> dict[str, str]:
    m_znf = ZNF_SGF11_RE.search(seq)
    if m_znf:
        c1 = m_znf.start(1) + 1
        c2 = m_znf.start(2) + 1
        h1 = m_znf.start(3) + 1
        c3 = m_znf.start(4) + 1
        # Positions corresponding to yeast Sgf11 Arg78 (c2+2), Arg84 (c2+8), Arg91 (h1+3)
        p_b1, p_b2, p_b3 = c2 + 2, c2 + 8, h1 + 3
        b1 = f"{seq[p_b1 - 1]}{p_b1}" if p_b1 <= len(seq) else "NA"
        b2 = f"{seq[p_b2 - 1]}{p_b2}" if p_b2 <= len(seq) else "NA"
        b3 = f"{seq[p_b3 - 1]}{p_b3}" if p_b3 <= len(seq) else "NA"
        znf_coords = f"C{c1},C{c2},H{h1},C{c3}"
        znf_span = f"{c1}-{c3}:{m_znf.group(0)}"
        basic_coords = f"{b1},{b2},{b3}"
        n_basic = sum(1 for pos in (p_b1, p_b2, p_b3) if pos <= len(seq) and seq[pos - 1] in ("R", "K"))
    else:
        znf_coords = "NONE"
        znf_span = "NONE"
        basic_coords = "NONE"
        n_basic = 0

    m_sca7 = SCA7_C3H_RE.search(seq)
    if m_sca7:
        sc1 = m_sca7.start(1) + 1
        sc2 = m_sca7.start(2) + 1
        sc3 = m_sca7.start(3) + 1
        sh1 = m_sca7.start(4) + 1
        sca7_coords = f"C{sc1},C{sc2},C{sc3},H{sh1}"
        sca7_span = f"{sc1}-{sh1}:{m_sca7.group(0)}"
    else:
        sca7_coords = "NONE"
        sca7_span = "NONE"

    # Search for Sgf73/ATXN7 linker motif within 35 aa upstream of ZnF-Sgf11 (or whole sequence)
    window_end = (m_znf.start(1) if m_znf else len(seq))
    window_start = max(0, window_end - 40)
    m_lnk = LINKER_RE.search(seq[window_start:window_end])
    linker = f"{window_start + m_lnk.start() + 1}:{m_lnk.group(0)}" if m_lnk else "NONE"

    return {
        "has_znf_sgf11": "yes" if m_znf else "no",
        "znf_sgf11_ligands": znf_coords,
        "znf_sgf11_motif": znf_span,
        "acidic_patch_triad": basic_coords,
        "acidic_patch_basic_count": str(n_basic),
        "linker_motif": linker,
        "has_sca7_c3h": "yes" if m_sca7 else "no",
        "sca7_c3h_ligands": sca7_coords,
        "sca7_c3h_motif": sca7_span,
    }


def main() -> None:
    con = sqlite3.connect(SQLITE_PATH)
    cur = con.cursor()
    _, msa_blob, seq_blob = cur.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?", ("PTHR46367",)
    ).fetchone()
    leaves = dict(cur.execute("SELECT an, accession FROM leaf WHERE family = ?", ("PTHR46367",)).fetchall())
    nodes = dict(cur.execute("SELECT an, ptn FROM node WHERE family = ?", ("PTHR46367",)).fetchall())

    msa = parse_fasta(zlib.decompress(msa_blob).decode())
    raw_seqs = parse_fasta(zlib.decompress(seq_blob).decode())
    acc_to_header_seq: dict[str, tuple[str, str]] = {}
    for hdr, sq in raw_seqs.items():
        m_up = re.search(r"UniProtKB=([A-Z0-9]+)", hdr)
        if m_up:
            acc_to_header_seq[m_up.group(1)] = (hdr, sq)
        acc_to_header_seq[hdr] = (hdr, sq)

    # Identify human Q14CW9 (AN17) MSA columns for Cys86, Cys89, His101, Cys105
    _, q14_seq = acc_to_header_seq["Q14CW9"]
    q14_aln = msa["AN17"]
    q14_col_to_pos = msa_column_map(q14_aln, q14_seq)
    pos_to_col = {pos: col for col, pos in q14_col_to_pos.items()}
    sgf11_msa_cols = [pos_to_col[p] for p in (86, 89, 101, 105)]

    rows: list[dict[str, str]] = []
    for an in sorted(msa.keys(), key=lambda x: int(x[2:])):
        uniprot_id = leaves[an]
        ptn = nodes[an]
        hdr, full_seq = acc_to_header_seq[uniprot_id]
        org = hdr.split("|")[0]
        aln = msa[an]
        msa_chars = "".join(aln[c] for c in sgf11_msa_cols)
        msa_intact = "yes" if msa_chars == "CCHC" else "no"
        info = inspect_sequence(full_seq)
        rows.append(
            {
                "source": "PANTHER19.0_tree",
                "an_id": an,
                "ptn_id": ptn,
                "organism": org,
                "uniprot_id": uniprot_id,
                "length": str(len(full_seq)),
                "msa_znf_cols_chars": msa_chars,
                "msa_znf_cchc_aligned": msa_intact,
                **info,
            }
        )

    for org, gene, path in EXTRA_UNIPROT_FILES:
        acc, ver, seq = parse_uniprot_flatfile(path)
        info = inspect_sequence(seq)
        rows.append(
            {
                "source": f"UniProt_reviewed_out_of_tree(v{ver})",
                "an_id": "OUT_OF_TREE",
                "ptn_id": "OUT_OF_TREE",
                "organism": org,
                "uniprot_id": acc,
                "length": str(len(seq)),
                "msa_znf_cols_chars": "NA",
                "msa_znf_cchc_aligned": "NA",
                **info,
            }
        )

    fieldnames = [
        "source",
        "an_id",
        "ptn_id",
        "organism",
        "uniprot_id",
        "length",
        "msa_znf_cols_chars",
        "msa_znf_cchc_aligned",
        "has_znf_sgf11",
        "znf_sgf11_ligands",
        "znf_sgf11_motif",
        "acidic_patch_triad",
        "acidic_patch_basic_count",
        "linker_motif",
        "has_sca7_c3h",
        "sca7_c3h_ligands",
        "sca7_c3h_motif",
    ]
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    tree_rows = [r for r in rows if r["source"] == "PANTHER19.0_tree"]
    print(f"Total surveyed sequences: {len(rows)} ({len(tree_rows)} PANTHER 19.0 tree leaves + {len(rows) - len(tree_rows)} out-of-tree reviewed orthologs)")
    print(
        f"Tree leaves with CCHC aligned at human Q14CW9 MSA columns (Cys86/Cys89/His101/Cys105): "
        f"{sum(r['msa_znf_cchc_aligned'] == 'yes' for r in tree_rows)}/{len(tree_rows)}"
    )
    print(
        f"Tree leaves with canonical C-x(2)-C-x(11)-H-x(3)-C ZnF-Sgf11 in full sequence: "
        f"{sum(r['has_znf_sgf11'] == 'yes' for r in tree_rows)}/{len(tree_rows)}"
    )
    print(
        f"Tree leaves with canonical C-x(10)-C-x(5)-C-x(2)-H SCA7 zinc finger in full sequence: "
        f"{sum(r['has_sca7_c3h'] == 'yes' for r in tree_rows)}/{len(tree_rows)}"
    )
    for r in rows:
        if r["msa_znf_cchc_aligned"] == "no" or r["source"] != "PANTHER19.0_tree":
            print(
                f"  NOTE {r['organism']:6s} {r['uniprot_id']:10s} len={r['length']:4s} "
                f"MSA_cols={r['msa_znf_cols_chars']:4s} full_ZnF={r['znf_sgf11_ligands']} full_SCA7={r['sca7_c3h_ligands']}"
            )


if __name__ == "__main__":
    main()
