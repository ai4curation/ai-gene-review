#!/usr/bin/env python3
"""Reproducible domain-architecture and functional-site survey of PANTHER PTHR10598.

Dynamically discovers the union of PTHR10598 members from `PTHR10598-entries.csv`
and `.cache/panther/panther-members-19.0.tsv` (falling back to any previously
generated `member_architectures.tsv` when `.cache` is absent, with zero hardcoded
member tables). Parses local `genes/*/*/*-uniprot.txt` files first, then caches
remaining UniProtKB `.txt` records in gitignored `.cache/uniprot_txt/`, and writes
`member_architectures.tsv`.

Quantifies:
1. Absence of any catalytic SET methyltransferase domain (`IPR001214`/`IPR046341`) across all members.
2. Lineage split of the N-terminal PHD (`IPR049455`/`IPR001965`/`IPR019786`) + winged-helix
   DNA-binding domain (`IPR053835`) vs its secondary loss in Saccharomycotina (`P43132`, `Q5AK56`),
   Pezizomycotina (`Q4WEY5`, `Q5AQN1`, `Q2U741`, `H1V216`), and Viridiplantae (`Q9C8J7`,
   `A0A2K1Z316`, `A0A2K2C3N5`).
3. Universal conservation of the C-terminal B30.2/SPRY domain (`IPR003877`/`IPR001870`/`IPR043136`)
   and its RBBP5/Swd1-binding basic pocket (`Arg437`, `Arg461` in canonical human `Q9UBL3` SV=1;
   `Arg183`, `Arg207` in `S. cerevisiae` `P43132` SV=2).
"""

from __future__ import annotations

import csv
import re
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]
FAMILY_ID = "PTHR10598"
ANCHOR_ACC = "Q9UBL3"


def discover_local_uniprot_files() -> dict[str, Path]:
    mapping: dict[str, Path] = {}
    for path in sorted((ROOT / "genes").glob("*/*/*-uniprot.txt")):
        with open(path) as fh:
            for line in fh:
                if line.startswith("AC   "):
                    acc = line[5:].split(";")[0].strip()
                    if acc:
                        mapping[acc] = path
                    break
    return mapping


def discover_members() -> dict[str, str]:
    """Return {accession: subfamily_id} dynamically from PANTHER CSV/TSV sources."""
    subfams: dict[str, str] = {}
    entries_csv = FAMILY_DIR / f"{FAMILY_ID}-entries.csv"
    if entries_csv.exists():
        with open(entries_csv, newline="") as fh:
            for row in csv.DictReader(fh):
                acc = (row.get("id") or "").strip()
                sf = (row.get("subfamily") or f"{FAMILY_ID}:SF0").strip()
                if acc:
                    subfams[acc] = sf

    panther_tsv = ROOT / ".cache/panther/panther-members-19.0.tsv"
    if panther_tsv.exists():
        with open(panther_tsv) as fh:
            for line in fh:
                if FAMILY_ID in line:
                    parts = line.rstrip("\n").split("\t")
                    if len(parts) >= 2 and parts[1].startswith(FAMILY_ID):
                        subfams[parts[0].strip()] = parts[1].strip()

    existing_tsv = HERE / "member_architectures.tsv"
    if existing_tsv.exists():
        with open(existing_tsv, newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                acc = (row.get("accession") or "").strip()
                sf = (row.get("subfamily") or f"{FAMILY_ID}:SF0").strip()
                if acc and acc not in subfams:
                    subfams[acc] = sf

    return subfams


def fetch_uniprot_txt(acc: str, local_files: dict[str, Path]) -> str:
    if acc in local_files:
        return local_files[acc].read_text()
    cache_dir = ROOT / ".cache/uniprot_txt"
    cache_dir.mkdir(parents=True, exist_ok=True)
    cached = cache_dir / f"{acc}.txt"
    if cached.exists() and cached.stat().st_size > 0:
        return cached.read_text()
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        txt = resp.read().decode("utf-8")
    cached.write_text(txt)
    return txt


def parse_entry(txt: str) -> dict[str, object]:
    lines = txt.splitlines()
    acc = ""
    reviewed = False
    sv = 1
    gene = ""
    organism = ""
    tax_id = ""
    interpro: list[str] = []
    pfam: list[str] = []
    domains: list[str] = []
    spry_start: int | None = None
    spry_end: int | None = None
    non_ter: list[str] = []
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
            for key in ("Name=", "OrderedLocusNames=", "ORFNames="):
                if key in line:
                    gene = line.split(key, 1)[1].split(";")[0].split("{")[0].strip()
                    break
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].rstrip(".").split(" (")[0].strip()
        elif line.startswith("OX   NCBI_TaxID=") and not tax_id:
            tax_id = line.split("NCBI_TaxID=", 1)[1].split(";")[0].split()[0].strip()
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("DR   Pfam;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                pfam.append(parts[1])
        elif line.startswith("FT   DOMAIN") or line.startswith("FT   ZN_FING"):
            ftype = line.split()[1]
            pos = line.split()[2]
            note = ftype
            j = i + 1
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            domains.append(f"{note}:{pos}")
            m_pos = re.match(r"(\d+)\.\.(\d+)", pos)
            if m_pos and "SPRY" in note.upper():
                spry_start = int(m_pos.group(1))
                spry_end = int(m_pos.group(2))
        elif line.startswith("FT   NON_TER"):
            non_ter.append(line.split()[2])
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"\s+", "", line))

    seq = "".join(seq_parts)
    ipr_set = set(interpro)
    pf_set = set(pfam)
    has_phd = bool({"IPR049455", "IPR001965", "IPR019786"} & ipr_set or {"PF21257"} & pf_set)
    has_wh = bool({"IPR053835"} & ipr_set or {"PF21198"} & pf_set)
    has_spry = bool({"IPR003877", "IPR001870", "IPR043136"} & ipr_set or {"PF00622"} & pf_set)
    has_set = bool({"IPR001214", "IPR046341"} & ipr_set or {"PF00856"} & pf_set)

    return {
        "accession": acc,
        "status": "reviewed" if reviewed else "unreviewed",
        "sv": sv,
        "length": len(seq),
        "gene": gene or "-",
        "organism": organism,
        "tax_id": tax_id,
        "has_phd": has_phd,
        "has_wh_ipr053835": has_wh,
        "has_spry_ipr003877": has_spry,
        "has_set_domain": has_set,
        "pre_spry_len": (spry_start - 1) if spry_start is not None else len(seq),
        "spry_start": spry_start,
        "spry_end": spry_end,
        "non_ter": ";".join(non_ter) if non_ter else "none",
        "interpro_domains": ";".join(interpro) if interpro else "none",
        "ft_domains": ";".join(domains) if domains else "none",
        "seq": seq,
    }


def make_aligner(semi_global: bool = True) -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10.0
    al.extend_gap_score = -0.5
    al.mode = "global"
    if semi_global:
        al.target_end_gap_score = 0.0
    return al


def align_window_sites(
    target_sub: str,
    target_offset_0based: int,
    ref_seq: str,
    ref_start_1based: int,
    ref_end_1based: int,
    query_positions_1based: tuple[int, ...],
) -> tuple[str, float]:
    """Semi-globally align ref_seq[ref_start..ref_end] into target_sub and extract 1-based full-seq sites."""
    if not target_sub:
        return ("-/" * (len(query_positions_1based) - 1) + "-", 0.0)
    ref_sub = ref_seq[ref_start_1based - 1 : ref_end_1based]
    al = make_aligner(semi_global=True)
    aln = al.align(target_sub, ref_sub)[0]
    q_to_t: dict[int, int] = {}
    identical = 0
    t_blocks, q_blocks = aln.aligned
    for (ts, te), (qs, qe) in zip(t_blocks, q_blocks):
        for k in range(qe - qs):
            t_idx = ts + k
            q_idx = qs + k
            q_to_t[ref_start_1based + q_idx] = target_offset_0based + t_idx + 1
            if target_sub[t_idx] == ref_sub[q_idx]:
                identical += 1
    ident_pct = (100.0 * identical / len(ref_sub)) if ref_sub else 0.0
    tokens = []
    for hpos in query_positions_1based:
        tpos = q_to_t.get(hpos)
        tokens.append(f"{target_sub[tpos - target_offset_0based - 1]}{tpos}" if tpos is not None else "-")
    return ("/".join(tokens), round(ident_pct, 1))


def main() -> None:
    local_files = discover_local_uniprot_files()
    subfams = discover_members()
    if ANCHOR_ACC not in subfams:
        raise RuntimeError(f"Anchor {ANCHOR_ACC} not found in discovered {FAMILY_ID} members")

    anchor_rec = parse_entry(fetch_uniprot_txt(ANCHOR_ACC, local_files))
    anchor_seq = str(anchor_rec["seq"])

    fieldnames = [
        "accession",
        "status",
        "sv",
        "length",
        "subfamily",
        "gene",
        "organism",
        "tax_id",
        "has_phd",
        "has_wh_ipr053835",
        "has_spry_ipr003877",
        "has_set_domain",
        "pre_spry_len",
        "non_ter",
        "wh_sites_k193_k225_k229",
        "pre_spry_wh_ident_pct",
        "spry_sites_y407_r437_q448_r461",
        "spry_ident_pct",
        "interpro_domains",
        "ft_domains",
    ]

    rows = []
    for acc in sorted(subfams):
        rec = parse_entry(fetch_uniprot_txt(acc, local_files))
        seq = str(rec["seq"])
        pre_len = int(rec["pre_spry_len"])
        pre_sub = seq[:pre_len]

        # Align N-terminal WH region (Q9UBL3 161..271: K193, K225, K229) strictly within pre-SPRY segment
        wh_sites, wh_ident = align_window_sites(pre_sub, 0, anchor_seq, 161, 271, (193, 225, 229))
        wh_sites_label = wh_sites if rec["has_wh_ipr053835"] else "no_WH_domain"

        # Align C-terminal SPRY core (Q9UBL3 380..583: Y407, R437, Q448, R461) within SPRY-containing C-half
        spry_offset = max(0, (int(rec["spry_start"]) - 20)) if rec["spry_start"] is not None else 0
        spry_sub = seq[spry_offset:]
        spry_sites, spry_ident = align_window_sites(
            spry_sub, spry_offset, anchor_seq, 380, 583, (407, 437, 448, 461)
        )
        spry_sites_label = spry_sites if rec["has_spry_ipr003877"] else "no_SPRY_domain"

        rows.append(
            {
                "accession": acc,
                "status": rec["status"],
                "sv": rec["sv"],
                "length": rec["length"],
                "subfamily": subfams[acc],
                "gene": rec["gene"],
                "organism": rec["organism"],
                "tax_id": rec["tax_id"],
                "has_phd": rec["has_phd"],
                "has_wh_ipr053835": rec["has_wh_ipr053835"],
                "has_spry_ipr003877": rec["has_spry_ipr003877"],
                "has_set_domain": rec["has_set_domain"],
                "pre_spry_len": pre_len,
                "non_ter": rec["non_ter"],
                "wh_sites_k193_k225_k229": wh_sites_label,
                "pre_spry_wh_ident_pct": wh_ident,
                "spry_sites_y407_r437_q448_r461": spry_sites_label,
                "spry_ident_pct": spry_ident,
                "interpro_domains": rec["interpro_domains"],
                "ft_domains": rec["ft_domains"],
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    with open(out_tsv, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print("\t".join(fieldnames))
    for r in rows:
        print("\t".join(str(r[k]) for k in fieldnames))


if __name__ == "__main__":
    main()
