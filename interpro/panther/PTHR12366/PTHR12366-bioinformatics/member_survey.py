#!/usr/bin/env python3
"""Reproducible domain-architecture, active-site, Ca2+-motif, and teleost-paralog survey of PANTHER PTHR12366.

Surveys all 32 PANTHER 19.0 reference-proteome tree leaves of `PANTHER:PTHR12366`
(*ASPARTYL/ASPARAGINYL BETA-HYDROXYLASE*, encompassing all 3 reviewed Swiss-Prot
entries in `PTHR12366-entries.csv`) across subfamilies `PTHR12366:SF33`,
`PTHR12366:SF32`, and `PTHR12366:SF29`, plus a dedicated teleost paralog audit
(`teleost_paralog_audit.tsv`) covering all 14 *Danio rerio* `PTHR12366` UniProtKB
entries across Chromosome 2 (`asph`, `ZFIN:ZDB-GENE-031112-5`, `SF32`) and
Chromosome 7 (`unm_hu7910`, `ZFIN:ZDB-GENE-120727-22`, `SF33`, omitted from the
PANTHER 19.0 reference-proteome tree) alongside *Oryzias latipes* `H2LDM2` (`SF33`)
and `A0A3B3H6K5` (`SF32`).

Reads cached `genes/*/*/*-uniprot.txt` and `.cache/uniprot_txt/*.txt` records first,
falling back to UniProtKB REST `.txt` retrieval when run outside a populated cache,
and writes `member_architectures.tsv` and `teleost_paralog_audit.tsv` quantifying:
1. Domain architecture: N-terminal cytoplasmic tail + single-pass type II ER
   transmembrane helix (`FT TRANSMEM`), luminal tetratricopeptide-repeat (`TPR`)
   substrate-recognition domain, and C-terminal `IPR007803` (`Asp_Arg_Hydrox`)
   double-stranded beta-helix dioxygenase domain;
2. Unfiltered full-sequence Smith-Waterman alignment (`BLOSUM62`, gap open `-10.0`,
   extend `-0.5`) of human `ASPH` oxygenase domain (`UniProtKB:Q12797`, `SV=3`,
   residues `560..758`) against the **entire full-length sequence** of every member
   (no `IPR007803` gate and no C-terminal window truncation), reporting both the
   raw `oxygenase_alignment_score` and 1-based mapped coordinates of the atypical
   two-histidine Fe(II)-coordinating dyad (`His679`, `His725`, `Gly681`, `Asp721`)
   and 2-oxoglutarate/substrate pocket (`Ser668`, `Arg688`, `His690`, `Arg735`);
3. Full-length ungapped motif scan across **every residue (`1..len(seq)`, up to
   1,451 aa)** for the vertebrate luminal EF-hand-like acidic Ca2+-binding motif
   (`91-DADGDGDFDVDDAK-104` in `Q12797`);
4. Locus-level verification of teleost `SF32` vs `SF33` retention across *Danio rerio*
   and *Oryzias latipes*.
"""

from __future__ import annotations

import csv
import re
import urllib.error
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

# Complete 32-leaf membership of PANTHER 19.0 PTHR12366 tree
# (recorded from PTHR12366-tree-nodes.yaml and .cache/panther/panther-members-19.0.tsv)
PTHR12366_MEMBERS: list[tuple[str, str, str, str]] = [
    # (accession, panther_leaf, panther_subfamily, fallback_organism)
    ("Q12797", "PTN002487747", "PTHR12366:SF33", "Homo sapiens"),
    ("H2R9T3", "PTN000271192", "PTHR12366:SF33", "Pan troglodytes"),
    ("G3R0I3", "PTN002644235", "PTHR12366:SF33", "Gorilla gorilla gorilla"),
    ("A0A1D5QPK7", "PTN000271193", "PTHR12366:SF33", "Macaca mulatta"),
    ("Q8BSY0", "PTN000271227", "PTHR12366:SF33", "Mus musculus"),
    ("A0A096MKE0", "PTN002285968", "PTHR12366:SF33", "Rattus norvegicus"),
    ("Q28056", "PTN007571015", "PTHR12366:SF33", "Bos taurus"),
    ("A0A287AT82", "PTN001390360", "PTHR12366:SF33", "Sus scrofa"),
    ("A0A3Q2LSJ6", "PTN001390361", "PTHR12366:SF33", "Equus caballus"),
    ("A0A2I2U3C8", "PTN007571017", "PTHR12366:SF33", "Felis catus"),
    ("A0A8I3Q886", "PTN001390362", "PTHR12366:SF33", "Canis lupus familiaris"),
    ("A0A5F8GBT5", "PTN001390363", "PTHR12366:SF33", "Monodelphis domestica"),
    ("F6R408", "PTN001390364", "PTHR12366:SF33", "Ornithorhynchus anatinus"),
    ("A0A8V0XMH1", "PTN008994611", "PTHR12366:SF33", "Gallus gallus"),
    ("A0A6I8QPT2", "PTN008536962", "PTHR12366:SF33", "Xenopus tropicalis"),
    ("H2LDM2", "PTN002644240", "PTHR12366:SF33", "Oryzias latipes"),
    ("W5MCE1", "PTN002644242", "PTHR12366:SF33", "Lepisosteus oculatus"),
    ("A0A8M2BAF4", "PTN000271245", "PTHR12366:SF32", "Danio rerio"),
    ("A0A3B3H6K5", "PTN007571019", "PTHR12366:SF32", "Oryzias latipes"),
    ("A0A8J1L2N8", "PTN008994610", "PTHR12366:SF32", "Xenopus laevis"),
    ("A0A9J7KHK6", "PTN008994612", "PTHR12366:SF29", "Branchiostoma floridae"),
    ("A0A7M7N1L0", "PTN008536963", "PTHR12366:SF29", "Strongylocentrotus purpuratus"),
    ("A0A0B4KFS5", "PTN002285971", "PTHR12366:SF29", "Drosophila melanogaster"),
    ("A0A1S4GQG5", "PTN008536965", "PTHR12366:SF29", "Anopheles gambiae"),
    ("D7GY40", "PTN002644244", "PTHR12366:SF29", "Tribolium castaneum"),
    ("E9FVV3", "PTN002285972", "PTHR12366:SF29", "Daphnia pulex"),
    ("A8WHT8", "PTN000567223", "PTHR12366:SF29", "Caenorhabditis elegans"),
    ("A8X477", "PTN001390370", "PTHR12366:SF29", "Caenorhabditis briggsae"),
    ("A0A8R1V5Y8", "PTN008994614", "PTHR12366:SF29", "Pristionchus pacificus"),
    ("A7SR93", "PTN000961836", "PTHR12366:SF29", "Nematostella vectensis"),
    ("B3SA42", "PTN000961837", "PTHR12366:SF29", "Trichoplax adhaerens"),
    ("B8C852", "PTN000961845", "PTHR12366:SF29", "Thalassiosira pseudonana"),
]

# Complete Danio rerio (UP000000437, 14 PTHR12366 entries across two chromosomes)
# and Oryzias latipes (UP000001038, 2 PTHR12366 entries) paralog audit set
TELEOST_PARALOG_ENTRIES: list[tuple[str, str]] = [
    # Danio rerio ZDB-GENE-120727-22 (unm_hu7910, Chromosome 7, PTHR12366:SF33 — omitted from PANTHER 19.0 tree)
    ("A0A2R8QJF6", "omitted_from_panther19_tree"),
    ("A0AC58G151", "omitted_from_panther19_tree"),
    ("A0AC58G174", "omitted_from_panther19_tree"),
    # Danio rerio ZDB-GENE-031112-5 (asph, Chromosome 2, PTHR12366:SF32 — PTN000271245 = A0A8M2BAF4)
    ("A0A8M2BAF4", "PTN000271245"),
    ("A0A8M2BAT0", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("B0S5J7", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AC58GF50", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0A8M2BAF1", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AC58GF75", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AB32TW51", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0A8M2BAJ6", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AC58GF97", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AC58GF77", "additional_isoform_of_ZDB-GENE-031112-5"),
    ("A0AC58GF81", "additional_isoform_of_ZDB-GENE-031112-5"),
    # Oryzias latipes reference-proteome paralog pair
    ("H2LDM2", "PTN002644240"),
    ("A0A3B3H6K5", "PTN007571019"),
]

LOCAL_UNIPROT: dict[str, Path] = {
    "Q12797": ROOT / "genes/human/ASPH/ASPH-uniprot.txt",
    "Q28056": ROOT / "genes/BOVIN/ASPH/ASPH-uniprot.txt",
    "Q8BSY0": ROOT / "genes/mouse/Asph/Asph-uniprot.txt",
    "A0A8M2BAF4": ROOT / "genes/DANRE/asph/asph-uniprot.txt",
    "A0A0B4KFS5": ROOT / "genes/DROME/Asph/Asph-uniprot.txt",
    "A8WHT8": ROOT / "genes/worm/K09A9.6/K09A9.6-uniprot.txt",
}

# Human Q12797 (SV=3, 758 aa) C-terminal oxygenase domain (560..758) active-site coordinates
ANCHOR_CATALYTIC_POSITIONS: list[int] = [668, 679, 681, 688, 690, 721, 725, 735]
HUMAN_CA_MOTIF = "DADGDGDFDVDDAK"  # Q12797 residues 91..104
OXYGENASE_SCORE_THRESHOLD = 140.0


def load_entries_csv_set() -> set[str]:
    entries_path = HERE.parent / "PTHR12366-entries.csv"
    if not entries_path.exists():
        return set()
    with entries_path.open(newline="") as fh:
        return {row["id"].strip() for row in csv.DictReader(fh) if row.get("id")}


def fetch_uniprot_txt(acc: str) -> str | None:
    if acc in LOCAL_UNIPROT and LOCAL_UNIPROT[acc].exists():
        return LOCAL_UNIPROT[acc].read_text()
    cache_dir = ROOT / ".cache/uniprot_txt"
    cache_txt = cache_dir / f"{acc}.txt"
    if cache_txt.exists():
        txt = cache_txt.read_text()
        return txt if txt.startswith("ID   ") else None
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            txt = resp.read().decode("utf-8")
            if txt.startswith("ID   "):
                cache_dir.mkdir(parents=True, exist_ok=True)
                cache_txt.write_text(txt)
                return txt
            return None
    except urllib.error.HTTPError as exc:
        if exc.code in (400, 404, 410):
            return None
        raise


def parse_uniprot_txt(txt: str) -> dict[str, object]:
    lines = txt.splitlines()
    reviewed = False
    sv = 1
    gene = ""
    gene_source = ""
    organism = ""
    zfin_id = ""
    gene_id = ""
    ensembl_gene = ""
    chromosome = ""
    panther_sfs: list[str] = []
    interpro: list[str] = []
    transmem: list[str] = []
    domains: list[str] = []
    repeats: list[str] = []
    seq_parts: list[str] = []
    in_seq = False

    for i, line in enumerate(lines):
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version\s+(\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   "):
            if not gene:
                for key in ("Name=", "ORFNames=", "OrderedLocusNames="):
                    if key in line:
                        part = line.split(key, 1)[1]
                        gene = re.split(r"[;{ ]", part)[0].strip()
                        if gene:
                            break
            if "{ECO:" in line and not gene_source:
                m = re.search(r"\{([^}]+)\}", line)
                if m:
                    gene_source = m.group(1)
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].strip().rstrip(".")
            organism = re.sub(r"\s*\([^)]*\)\s*$", "", organism)
        elif line.startswith("DR   ZFIN;") and not zfin_id:
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                zfin_id = parts[1]
        elif line.startswith("DR   GeneID;") and not gene_id:
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                gene_id = parts[1]
        elif line.startswith("DR   Ensembl;") and not ensembl_gene:
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 4:
                ensembl_gene = parts[3].split()[0]
        elif line.startswith("DR   Proteomes;") and not chromosome:
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 3:
                chromosome = parts[2]
        elif line.startswith("DR   PANTHER;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2 and ":SF" in parts[1]:
                panther_sfs.append(parts[1])
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip() for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("FT   TRANSMEM"):
            m = re.search(r"(\d+\.\.\d+)", line)
            if m:
                transmem.append(m.group(1))
        elif line.startswith("FT   DOMAIN"):
            m = re.search(r"(\d+\.\.\d+)", line)
            coord = m.group(1) if m else "?"
            note = ""
            for j in range(i + 1, min(i + 4, len(lines))):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
            domains.append(f"{note or 'DOMAIN'}:{coord}")
        elif line.startswith("FT   REPEAT"):
            m = re.search(r"(\d+\.\.\d+)", line)
            coord = m.group(1) if m else "?"
            note = ""
            for j in range(i + 1, min(i + 4, len(lines))):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
            repeats.append(f"{note or 'REPEAT'}:{coord}")
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"[\s\d]+", "", line))

    return {
        "reviewed": reviewed,
        "seq_version": sv,
        "gene_symbol": gene or "-",
        "gene_source": gene_source or "-",
        "organism": organism,
        "zfin_id": zfin_id or "-",
        "gene_id": gene_id or "-",
        "ensembl_gene": ensembl_gene or "-",
        "chromosome": chromosome or "-",
        "panther_sf": ";".join(panther_sfs) if panther_sfs else "-",
        "interpro": interpro,
        "transmem": transmem,
        "domains": domains,
        "repeats": repeats,
        "seq": "".join(seq_parts),
    }


def make_local_aligner() -> Align.PairwiseAligner:
    aligner = Align.PairwiseAligner()
    aligner.mode = "local"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5
    return aligner


def map_catalytic_residues(
    aligner: Align.PairwiseAligner,
    anchor_oxy: str,
    anchor_offset: int,
    target_seq: str,
) -> tuple[float, dict[int, str]]:
    """Align Q12797 oxygenase domain (560..758) against full-length target_seq without domain pre-filtering."""
    if not target_seq:
        return 0.0, {p: "-" for p in ANCHOR_CATALYTIC_POSITIONS}

    aln = aligner.align(anchor_oxy, target_seq)[0]
    score = round(float(aln.score), 1)
    if score < OXYGENASE_SCORE_THRESHOLD:
        return score, {p: "-" for p in ANCHOR_CATALYTIC_POSITIONS}

    q_blocks, t_blocks = aln.aligned
    q_to_t: dict[int, int] = {}
    for (qs, qe), (ts, te) in zip(q_blocks, t_blocks):
        for offset in range(qe - qs):
            q_pos_1based = anchor_offset + qs + offset + 1
            t_pos_1based = ts + offset + 1
            q_to_t[q_pos_1based] = t_pos_1based

    mapped: dict[int, str] = {}
    for pos in ANCHOR_CATALYTIC_POSITIONS:
        if pos in q_to_t:
            t_pos = q_to_t[pos]
            mapped[pos] = f"{target_seq[t_pos - 1]}{t_pos}"
        else:
            mapped[pos] = "-"
    return score, mapped


def detect_luminal_ca_motif(seq: str) -> str:
    """Scan full-length sequence (1..len(seq)) for the vertebrate EF-hand-like Ca2+-binding 14-mer.

    Searches every 14-residue window across the entire sequence (no N-terminal residue cap)
    for >=8/14 identities with human `DADGDGDFDVDDAK` (requiring conserved G4, G6 and >=5
    acidic Asp/Glu residues). Returns `<start>-<14mer>-<end>` or `absent`.
    """
    if len(seq) < len(HUMAN_CA_MOTIF):
        return "absent"
    best_hit = None
    best_ident = 0
    for idx in range(0, len(seq) - len(HUMAN_CA_MOTIF) + 1):
        window = seq[idx : idx + len(HUMAN_CA_MOTIF)]
        ident = sum(a == b for a, b in zip(window, HUMAN_CA_MOTIF))
        acidic = sum(ch in ("D", "E") for ch in window)
        if ident >= 8 and acidic >= 5 and window[3] == "G" and window[5] == "G":
            if ident > best_ident:
                best_ident = ident
                best_hit = f"{idx + 1}-{window}-{idx + len(HUMAN_CA_MOTIF)}"
    return best_hit or "absent"


def classify_architecture(
    uniprot_status: str,
    oxy_score: float,
    has_ipr007803: bool,
    transmem: list[str],
    ca_motif: str,
    mapped: dict[int, str],
) -> str:
    if uniprot_status != "active":
        return "deleted_uniprot_record"
    has_oxygenase_fold = oxy_score >= OXYGENASE_SCORE_THRESHOLD
    if has_oxygenase_fold != has_ipr007803:
        raise RuntimeError(
            f"Discordance between full-sequence oxygenase alignment (score={oxy_score}) "
            f"and IPR007803 ({has_ipr007803})"
        )
    if not has_oxygenase_fold:
        if transmem and ca_motif != "absent":
            return "non_catalytic_TM_Ca_motif_paralog_no_dioxygenase"
        return "non_catalytic_truncated_no_dioxygenase"

    intact_core = (
        mapped[679].startswith("H")
        and mapped[721].startswith("D")
        and mapped[725].startswith("H")
        and mapped[735].startswith("R")
    )
    if not intact_core:
        return "catalytically_substituted_pseudoenzyme_dioxygenase"
    if transmem and ca_motif != "absent":
        return "full_length_TM_Ca_motif_TPR_dioxygenase"
    if not transmem and ca_motif == "absent":
        return "N_truncated_or_leaderless_TPR_dioxygenase"
    return "invertebrate_TM_TPR_dioxygenase_no_Ca_motif"


def main() -> None:
    entries_csv_accs = load_entries_csv_set()
    anchor_txt = fetch_uniprot_txt("Q12797")
    if not anchor_txt:
        raise RuntimeError("Anchor human ASPH record Q12797 not found")
    anchor_info = parse_uniprot_txt(anchor_txt)
    anchor_seq = str(anchor_info["seq"])
    anchor_offset = 559  # 0-based start of residue 560
    anchor_oxy = anchor_seq[anchor_offset:]

    aligner = make_local_aligner()
    out_path = HERE / "member_architectures.tsv"

    fieldnames = [
        "accession",
        "gene_symbol",
        "organism",
        "reviewed",
        "in_entries_csv",
        "panther_leaf",
        "panther_subfamily",
        "uniprot_status",
        "length",
        "seq_version",
        "has_ipr007803_dioxygenase",
        "has_ipr039038_asph_family",
        "has_tpr_repeats",
        "interpro_domains",
        "ft_transmem",
        "ft_domains_repeats",
        "luminal_ef_like_ca_motif",
        "oxygenase_alignment_score",
        "aligned_S668_H679_G681_R688_H690_D721_H725_R735",
        "architecture_class",
    ]

    rows: list[dict[str, object]] = []
    for acc, leaf, sf, fallback_org in PTHR12366_MEMBERS:
        txt = fetch_uniprot_txt(acc)
        if txt is None:
            rows.append(
                {
                    "accession": acc,
                    "gene_symbol": "-",
                    "organism": fallback_org,
                    "reviewed": False,
                    "in_entries_csv": acc in entries_csv_accs,
                    "panther_leaf": leaf,
                    "panther_subfamily": sf,
                    "uniprot_status": "deleted_in_uniprot",
                    "length": 0,
                    "seq_version": 0,
                    "has_ipr007803_dioxygenase": False,
                    "has_ipr039038_asph_family": False,
                    "has_tpr_repeats": False,
                    "interpro_domains": "none",
                    "ft_transmem": "none",
                    "ft_domains_repeats": "none",
                    "luminal_ef_like_ca_motif": "absent",
                    "oxygenase_alignment_score": 0.0,
                    "aligned_S668_H679_G681_R688_H690_D721_H725_R735": "-/-/-/-/-/-/-/-",
                    "architecture_class": "deleted_uniprot_record",
                }
            )
            continue

        info = parse_uniprot_txt(txt)
        seq = str(info["seq"])
        interpro_list = list(info["interpro"])  # type: ignore[arg-type]
        transmem_list = list(info["transmem"])  # type: ignore[arg-type]
        domains_list = list(info["domains"])  # type: ignore[arg-type]
        repeats_list = list(info["repeats"])  # type: ignore[arg-type]

        has_ipr007803 = "IPR007803" in interpro_list
        has_ipr039038 = "IPR039038" in interpro_list
        has_tpr = any(ipr in interpro_list for ipr in ("IPR011990", "IPR013026", "IPR019734")) or bool(
            repeats_list
        )

        oxy_score, mapped = map_catalytic_residues(aligner, anchor_oxy, anchor_offset, seq)
        ca_motif = detect_luminal_ca_motif(seq)
        arch_class = classify_architecture("active", oxy_score, has_ipr007803, transmem_list, ca_motif, mapped)

        aligned_str = "/".join(mapped[p] for p in ANCHOR_CATALYTIC_POSITIONS)
        ft_dom_rep = ";".join(domains_list + [f"TPR_count={len(repeats_list)}"] if repeats_list else domains_list)

        rows.append(
            {
                "accession": acc,
                "gene_symbol": info["gene_symbol"],
                "organism": info["organism"] or fallback_org,
                "reviewed": info["reviewed"],
                "in_entries_csv": acc in entries_csv_accs,
                "panther_leaf": leaf,
                "panther_subfamily": sf,
                "uniprot_status": "active",
                "length": len(seq),
                "seq_version": info["seq_version"],
                "has_ipr007803_dioxygenase": has_ipr007803,
                "has_ipr039038_asph_family": has_ipr039038,
                "has_tpr_repeats": has_tpr,
                "interpro_domains": ";".join(interpro_list) if interpro_list else "none",
                "ft_transmem": ";".join(transmem_list) if transmem_list else "none",
                "ft_domains_repeats": ft_dom_rep if ft_dom_rep else "none",
                "luminal_ef_like_ca_motif": ca_motif,
                "oxygenase_alignment_score": oxy_score,
                "aligned_S668_H679_G681_R688_H690_D721_H725_R735": aligned_str,
                "architecture_class": arch_class,
            }
        )

    with out_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path.relative_to(ROOT)}")

    teleost_out = HERE / "teleost_paralog_audit.tsv"
    teleost_fields = [
        "accession",
        "organism",
        "gene_symbol",
        "gene_symbol_source",
        "zfin_id",
        "ncbi_gene_id",
        "ensembl_gene",
        "chromosome",
        "panther_subfamily",
        "panther19_tree_status",
        "length",
        "seq_version",
        "has_ipr007803_dioxygenase",
        "has_tpr_repeats",
        "ft_transmem",
        "luminal_ef_like_ca_motif",
        "oxygenase_alignment_score",
        "aligned_S668_H679_G681_R688_H690_D721_H725_R735",
    ]
    teleost_rows: list[dict[str, object]] = []
    for acc, tree_status in TELEOST_PARALOG_ENTRIES:
        txt = fetch_uniprot_txt(acc)
        if txt is None:
            raise RuntimeError(f"Expected teleost UniProt record {acc} not found")
        info = parse_uniprot_txt(txt)
        seq = str(info["seq"])
        interpro_list = list(info["interpro"])  # type: ignore[arg-type]
        transmem_list = list(info["transmem"])  # type: ignore[arg-type]
        repeats_list = list(info["repeats"])  # type: ignore[arg-type]
        has_ipr007803 = "IPR007803" in interpro_list
        has_tpr = any(ipr in interpro_list for ipr in ("IPR011990", "IPR013026", "IPR019734")) or bool(
            repeats_list
        )
        oxy_score, mapped = map_catalytic_residues(aligner, anchor_oxy, anchor_offset, seq)
        ca_motif = detect_luminal_ca_motif(seq)
        teleost_rows.append(
            {
                "accession": acc,
                "organism": info["organism"],
                "gene_symbol": info["gene_symbol"],
                "gene_symbol_source": info["gene_source"],
                "zfin_id": info["zfin_id"],
                "ncbi_gene_id": info["gene_id"],
                "ensembl_gene": info["ensembl_gene"],
                "chromosome": info["chromosome"],
                "panther_subfamily": info["panther_sf"],
                "panther19_tree_status": tree_status,
                "length": len(seq),
                "seq_version": info["seq_version"],
                "has_ipr007803_dioxygenase": has_ipr007803,
                "has_tpr_repeats": has_tpr,
                "ft_transmem": ";".join(transmem_list) if transmem_list else "none",
                "luminal_ef_like_ca_motif": ca_motif,
                "oxygenase_alignment_score": oxy_score,
                "aligned_S668_H679_G681_R688_H690_D721_H725_R735": "/".join(
                    mapped[p] for p in ANCHOR_CATALYTIC_POSITIONS
                ),
            }
        )

    with teleost_out.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=teleost_fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(teleost_rows)

    print(f"Wrote {len(teleost_rows)} rows to {teleost_out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
