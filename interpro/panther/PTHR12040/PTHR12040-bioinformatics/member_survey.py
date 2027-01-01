#!/usr/bin/env python3
"""Reproducible domain-architecture, tail-feature, and interface-residue survey of PANTHER PTHR12040.

Programmatically unions reviewed InterPro-matched members from `PTHR12040-entries.csv` with
PANTHER 19.0 reference-proteome leaves from `.cache/panther/panther-members-19.0.tsv`, parses
in-repository `genes/*/*/*-uniprot.txt` records where available and UniProtKB REST `.txt`
records (cached under gitignored `.cache/uniprot_txt/`) for remaining members, aligns each
member's N-terminal globular core to human ASF1A (`UniProtKB:Q9Y294`, `SV=1`, residues 1-156)
via BLOSUM62 global-to-core alignment, and writes `member_architectures.tsv`.
"""

from __future__ import annotations

import csv
import re
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FAMILY_ID = "PTHR12040"
ENTRIES_CSV = HERE.parent / f"{FAMILY_ID}-entries.csv"
PANTHER_MEMBERS_TSV = ROOT / ".cache/panther/panther-members-19.0.tsv"
TXT_CACHE_DIR = ROOT / ".cache/uniprot_txt"

KEY_Q9Y294_POSITIONS = (36, 37, 54, 62, 63, 64, 94, 108, 112, 145, 147, 153)


def discover_local_uniprot_files() -> dict[str, Path]:
    """Map primary UniProtKB accession -> local `genes/*/*/*-uniprot.txt` path."""
    mapping: dict[str, Path] = {}
    for p in sorted(ROOT.glob("genes/*/*/*-uniprot.txt")):
        with open(p, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("AC   "):
                    acc = line[5:].split(";")[0].strip()
                    if acc:
                        mapping[acc] = p
                    break
    return mapping


def load_family_members() -> tuple[dict[str, str], set[str], set[str]]:
    """Return (accession -> subfamily, entries_csv_set, panther19_set) without hardcoded tables."""
    entries_accs: set[str] = set()
    panther19_accs: set[str] = set()
    subfams: dict[str, str] = {}

    if not ENTRIES_CSV.exists():
        raise FileNotFoundError(f"Missing required InterPro entries file: {ENTRIES_CSV}")
    with open(ENTRIES_CSV, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            acc = row["id"].strip()
            sf = row["subfamily"].strip()
            subfams[acc] = sf
            entries_accs.add(acc)

    if PANTHER_MEMBERS_TSV.exists():
        with open(PANTHER_MEMBERS_TSV, encoding="utf-8") as fh:
            for line in fh:
                if FAMILY_ID in line:
                    parts = line.rstrip("\n").split("\t")
                    if len(parts) >= 2 and parts[1].startswith(FAMILY_ID):
                        acc, sf = parts[0].strip(), parts[1].strip()
                        subfams[acc] = sf
                        panther19_accs.add(acc)

    return subfams, entries_accs, panther19_accs


def fetch_uniprot_txt(acc: str, local_map: dict[str, Path]) -> str:
    if acc in local_map:
        return local_map[acc].read_text(encoding="utf-8")
    cached = TXT_CACHE_DIR / f"{acc}.txt"
    if cached.exists():
        return cached.read_text(encoding="utf-8")
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        txt = resp.read().decode("utf-8")
    TXT_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cached.write_text(txt, encoding="utf-8")
    return txt


def parse_entry(txt: str) -> dict[str, object]:
    lines = txt.splitlines()
    acc = ""
    reviewed = False
    sv = 1
    gene = ""
    organism = ""
    interpro: list[str] = []
    transmem: list[str] = []
    compbias: list[str] = []
    seq_parts: list[str] = []
    in_seq = False

    for i, line in enumerate(lines):
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("AC   ") and not acc:
            acc = line[5:].split(";")[0].strip()
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version\s+(\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   ") and not gene:
            for key in ("Name=", "ORFNames=", "OrderedLocusNames="):
                if key in line:
                    gene = line.split(key, 1)[1].split(";")[0].split("{")[0].strip()
                    break
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].rstrip(".").split(" (")[0].strip()
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("FT   TRANSMEM"):
            transmem.append(line.split()[2])
        elif line.startswith("FT   COMPBIAS"):
            pos = line.split()[2]
            note = ""
            j = i + 1
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            compbias.append(f"{note or 'COMPBIAS'}:{pos}")
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"\s+", "", line))

    seq = "".join(seq_parts)
    return {
        "accession": acc,
        "status": "reviewed" if reviewed else "unreviewed",
        "sv": sv,
        "length": len(seq),
        "gene": gene or "-",
        "organism": organism,
        "has_ipr006818": "IPR006818" in interpro,
        "interpro_domains": ";".join(interpro) if interpro else "none",
        "ft_transmem": ";".join(transmem) if transmem else "none",
        "ft_compbias": ";".join(compbias) if compbias else "none",
        "seq": seq,
    }


def align_core_positions(seq: str, ref_core: str) -> tuple[str, int, float]:
    """Map Q9Y294[1..153] globular-core positions onto target sequence and summarize C-tail."""
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10
    al.extend_gap_score = -0.5
    al.mode = "global"
    al.target_end_gap_score = 0.0
    aln = al.align(seq, ref_core)[0]

    q_to_t: dict[int, int] = {}
    t_blocks, q_blocks = aln.aligned
    for (ts, te), (qs, qe) in zip(t_blocks, q_blocks):
        for k in range(qe - qs):
            q_pos = 1 + qs + k
            t_pos = ts + k + 1
            q_to_t[q_pos] = t_pos

    core_end = q_to_t.get(153, max(q_to_t.values(), default=0))
    mapped_tokens = []
    for hpos in KEY_Q9Y294_POSITIONS:
        tpos = q_to_t.get(hpos)
        mapped_tokens.append(f"{seq[tpos - 1]}{tpos}" if tpos is not None else "-")

    tail = seq[core_end:] if core_end < len(seq) else ""
    tail_len = len(tail)
    acidic_frac = round((tail.count("D") + tail.count("E")) / tail_len, 3) if tail_len > 0 else 0.0
    return "/".join(mapped_tokens), tail_len, acidic_frac


def main() -> None:
    local_map = discover_local_uniprot_files()
    subfams, entries_accs, panther19_accs = load_family_members()
    ref_rec = parse_entry(fetch_uniprot_txt("Q9Y294", local_map))
    ref_core = str(ref_rec["seq"])[:153]

    fieldnames = [
        "accession",
        "sources",
        "status",
        "sv",
        "length",
        "subfamily",
        "gene",
        "organism",
        "has_ipr006818",
        "interpro_domains",
        "ft_transmem",
        "c_tail_len",
        "c_tail_de_frac",
        "core_e36_d37_d54_v62_g63_p64_v94_r108_y112_r145_t147_w153",
    ]

    rows: list[dict[str, object]] = []
    for acc in sorted(subfams):
        rec = parse_entry(fetch_uniprot_txt(acc, local_map))
        mapped_str, tail_len, de_frac = align_core_positions(str(rec["seq"]), ref_core)
        src = ("entries" if acc in entries_accs else "") + (
            "+panther19" if (acc in entries_accs and acc in panther19_accs) else ("panther19" if acc in panther19_accs else "")
        )
        rows.append(
            {
                "accession": acc,
                "sources": src,
                "status": rec["status"],
                "sv": rec["sv"],
                "length": rec["length"],
                "subfamily": subfams[acc],
                "gene": rec["gene"],
                "organism": rec["organism"],
                "has_ipr006818": rec["has_ipr006818"],
                "interpro_domains": rec["interpro_domains"],
                "ft_transmem": rec["ft_transmem"],
                "c_tail_len": tail_len,
                "c_tail_de_frac": f"{de_frac:.3f}",
                "core_e36_d37_d54_v62_g63_p64_v94_r108_y112_r145_t147_w153": mapped_str,
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    for r in rows:
        print("\t".join(str(r[k]) for k in fieldnames))


if __name__ == "__main__":
    main()
