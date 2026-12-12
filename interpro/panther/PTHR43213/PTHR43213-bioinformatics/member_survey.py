#!/usr/bin/env python3
"""Reproducible domain-architecture, fusion-boundary, and active-site survey of PANTHER PTHR43213.

Inspects:
1. All 506 reviewed Swiss-Prot members in `../PTHR43213-entries.csv` (length and subfamily distribution);
2. All 27 focal reference-proteome members in `.cache/panther/panther-members-19.0.tsv` (`SF5`, `SF10`,
   `SF4`, `SF14`), supplemented with `Q8G4U8` (the sole bacterial fusion in `PTHR43213-entries.csv`) and
   representative PANTHER 19.0 tree leaves from monocot/eudicot subfamilies `SF3` (`Q10DP6`), `SF15`
   (`K4AF44`), and `SF13` (`A0A078GZV2`) (31 total surveyed UniProtKB accessions);
3. Sequence conservation of the Maf catalytic core (`Ser19`, `Ser21`, `Arg24`, `Glu44`, `Lys65`, `Asp88`,
   `Lys100` in human `ASMTL` `O95671`, `SV=3`) and the pyrimidine vs 7-methyl-GTP base-recognition triad
   (`Arg23`/`Thr89`/`Gln179` in `O95671` vs `Trp12`/`Gln70`/`Glu154` in *E. coli* `YceF` `P0A729`, `SV=1`);
4. Conservation and divergence of the C-terminal `ASMT`-like domain in jawed-vertebrate `ASMTL` orthologs
   relative to human acetylserotonin O-methyltransferase `ASMT` (`P46597`, `SV=1`, `PDB:4PSN`).

Run from repository root:
    uv run --project interpro/panther/PTHR43213/PTHR43213-bioinformatics python interpro/panther/PTHR43213/PTHR43213-bioinformatics/member_survey.py
"""

from __future__ import annotations

import csv
import re
import urllib.request
from collections import Counter
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]

KNOWN_PTHR43213_SUBFAMILIES = {
    # 27 focal reference-proteome members from panther-members-19.0.tsv
    "A0A1D8PQN9": "PTHR43213:SF5",
    "A0A8I6AKB0": "PTHR43213:SF5",
    "A0A8J1J1S7": "PTHR43213:SF5",
    "E1BY36": "PTHR43213:SF5",
    "G3MY50": "PTHR43213:SF5",
    "O14141": "PTHR43213:SF5",
    "O95671": "PTHR43213:SF5",
    "P25536": "PTHR43213:SF5",
    "P58630": "PTHR43213:SF5",
    "P9WK27": "PTHR43213:SF5",
    "Q02169": "PTHR43213:SF5",
    "Q18851": "PTHR43213:SF5",
    "Q55G28": "PTHR43213:SF5",
    "Q6GNW7": "PTHR43213:SF5",
    "Q7SXW8": "PTHR43213:SF5",
    "Q86BM0": "PTHR43213:SF5",
    "Q99210": "PTHR43213:SF5",
    "Q9HVU3": "PTHR43213:SF5",
    "P0A729": "PTHR43213:SF10",
    "P58627": "PTHR43213:SF10",
    "Q9HZN2": "PTHR43213:SF10",
    "A0A1P8BDL4": "PTHR43213:SF4",
    "B9HF02": "PTHR43213:SF4",
    "Q54TC5": "PTHR43213:SF4",
    "Q9SKJ9": "PTHR43213:SF4",
    "B9IBF9": "PTHR43213:SF14",
    "F4K330": "PTHR43213:SF14",
    # Additional fusion outlier in PTHR43213-entries.csv + representatives of plant SF3/SF15/SF13
    "Q8G4U8": "PTHR43213:SF5",
    "Q10DP6": "PTHR43213:SF3",
    "K4AF44": "PTHR43213:SF15",
    "A0A078GZV2": "PTHR43213:SF13",
}

LOCAL_UNIPROT = {
    "O95671": ROOT / "genes/human/ASMTL/ASMTL-uniprot.txt",
    "Q86BM0": ROOT / "genes/DROME/CG9515/CG9515-uniprot.txt",
    "Q18851": ROOT / "genes/worm/dod-18/dod-18-uniprot.txt",
    "Q99210": ROOT / "genes/yeast/YOR111W/YOR111W-uniprot.txt",
    "Q02169": ROOT / "genes/BACSU/maf/maf-uniprot.txt",
    "P0A729": ROOT / "genes/ECOLI/yceF/yceF-uniprot.txt",
}

# Human ASMT (P46597, SV=1, PDB:4PSN) active-site & SAM/NAS-pocket reference positions
ASMT_REF_POSITIONS = (108, 143, 146, 210, 233, 235, 252, 255, 256, 260, 301, 327)


def fetch_uniprot_txt(acc: str) -> str:
    if acc in LOCAL_UNIPROT and LOCAL_UNIPROT[acc].exists():
        return LOCAL_UNIPROT[acc].read_text()
    cache_dir = ROOT / ".cache/uniprot_seq"
    cache_txt = cache_dir / f"{acc}.txt"
    if cache_txt.exists():
        return cache_txt.read_text()
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        text = resp.read().decode("utf-8")
    if cache_dir.exists():
        cache_txt.write_text(text)
    return text


def parse_entry(txt: str) -> dict[str, object]:
    lines = txt.splitlines()
    acc = ""
    reviewed = False
    sv = 1
    gene = ""
    organism = ""
    interpro: list[str] = []
    domains: list[str] = []
    sites: list[str] = []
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
        elif line.startswith("FT   DOMAIN"):
            pos = line.split()[2]
            note = ""
            j = i + 1
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            domains.append(f"{note or 'DOMAIN'}:{pos}")
        elif line.startswith(("FT   ACT_SITE", "FT   BINDING")):
            kind = line.split()[1]
            pos = line.split()[2]
            sites.append(f"{kind}:{pos}")
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"\s+", "", line))

    seq = "".join(seq_parts)
    ipr_set = set(interpro)
    has_maf = bool(ipr_set & {"IPR003697", "IPR029001"})
    has_asmt = bool(ipr_set & {"IPR001077", "IPR016461", "IPR012967"})
    has_nudix = "IPR000086" in ipr_set

    if has_asmt:
        arch = "Maf+ASMT_fusion"
    elif has_nudix:
        arch = "Maf+Nudix_fusion"
    elif len(seq) < 140:
        arch = "truncated_Maf_fragment"
    else:
        arch = "single_domain_Maf"

    return {
        "accession": acc,
        "status": "reviewed" if reviewed else "unreviewed",
        "sv": sv,
        "length": len(seq),
        "gene": gene or "-",
        "organism": organism,
        "has_maf_ipr003697": "IPR003697" in ipr_set,
        "has_asmt_fusion": has_asmt,
        "architecture_class": arch,
        "interpro_domains": ";".join(interpro) if interpro else "none",
        "ft_domains": ";".join(domains) if domains else "none",
        "ft_sites": ";".join(sites) if sites else "none",
        "seq": seq,
    }


def _make_aligner(free_target_ends: bool = False) -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10.0
    al.extend_gap_score = -0.5
    al.mode = "global"
    if free_target_ends:
        al.target_end_gap_score = 0.0
    return al


def map_query_positions(
    target_seq: str,
    target_offset: int,
    query_seq: str,
    query_offset: int,
    query_positions_1based: tuple[int, ...],
    free_target_ends: bool = False,
) -> str:
    al = _make_aligner(free_target_ends=free_target_ends)
    aln = al.align(target_seq, query_seq)[0]
    q_to_t: dict[int, int] = {}
    t_blocks, q_blocks = aln.aligned
    for (ts, _te), (qs, qe) in zip(t_blocks, q_blocks):
        for k in range(qe - qs):
            q_to_t[query_offset + qs + k + 1] = target_offset + ts + k + 1
    out = []
    for qpos in query_positions_1based:
        tpos = q_to_t.get(qpos)
        out.append(f"{target_seq[tpos - target_offset - 1]}{tpos}" if tpos is not None else "-")
    return "/".join(out)


def locate_maf_sites(
    seq: str,
    ft_domains: str,
    templates: list[tuple[str, int, tuple[int, ...], tuple[int, ...]]],
) -> tuple[str, str]:
    """Map Maf catalytic and specificity positions using the closest crystallographic Maf template.

    Templates (Tchigvintsev et al., 2013, PMID:24210219):
      - Human ASMTL-Maf O95671[11..223] (PDB:2P5X): cat (19,21,24,44,65,88,100), spec (23,89,179)
      - B. subtilis Maf Q02169[1..189]  (PDB:1EX2/4HEB): cat (9,11,14,34,53,70,82), spec (13,71,153)
      - E. coli YceF P0A729[1..194]     (PDB:4JHC): cat (8,10,13,33,52,69,81), spec (12,70,154)
    """
    m_dom = re.search(r"(?:Maf|dTTP/UTP pyrophosphatase)[^:]*:(\d+)\.\.(\d+)", ft_domains, re.I)
    if m_dom:
        start = max(1, int(m_dom.group(1)) - 5)
        end = min(len(seq), int(m_dom.group(2)) + 10)
        offset = start - 1
        sub = seq[offset:end]
        free_ends = False
    elif len(seq) > 350 and "Nudix" in ft_domains:
        offset = 0
        sub = seq[:300]
        free_ends = True
    elif len(seq) > 300:
        offset = 0
        sub = seq[:265]
        free_ends = True
    else:
        offset = 0
        sub = seq
        free_ends = True

    al = _make_aligner(free_target_ends=free_ends)
    best_tpl = max(templates, key=lambda tpl: al.score(sub, tpl[0]))
    ref_seq, ref_off, cat_pos, spec_pos = best_tpl
    catalytic = map_query_positions(sub, offset, ref_seq, ref_off, cat_pos, free_target_ends=free_ends)
    specificity = map_query_positions(sub, offset, ref_seq, ref_off, spec_pos, free_target_ends=free_ends)
    return catalytic, specificity


def locate_asmt_sites(seq: str, has_asmt: bool, ref_p46597: str) -> str:
    """Map human ASMT P46597[1..345] NAS/SAM/catalytic positions onto C-terminal fusion region."""
    if not has_asmt or len(seq) < 400:
        return "no_ASMT_domain"
    offset = 260
    sub = seq[offset:]
    return map_query_positions(sub, offset, ref_p46597, 0, ASMT_REF_POSITIONS, free_target_ends=True)


def summarize_entries_csv() -> dict[str, object]:
    entries_csv = FAMILY_DIR / "PTHR43213-entries.csv"
    with open(entries_csv) as f:
        rows = list(csv.DictReader(f))
    by_sf = Counter(r["subfamily"] for r in rows)
    lengths = [int(r["length"]) for r in rows]
    fusions = [r for r in rows if int(r["length"]) > 260]
    single_lengths = [int(r["length"]) for r in rows if int(r["length"]) <= 260]
    return {
        "total_reviewed": len(rows),
        "by_subfamily": dict(sorted(by_sf.items())),
        "single_domain_count": len(single_lengths),
        "single_domain_min_max": (min(single_lengths), max(single_lengths)),
        "fusions_gt_260": [(r["id"], r["gene"], r["source_tax_name"], int(r["length"]), r["subfamily"]) for r in fusions],
    }


def main() -> None:
    subfams = dict(KNOWN_PTHR43213_SUBFAMILIES)
    panther_tsv = ROOT / ".cache/panther/panther-members-19.0.tsv"
    if panther_tsv.exists():
        with open(panther_tsv) as f:
            for line in f:
                if "PTHR43213" in line:
                    parts = line.rstrip("\n").split("\t")
                    if len(parts) >= 2 and parts[1].startswith("PTHR43213"):
                        subfams[parts[0]] = parts[1]

    ref_o95671 = parse_entry(fetch_uniprot_txt("O95671"))
    ref_q02169 = parse_entry(fetch_uniprot_txt("Q02169"))
    ref_p0a729 = parse_entry(fetch_uniprot_txt("P0A729"))
    maf_templates = [
        (str(ref_o95671["seq"])[10:223], 10, (19, 21, 24, 44, 65, 88, 100), (23, 89, 179)),
        (str(ref_q02169["seq"]), 0, (9, 11, 14, 34, 53, 70, 82), (13, 71, 153)),
        (str(ref_p0a729["seq"]), 0, (8, 10, 13, 33, 52, 69, 81), (12, 70, 154)),
    ]
    ref_p46597 = str(parse_entry(fetch_uniprot_txt("P46597"))["seq"])

    fieldnames = [
        "accession",
        "status",
        "sv",
        "length",
        "subfamily",
        "architecture_class",
        "gene",
        "organism",
        "has_maf_ipr003697",
        "has_asmt_fusion",
        "interpro_domains",
        "ft_domains",
        "maf_catalytic_s19_s21_r24_e44_k65_d88_k100",
        "maf_specificity_r23_t89_q179",
        "asmt_pocket_y108_f143_i146_d210_q233_d235_r252_h255_d256_g260_n301_y327",
    ]

    rows = []
    for acc in sorted(subfams, key=lambda a: (subfams[a], a)):
        rec = parse_entry(fetch_uniprot_txt(acc))
        cat_sites, spec_sites = locate_maf_sites(
            str(rec["seq"]), str(rec["ft_domains"]), maf_templates
        )
        asmt_sites = locate_asmt_sites(
            str(rec["seq"]), bool(rec["has_asmt_fusion"]), ref_p46597
        )
        rows.append(
            {
                "accession": acc,
                "status": rec["status"],
                "sv": rec["sv"],
                "length": rec["length"],
                "subfamily": subfams[acc],
                "architecture_class": rec["architecture_class"],
                "gene": rec["gene"],
                "organism": rec["organism"],
                "has_maf_ipr003697": rec["has_maf_ipr003697"],
                "has_asmt_fusion": rec["has_asmt_fusion"],
                "interpro_domains": rec["interpro_domains"],
                "ft_domains": rec["ft_domains"],
                "maf_catalytic_s19_s21_r24_e44_k65_d88_k100": cat_sites,
                "maf_specificity_r23_t89_q179": spec_sites,
                "asmt_pocket_y108_f143_i146_d210_q233_d235_r252_h255_d256_g260_n301_y327": asmt_sites,
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    with open(out_tsv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    csv_summary = summarize_entries_csv()
    print("=== PTHR43213-entries.csv (Reviewed Swiss-Prot) Summary ===")
    print(f"Total reviewed entries: {csv_summary['total_reviewed']}")
    print(f"Subfamily counts: {csv_summary['by_subfamily']}")
    print(
        f"Single-domain Maf entries (<=260 aa): {csv_summary['single_domain_count']} "
        f"(length range {csv_summary['single_domain_min_max'][0]}..{csv_summary['single_domain_min_max'][1]} aa)"
    )
    print(f"Multi-domain fusions (>260 aa): {csv_summary['fusions_gt_260']}")
    print("\n=== Human ASMT (P46597) Reference Positions ===")
    p46597_ref = "/".join(f"{ref_p46597[p - 1]}{p}" for p in ASMT_REF_POSITIONS)
    print(f"P46597 (ASMT): {p46597_ref}")
    print("\n=== Surveyed PTHR43213 Members (member_architectures.tsv) ===")
    for r in rows:
        print("\t".join(str(r[k]) for k in fieldnames))


if __name__ == "__main__":
    main()
