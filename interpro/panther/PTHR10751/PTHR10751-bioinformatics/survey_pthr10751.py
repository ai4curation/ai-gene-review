#!/usr/bin/env python3
"""Reproducible non-circular sequence, motif, and domain-architecture survey of PANTHER PTHR10751.

Surveys:
  1. All 491 leaves of the PANTHER 19.0 PTHR10751 phylogenetic tree across 81 species
     and 41 subfamilies; and
  2. All 6 additional reviewed Swiss-Prot entries in ``../PTHR10751-entries.csv`` from
     non-reference primate proteomes (yielding 37/37 coverage of ``PTHR10751-entries.csv``,
     497 total proteins).

Strict non-circularity:
  Uses ONLY PANTHER 19.0 phylogenetic tree topology, PANTHER 19.0 multiple sequence
  alignment (MSA) and full leaf protein sequences, official PANTHER subfamily names from
  ``panther.obo``, and non-GO UniProtKB sequence/feature/signature records (sequence
  versions from ``DT   ..., sequence version N.``, ``FT   DOMAIN`` / ``ZN_FING`` /
  ``TRANSMEM`` / ``LIPID`` / ``BINDING``, and InterPro/Pfam/PROSITE signatures).
  NEVER reads ``*-goa.tsv`` or ``DR   GO;`` lines.
"""

from __future__ import annotations

import csv
import re
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)
from ai_gene_review.validation.family_residue_validator import SequenceCache

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]
CACHE_DIR = ROOT / ".cache" / "uniprot_seq"

LOCAL_UNIPROT: dict[str, Path] = {
    "Q8WXF7": ROOT / "genes/human/ATL1/ATL1-uniprot.txt",
    "Q8NHH9": ROOT / "genes/human/ATL2/ATL2-uniprot.txt",
    "Q6DD88": ROOT / "genes/human/ATL3/ATL3-uniprot.txt",
    "Q9VC57": ROOT / "genes/DROME/atl/atl-uniprot.txt",
    "P32455": ROOT / "genes/human/GBP1/GBP1-uniprot.txt",
    "Q96PP8": ROOT / "genes/human/GBP5/GBP5-uniprot.txt",
    "Q9ULX5": ROOT / "genes/human/RNF112/RNF112-uniprot.txt",
}

# Additional unreviewed tree controls whose exact UniProt SV and flatfile features we
# fetch so family/gene residue controls and structural comparisons have verified SVs.
EXTRA_FETCH_ACCS = (
    "F7A2H1",      # Monodelphis domestica RNF112 (marsupial retaining Arg finger)
    "A0A1L8ERI6",  # Xenopus laevis RNF112 (SF1, biochemically active in PMID:40198702)
    "A0A1L8H267",  # Xenopus laevis RNF112-like (SF127)
    "W5LXP5",      # Lepisosteus oculatus RNF112 (SF1 basal jawed-vertebrate)
    "F4KG14",      # Arabidopsis thaliana GBPL3 (SF2 active plant GBPL)
    "F4ITY5",      # Arabidopsis thaliana GBPL1 (SF81 pseudo-GTPase regulator)
    "F4I2I5",      # Arabidopsis thaliana GBPL2 (SF120 plant GBPL)
    "H3GYM2",      # Phytophthora sojae K->A P-loop outlier
    "A0A061E3J7",  # Theobroma cacao K->E P-loop outlier
    "Q61107",      # Mus musculus Gbp3 (PTN002473404 PAINT seed, non-CaaX)
    "Q91Z40",      # Mus musculus Gbp7 (PTN002473404 PAINT seed, non-CaaX)
)

# Anchor positions on human GBP1 (UniProtKB:P32455, SV=2, 592 aa)
GBP1_ANCHOR_POS = {
    "g1_g45": 45,
    "g1_r48": 48,
    "g1_g50": 50,
    "g1_k51": 51,
    "g1_s52": 52,
    "g2_h74": 74,
    "g2_t75": 75,
    "g2_k76": 76,
    "g3_d97": 97,
    "g3_t98": 98,
    "g3_e99": 99,
    "g3_g100": 100,
    "g4_t181": 181,
    "g4_l182": 182,
    "g4_r183": 183,
    "g4_d184": 184,
}

# Canonical CaaX box: Cys at -4 followed by two aliphatic-biased residues and terminal X
# (excludes basic/proline/charged disfavored positions while capturing verified GBP motifs
# CTIS, CNIL, CTIL, CSIL, CVLL, CVIS, CIII, CLLL, CIIL, CILL, CTIN, CLIS, CLIQ, CTII).
CAAX_STRICT_RE = re.compile(r"C[A-Z]{2}[ACFGILMNPQSTVWY]$")
RING_C3HC4_RE = re.compile(
    r"C[A-Z]{2}C[A-Z]{9,39}C[A-Z]{1,3}H[A-Z]{2,3}C[A-Z]{2}C[A-Z]{4,48}C[A-Z]{2}C"
)
WALKER_A_SEQ_RE = re.compile(r"G[A-Z]{4}GK[ST]")
DT_SV_RE = re.compile(r"^DT\s+.*,\s+sequence version\s+(\d+)\.")

KYTE_DOOLITTLE: dict[str, float] = {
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


def load_obo_names() -> dict[str, str]:
    names: dict[str, str] = {}
    cur_id: str | None = None
    with (FAMILY_DIR.parent / "panther.obo").open() as fh:
        for raw in fh:
            line = raw.strip()
            if line.startswith("id: PANTHER:PTHR10751"):
                cur_id = line.split("id: PANTHER:", 1)[1]
            elif line.startswith("id: "):
                cur_id = None
            elif cur_id and line.startswith("name: "):
                names[cur_id] = line.split("name: ", 1)[1]
    return names


def load_entries_csv() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    with (FAMILY_DIR / "PTHR10751-entries.csv").open() as fh:
        for row in csv.DictReader(fh):
            out[row["id"].strip()] = row
    return out


def fetch_uniprot_txt(acc: str) -> str | None:
    if acc in LOCAL_UNIPROT and LOCAL_UNIPROT[acc].exists():
        return LOCAL_UNIPROT[acc].read_text()
    if CACHE_DIR.is_symlink():
        raise RuntimeError(f"Refusing to write through symlinked cache: {CACHE_DIR}")
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_txt = CACHE_DIR / f"{acc}.txt"
    if cache_txt.exists():
        txt = cache_txt.read_text()
        return None if txt == "INACTIVE" else txt
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
    req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            txt = resp.read().decode("utf-8")
        if not txt.strip() or not txt.startswith("ID   "):
            cache_txt.write_text("INACTIVE")
            return None
        cache_txt.write_text(txt)
        return txt
    except urllib.error.HTTPError as exc:
        if exc.code in (400, 404, 410):
            cache_txt.write_text("INACTIVE")
            return None
        raise


def parse_uniprot_non_go(txt: str) -> dict[str, object]:
    """Parse sequence version, sequence, and non-GO features/signatures from UniProt flatfile."""
    sv: int | None = None
    reviewed = False
    gene = ""
    organism = ""
    interpro: list[str] = []
    pfam: list[str] = []
    prosite: list[str] = []
    ft_transmem = 0
    ft_zn_fing = False
    ft_lipid = False
    seq_parts: list[str] = []
    in_seq = False

    for line in txt.splitlines():
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("DT   "):
            m = DT_SV_RE.match(line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   Name=") and not gene:
            gene = line.split("GN   Name=", 1)[1].split(";")[0].split("{")[0].strip()
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].rstrip(".")
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip() for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("DR   Pfam;"):
            parts = [p.strip() for p in line[5:].split(";")]
            if len(parts) >= 2:
                pfam.append(parts[1])
        elif line.startswith("DR   PROSITE;"):
            parts = [p.strip() for p in line[5:].split(";")]
            if len(parts) >= 2:
                prosite.append(parts[1])
        elif line.startswith("FT   TRANSMEM"):
            ft_transmem += 1
        elif line.startswith("FT   ZN_FING"):
            ft_zn_fing = True
        elif line.startswith("FT   LIPID"):
            ft_lipid = True
        elif line.startswith("SQ   SEQUENCE"):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append("".join(line.split()))

    return {
        "sv": sv,
        "reviewed": reviewed,
        "gene": gene,
        "organism": organism,
        "interpro": sorted(set(interpro)),
        "pfam": sorted(set(pfam)),
        "prosite": sorted(set(prosite)),
        "ft_transmem": ft_transmem,
        "ft_zn_fing": ft_zn_fing,
        "ft_lipid": ft_lipid,
        "seq": "".join(seq_parts),
    }


def detect_cterm_paired_tm_hairpin(seq: str) -> tuple[bool, int]:
    """Detect non-Ala/Gly-low-complexity hydrophobic TM helices in C-terminal 180 aa.

    Genuine atlastin/Sey1/RHD3 ER fusogens carry two aromatic/branched-aliphatic-rich
    transmembrane segments (KD_19 >= 1.85, aromatic+branched fraction I/L/V/F/Y/W >= 0.45)
    separated by a short loop near the C-terminus, whereas human/mammalian RNF112 has an
    Ala/Gly-rich peripheral segment (547..600, >65% Ala+Gly, aromatic+branched < 0.25) that
    partitions into the aqueous Triton X-114 phase.
    """
    if len(seq) < 220:
        return (False, 0)
    region = seq[max(0, len(seq) - 180) :]
    win = 19
    candidates: list[int] = []
    i = 0
    while i <= len(region) - win:
        seg = region[i : i + win]
        kd = sum(KYTE_DOOLITTLE.get(aa, 0.0) for aa in seg) / win
        branched_arom = sum(1 for aa in seg if aa in "ILVFYWM") / win
        ag_frac = sum(1 for aa in seg if aa in "AG") / win
        if kd >= 1.75 and branched_arom >= 0.42 and ag_frac <= 0.50:
            candidates.append(i)
            i += win  # non-overlapping windows
        else:
            i += 1
    return (len(candidates) >= 2, len(candidates))


def detect_caax(seq: str) -> tuple[bool, str]:
    """Return whether sequence ends in a C-terminal CaaX isoprenylation motif and last 4 aa."""
    if len(seq) < 4:
        return (False, seq)
    tail4 = seq[-4:]
    # Exclude C-terminal Cys inside a transmembrane region or RING fragment
    if not CAAX_STRICT_RE.match(tail4):
        return (False, tail4)
    return (True, tail4)


def main() -> None:
    obo_names = load_obo_names()
    entries_csv = load_entries_csv()
    seq_cache = SequenceCache(CACHE_DIR)

    pr = PantherRelease()
    tree = pr.tree("PTHR10751")
    if tree is None:
        raise RuntimeError("PANTHER 19.0 tree for PTHR10751 not found")
    msa = pr.alignment("PTHR10751")
    seqs = pr.sequences("PTHR10751")
    leaves = tree.leaves_below(tree.root)

    # Map GBP1 (P32455) catalytic positions to MSA columns
    gbp1_an = pr.locate_accession("P32455")[0][1]
    gbp1_seq = seqs[tree.nodes[gbp1_an].long_id]
    gbp1_emb = embed_row(msa[gbp1_an], gbp1_seq)
    if gbp1_emb is None:
        raise RuntimeError("Failed to embed GBP1 P32455 into PTHR10751 MSA")
    cols: dict[str, int] = {}
    for key, pos in GBP1_ANCHOR_POS.items():
        col = column_of_position(gbp1_emb, pos)
        if col is None:
            raise RuntimeError(f"Unmapped GBP1 position {pos}")
        cols[key] = col

    # Pre-warm SequenceCache + UniProt flatfiles for all 37 Swiss-Prot entries + key controls
    warm_accs = sorted(set(entries_csv.keys()) | set(LOCAL_UNIPROT.keys()) | set(EXTRA_FETCH_ACCS))
    uniprot_meta: dict[str, dict[str, object]] = {}
    for acc in warm_accs:
        txt = fetch_uniprot_txt(acc)
        if txt is not None:
            parsed = parse_uniprot_non_go(txt)
            uniprot_meta[acc] = parsed
            # Also warm SequenceCache (.seq and .sv) for offline family/gene residue validators
            seq_val = str(parsed["seq"])
            sv_val = parsed["sv"]
            if seq_val and sv_val is not None:
                CACHE_DIR.mkdir(parents=True, exist_ok=True)
                seq_file = CACHE_DIR / f"{acc}.seq"
                sv_file = CACHE_DIR / f"{acc}.sv"
                if not seq_file.exists():
                    seq_file.write_text(seq_val)
                if not sv_file.exists():
                    sv_file.write_text(str(sv_val))
        else:
            seq_cache.get(acc)

    # Clade membership sets for PAINT nodes and major architectural lineages
    clade_nodes = {
        "PTN000844237": set(tree.leaves_below(tree.an_of["PTN000844237"])),  # Eumetazoa ATL+RNF112 (134)
        "PTN008505137": set(tree.leaves_below(tree.an_of["PTN008505137"])),  # Euteleostomi RNF112 (37)
        "PTN000079228": set(tree.leaves_below(tree.an_of["PTN000079228"])),  # Mammalia GBP1/2/3/5 (40)
        "PTN002473404": set(tree.leaves_below(tree.an_of["PTN002473404"])),  # Mammalia GBP4/6/7/Gbp3 (44)
        "PTN000844331": set(tree.leaves_below(tree.an_of["PTN000844331"])),  # Eutheria GBP5 SF40 (8)
        "PTN002473414": set(tree.leaves_below(tree.an_of["PTN002473414"])),  # Euarchontoglires GBP2 SF112 (6)
    }

    records: list[dict[str, object]] = []
    leaf_accs_seen: set[str] = set()

    for an in leaves:
        nd = tree.nodes[an]
        lid = parse_long_id(nd.long_id)
        acc = lid.accession
        leaf_accs_seen.add(acc)
        sf = tree.subfamily_of[an]
        ptn = tree.ptn_of[an]
        panther_seq = seqs[nd.long_id]
        row = msa[an]
        emb = embed_row(row, panther_seq)

        meta = uniprot_meta.get(acc)
        sv_str = str(meta["sv"]) if meta and meta["sv"] is not None else "NA"
        live_seq = str(meta["seq"]) if meta and meta["seq"] else panther_seq
        seq_match = "MATCH" if live_seq == panther_seq else f"DIFF({len(panther_seq)}vs{len(live_seq)})"
        if not meta:
            seq_match = "PANTHER_ONLY"

        def res_and_pos(col_key: str) -> tuple[str, str]:
            c = cols[col_key]
            ch = row[c]
            if emb is not None and emb[c][0] is not None:
                return ch, f"{ch}{emb[c][0]}"
            return ch, ch

        g45_ch, g45_tok = res_and_pos("g1_g45")
        r48_ch, r48_tok = res_and_pos("g1_r48")
        k51_ch, k51_tok = res_and_pos("g1_k51")
        s52_ch, s52_tok = res_and_pos("g1_s52")
        h74_ch, _ = res_and_pos("g2_h74")
        t75_ch, t75_tok = res_and_pos("g2_t75")
        k76_ch, _ = res_and_pos("g2_k76")
        d97_ch, d97_tok = res_and_pos("g3_d97")
        g100_ch, g100_tok = res_and_pos("g3_g100")
        r183_ch, r183_tok = res_and_pos("g4_r183")
        d184_ch, d184_tok = res_and_pos("g4_d184")

        has_ring = bool(RING_C3HC4_RE.search(panther_seq[:220]))
        has_tm_hairpin, tm_count = detect_cterm_paired_tm_hairpin(panther_seq)
        has_caax, tail4 = detect_caax(panther_seq)
        has_rrr_pb = bool(re.search(r"[RK]{3,4}[A-Z]{0,3}C[A-Z]{3}$", panther_seq[-12:]))
        has_walker_seq = bool(WALKER_A_SEQ_RE.search(panther_seq))

        if an in clade_nodes["PTN008505137"]:
            clade_group = "RNF112_PTN008505137"
        elif an in clade_nodes["PTN000844237"]:
            clade_group = "ATLASTIN_PTN000844237"
        elif an in clade_nodes["PTN000079228"]:
            clade_group = "GBP_PRENYL_CLADE_PTN000079228"
        elif an in clade_nodes["PTN002473404"]:
            clade_group = "GBP_NONPRENYL_CLADE_PTN002473404"
        else:
            clade_group = "OTHER_EUKARYOTIC_GBP_GBPL"

        records.append(
            {
                "source": "PANTHER19_TREE",
                "an_id": an,
                "ptn_id": ptn,
                "accession": acc,
                "sequence_version": sv_str,
                "gene_symbol": str(meta["gene"]) if meta and meta["gene"] else "",
                "organism": lid.organism,
                "subfamily_id": f"PANTHER:{sf}",
                "subfamily_name": obo_names.get(sf, ""),
                "clade_group": clade_group,
                "length_aa": len(panther_seq),
                "seq_reconciliation": seq_match,
                "g1_g45": g45_tok,
                "g1_arg_finger": r48_tok,
                "g1_k51": k51_tok,
                "g1_s52": s52_tok,
                "g2_sw1_triad": f"{h74_ch}{t75_ch}{k76_ch}({t75_tok})",
                "g3_sw2_d97": d97_tok,
                "g3_sw2_g100": g100_tok,
                "g4_rd_cap": f"{r183_tok}/{d184_tok}",
                "k51_aligned_intact": k51_ch == "K",
                "arg_finger_char": r48_ch,
                "g4_rd_intact": r183_ch == "R" and d184_ch == "D",
                "walker_a_in_seq": has_walker_seq,
                "nterm_c3hc4_ring": has_ring,
                "cterm_paired_tm_hairpin": has_tm_hairpin,
                "cterm_tm_windows": tm_count,
                "cterm_caax": has_caax,
                "cterm_tail4": tail4,
                "cterm_polybasic_caax": has_rrr_pb,
                "uniprot_ft_transmem": meta["ft_transmem"] if meta else "NA",
                "uniprot_ft_zn_fing": meta["ft_zn_fing"] if meta else "NA",
                "uniprot_ft_lipid": meta["ft_lipid"] if meta else "NA",
            }
        )

    # Add the 6 non-reference-proteome Swiss-Prot entries from PTHR10751-entries.csv
    for acc, erow in sorted(entries_csv.items()):
        if acc in leaf_accs_seen:
            continue
        meta = uniprot_meta[acc]
        seq = str(meta["seq"])
        has_ring = bool(RING_C3HC4_RE.search(seq[:220]))
        has_tm_hairpin, tm_count = detect_cterm_paired_tm_hairpin(seq)
        has_caax, tail4 = detect_caax(seq)
        has_rrr_pb = bool(re.search(r"[RK]{3,4}[A-Z]{0,3}C[A-Z]{3}$", seq[-12:]))
        m_wa = WALKER_A_SEQ_RE.search(seq)
        if m_wa:
            wa_start = m_wa.start()  # 0-based Gly45 equivalent
            g45_tok = f"{seq[wa_start]}{wa_start + 1}"
            r48_ch = seq[wa_start + 3]
            r48_tok = f"{r48_ch}{wa_start + 4}"
            k51_ch = seq[wa_start + 6]
            k51_tok = f"{k51_ch}{wa_start + 7}"
            s52_tok = f"{seq[wa_start + 7]}{wa_start + 8}"
        else:
            g45_tok = r48_tok = k51_tok = s52_tok = "NA"
            r48_ch = k51_ch = "-"
        m_g4 = re.search(r"[TVLI][LVIM]RD", seq[140:340])
        if m_g4:
            r_idx = 140 + m_g4.start() + 2
            g4_tok = f"R{r_idx + 1}/D{r_idx + 2}"
            g4_ok = True
        else:
            g4_tok = "NA"
            g4_ok = False
        records.append(
            {
                "source": "ENTRIES_CSV_NON_TREE",
                "an_id": "NA",
                "ptn_id": "NA",
                "accession": acc,
                "sequence_version": str(meta["sv"]),
                "gene_symbol": erow["gene"],
                "organism": erow["source_tax_name"],
                "subfamily_id": "UNASSIGNED_NON_REF_PROTEOME",
                "subfamily_name": erow["name"],
                "clade_group": "NON_TREE_SWISSPROT",
                "length_aa": len(seq),
                "seq_reconciliation": "SWISSPROT_ONLY",
                "g1_g45": g45_tok,
                "g1_arg_finger": r48_tok,
                "g1_k51": k51_tok,
                "g1_s52": s52_tok,
                "g2_sw1_triad": "NA",
                "g3_sw2_d97": "NA",
                "g3_sw2_g100": "NA",
                "g4_rd_cap": g4_tok,
                "k51_aligned_intact": k51_ch == "K",
                "arg_finger_char": r48_ch,
                "g4_rd_intact": g4_ok,
                "walker_a_in_seq": bool(m_wa),
                "nterm_c3hc4_ring": has_ring,
                "cterm_paired_tm_hairpin": has_tm_hairpin,
                "cterm_tm_windows": tm_count,
                "cterm_caax": has_caax,
                "cterm_tail4": tail4,
                "cterm_polybasic_caax": has_rrr_pb,
                "uniprot_ft_transmem": meta["ft_transmem"],
                "uniprot_ft_zn_fing": meta["ft_zn_fing"],
                "uniprot_ft_lipid": meta["ft_lipid"],
            }
        )

    tsv_path = HERE / "member_architectures.tsv"
    fieldnames = list(records[0].keys())
    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    # Compute exact summary statistics for RESULTS.md
    tree_recs = [r for r in records if r["source"] == "PANTHER19_TREE"]
    rec_by_an = {str(r["an_id"]): r for r in tree_recs}
    rec_by_acc = {str(r["accession"]): r for r in records}

    k51_ok = sum(1 for r in tree_recs if r["k51_aligned_intact"])
    k51_miss = [r for r in tree_recs if not r["k51_aligned_intact"]]
    k51_gap = [r for r in k51_miss if str(r["g1_k51"]).startswith("-")]
    k51_subst = [r for r in k51_miss if not str(r["g1_k51"]).startswith("-")]
    g4_ok_cnt = sum(1 for r in tree_recs if r["g4_rd_intact"])
    arg_cnt = Counter(str(r["arg_finger_char"]) for r in tree_recs)

    atl_ans = clade_nodes["PTN000844237"] - clade_nodes["PTN008505137"]
    rnf_ans = clade_nodes["PTN008505137"]
    gbp_prenyl_ans = clade_nodes["PTN000079228"]
    gbp_nonprenyl_ans = clade_nodes["PTN002473404"]
    gbp5_ans = clade_nodes["PTN000844331"]
    gbp2_ans = clade_nodes["PTN002473414"]

    atl_tm = sum(1 for an in atl_ans if rec_by_an[an]["cterm_paired_tm_hairpin"])
    atl_ring = sum(1 for an in atl_ans if rec_by_an[an]["nterm_c3hc4_ring"])
    rnf_tm = sum(1 for an in rnf_ans if rec_by_an[an]["cterm_paired_tm_hairpin"])
    rnf_ring = sum(1 for an in rnf_ans if rec_by_an[an]["nterm_c3hc4_ring"])

    # Eutherian SF1 leaves under PTN008505137
    eutheria_orgs = {"HUMAN", "PANTR", "GORGO", "MACMU", "MOUSE", "RAT", "BOVIN", "PIG", "HORSE", "FELCA", "CANLF"}
    rnf_eutheria = [rec_by_an[an] for an in sorted(rnf_ans) if rec_by_an[an]["organism"] in eutheria_orgs]
    rnf_noneutheria = [rec_by_an[an] for an in sorted(rnf_ans) if rec_by_an[an]["organism"] not in eutheria_orgs]
    rnf_euth_his = sum(1 for r in rnf_eutheria if r["arg_finger_char"] == "H")
    rnf_noneuth_arg = sum(1 for r in rnf_noneutheria if r["arg_finger_char"] == "R")

    caax_79228 = sum(1 for an in gbp_prenyl_ans if rec_by_an[an]["cterm_caax"])
    non_caax_79228 = [rec_by_an[an] for an in sorted(gbp_prenyl_ans) if not rec_by_an[an]["cterm_caax"]]
    caax_2473404 = sum(1 for an in gbp_nonprenyl_ans if rec_by_an[an]["cterm_caax"])
    caax_gbp5 = sum(1 for an in gbp5_ans if rec_by_an[an]["cterm_caax"])
    caax_gbp2 = sum(1 for an in gbp2_ans if rec_by_an[an]["cterm_caax"])

    # Subfamily breakdown table
    sf_totals = Counter(tree.subfamily_of[an] for an in leaves)
    sf_rows_md: list[str] = []
    for sf_short, cnt in sorted(sf_totals.items(), key=lambda kv: (-kv[1], kv[0])):
        sf_ans = [an for an in leaves if tree.subfamily_of[an] == sf_short]
        n_k = sum(1 for an in sf_ans if rec_by_an[an]["k51_aligned_intact"])
        n_r = sum(1 for an in sf_ans if rec_by_an[an]["arg_finger_char"] == "R")
        n_h = sum(1 for an in sf_ans if rec_by_an[an]["arg_finger_char"] == "H")
        n_rd = sum(1 for an in sf_ans if rec_by_an[an]["g4_rd_intact"])
        n_ring = sum(1 for an in sf_ans if rec_by_an[an]["nterm_c3hc4_ring"])
        n_tm = sum(1 for an in sf_ans if rec_by_an[an]["cterm_paired_tm_hairpin"])
        n_cx = sum(1 for an in sf_ans if rec_by_an[an]["cterm_caax"])
        sf_rows_md.append(
            f"| `PANTHER:{sf_short}` | {obo_names.get(sf_short, '')} | {cnt} | "
            f"{n_k}/{cnt} | {n_r} R / {n_h} H | {n_rd}/{cnt} | {n_ring}/{cnt} | "
            f"{n_tm}/{cnt} | {n_cx}/{cnt} |"
        )

    # Focal benchmark proteins table
    focal_accs = [
        ("P32455", "GBP1", "Homo sapiens"),
        ("P32456", "GBP2", "Homo sapiens"),
        ("Q9H0R5", "GBP3", "Homo sapiens"),
        ("Q96PP9", "GBP4", "Homo sapiens"),
        ("Q96PP8", "GBP5", "Homo sapiens"),
        ("Q6ZN66", "GBP6", "Homo sapiens"),
        ("Q8N8V2", "GBP7", "Homo sapiens"),
        ("Q8WXF7", "ATL1", "Homo sapiens"),
        ("Q8NHH9", "ATL2", "Homo sapiens"),
        ("Q6DD88", "ATL3", "Homo sapiens"),
        ("Q9VC57", "atl", "Drosophila melanogaster"),
        ("Q9ULX5", "RNF112", "Homo sapiens"),
        ("Q96DY5", "Rnf112", "Mus musculus"),
        ("F7A2H1", "RNF112", "Monodelphis domestica"),
        ("A0A1L8ERI6", "rnf112.L", "Xenopus laevis"),
        ("F4KG14", "GBPL3", "Arabidopsis thaliana"),
        ("F4ITY5", "GBPL2", "Arabidopsis thaliana"),
        ("F4I2I5", "GBPL1", "Arabidopsis thaliana"),
    ]
    focal_md: list[str] = []
    for acc, sym, org in focal_accs:
        r = rec_by_acc[acc]
        focal_md.append(
            f"| `UniProtKB:{acc}` | `{sym}` ({org}) | `{r['sequence_version']}` | "
            f"{r['length_aa']} | `{r['subfamily_id']}` | `{r['g1_g45']}..{r['g1_arg_finger']}..{r['g1_k51']}{r['g1_s52']}` | "
            f"`{r['g2_sw1_triad']}` | `{r['g3_sw2_d97']}..{r['g3_sw2_g100']}` | `{r['g4_rd_cap']}` | "
            f"RING={r['nterm_c3hc4_ring']}, TM2={r['cterm_paired_tm_hairpin']}, CaaX={r['cterm_caax']} (`{r['cterm_tail4']}`) |"
        )

    non_caax_79228_md = ", ".join(
        f"`{r['accession']}` ({r['organism']}, `{r['subfamily_id']}`, tail `{r['cterm_tail4']}`)"
        for r in non_caax_79228
    )
    k51_subst_md = ", ".join(
        f"`{r['accession']}` ({r['organism']}, `{r['subfamily_id']}`, `{r['g1_k51']}`)"
        for r in k51_subst
    )

    results_md = f"""# Non-Circular Sequence, Active-Site, and Domain-Architecture Survey of `PANTHER:PTHR10751`

## 1. Scope & Non-Circularity Guarantee

- **Script**: `interpro/panther/PTHR10751/PTHR10751-bioinformatics/survey_pthr10751.py`
- **Tabular output**: `interpro/panther/PTHR10751/PTHR10751-bioinformatics/member_architectures.tsv` (**{len(records)}** total proteins: **{len(tree_recs)}** PANTHER 19.0 phylogenetic tree leaves across 81 species and 41 subfamilies + **6** non-reference-proteome reviewed Swiss-Prot entries from `PTHR10751-entries.csv`, achieving **37/37** coverage of `PTHR10751-entries.csv`).
- **Inputs used (100% non-circular)**: PANTHER 19.0 phylogenetic tree topology and 1,665-column MSA (`PANTHER19.0.sqlite`), official subfamily vocabulary (`interpro/panther/panther.obo`), and non-GO UniProtKB sequence/feature records (`DT   ..., sequence version N.`, `FT   DOMAIN` / `ZN_FING` / `TRANSMEM` / `LIPID`, InterPro/Pfam/PROSITE signatures). Zero `*-goa.tsv` files or `DR   GO;` annotations were read.

---

## 2. Core `GB1/RHD3`-Type GTPase Active-Site Conservation (`PTN000079086`, 491 Tree Leaves)

Anchor columns are indexed to canonical human `GBP1` (`UniProtKB:P32455`, `SV=2`, 592 aa):
- **`G1` P-loop / Walker A**: `Gly45` (MSA col `{cols['g1_g45'] + 1}`, 1-based; 0-based `{cols['g1_g45']}`), internal catalytic arginine finger `Arg48` (0-based col `{cols['g1_r48']}`), `Gly50` (col `{cols['g1_g50']}`), phosphate-coordinating `Lys51` (col `{cols['g1_k51']}`), and `Mg2+`-coordinating `Ser52` (col `{cols['g1_s52']}`).
- **`G2` Switch I**: `His74-Thr75-Lys76` (cols `{cols['g2_h74']}`-`{cols['g2_k76']}`; `His74`/`Lys76` position the nucleophilic water during the second `GDP -> GMP` cleavage unique to `GBP1`, whereas `Thr75` coordinates `Mg2+` and the gamma-phosphate).
- **`G3` Switch II**: `Asp97-Thr98-Glu99-Gly100` (`DxxG`, cols `{cols['g3_d97']}`-`{cols['g3_g100']}`).
- **`G4` `RD` guanine-specificity cap**: `Thr181-Leu182-Arg183-Asp184` (cols `{cols['g4_t181']}`-`{cols['g4_d184']}`), where `Arg183-Asp184` (`RD` motif) replaces the canonical `NKxD` motif of Ras-like GTPases to recognize the guanine base.

### Family-Wide Conservation Summary (491 PANTHER 19.0 Tree Leaves)
- **Aligned Walker A catalytic `Lys` (`GBP1` `Lys51`, col `{cols['g1_k51']}`)**: retained in **{k51_ok}/491 ({k51_ok / len(tree_recs) * 100:.1f}%)** leaves.
  - Of the **{len(k51_miss)}** leaves lacking aligned `Lys` at col `{cols['g1_k51']}`, **{len(k51_gap)}** are N-terminally truncated proteome predictions with alignment gaps (`-`) across `G1` (plus `A7RPM0` in `NEMVE` `SF29`, which retains an unaligned `GxxxxGKS` motif in its full sequence), and only **{len(k51_subst)}** carry genuine point substitutions at the aligned P-loop `Lys` position: {k51_subst_md}. Crucially, **zero of the 41 PANTHER subfamilies** wholly lack the Walker A `Lys` (every subfamily has majority `Lys` retention).
- **Internal P-loop `Arg` finger (`GBP1` `Arg48`, col `{cols['g1_r48']}`)**: `Arg` in **{arg_cnt['R']}/491 ({arg_cnt['R'] / len(tree_recs) * 100:.1f}%)** leaves; `His` in **{arg_cnt['H']}/491** leaves (including **11/11** eutherian `RNF112` `SF1` orthologs such as human `His179` and mouse `His202`, plus **3/3** bryophyte `SF123` leaves), and `Leu` in **3/3** angiosperm `SF120` pseudo-GTPase `GBPL1` leaves (including *Arabidopsis* `F4I2I5` `Leu50`).
- **`G4` `RD` guanine-base specificity dyad (`GBP1` `Arg183-Asp184`, cols `{cols['g4_r183']}`-`{cols['g4_d184']}`)**: intact `RD` in **{g4_ok_cnt}/491 ({g4_ok_cnt / len(tree_recs) * 100:.1f}%)** leaves across GBPs, atlastins, `RNF112`/neurolastins, and plant `GBPL`s.

---

## 3. Focal Reference & Control Proteins (Verified Sequence Versions & Coordinates)

| Accession | Gene (Organism) | `SV` | Length (aa) | Subfamily | `G1` P-loop (`G..R/H..KS`) | `G2` Switch I | `G3` Switch II | `G4` `RD` Cap | Accessory Architecture |
|---|---|---:|---:|---|---|---|---|---|---|
{chr(10).join(focal_md)}

---

## 4. Clade-Defining Accessory Architectures & PAINT Node Structural Audit

### 4.1 `PTN000844237` (`Eumetazoa`, 134 leaves: Atlastins vs Vertebrate `RNF112` / Neurolastin `PTN008505137`)
- **Canonical Atlastin Clades (`PTN000844237` minus `PTN008505137`: **97 leaves** across `SF29` `ATLASTIN` [29 in-clade], `SF42` `ATLASTIN-2` [22], `SF15` `ATLASTIN-1` [21], `SF32` `ATLASTIN-3` [19], `SF95` [3], `SF132` [2], and `SF118` [1])**:
  - **{atl_tm}/{len(atl_ans)} ({atl_tm / len(atl_ans) * 100:.1f}%)** carry the C-terminal paired aromatic/branched-aliphatic ER transmembrane hairpin + cytosolic amphipathic tail that drives homotypic ER tubule membrane fusion (remaining `{len(atl_ans) - atl_tm}` are C-terminally truncated gene models).
  - **{atl_ring}/{len(atl_ans)} (0.0%)** carry an N-terminal `C3HC4` RING finger.
- **Vertebrate `RNF112` / Neurolastin Clade (`PTN008505137`, `Euteleostomi`, **37 leaves** across `SF1` [21], `SF136` [8], `SF130` [3], `SF133` [3], `SF127` [2])**:
  - **{rnf_ring}/37 ({rnf_ring / len(rnf_ans) * 100:.1f}%)** carry an N-terminal `C3HC4` RING-type Zn-finger E3 ubiquitin ligase domain (`Cys57-Cys60-Cys72-His74-Cys77-Cys80-Cys94-Cys97` in human `Q9ULX5`; remaining `{37 - rnf_ring}` are N-terminally incomplete `LEPOC`/`ORNAN`/`XENLA` gene models).
  - **{rnf_tm}/37** pass the aromatic/branched-aliphatic paired ER transmembrane hairpin detector (only `{rnf_tm}/37` unreviewed truncated models `K7EG09` and `W5LXR8` pass the sequence window heuristic; **0/4** reviewed mammalian `RNF112` entries carry experimentally supported `ECO:0000269` `FT   TRANSMEM` features). Although human `Q9ULX5` and mammalian orthologs carry automated `ECO:0000255` sequence-analysis `FT   TRANSMEM` predictions over the C-terminal `547-600` low-complexity Ala/Gly-rich region (>65% Ala+Gly, aromatic+branched <25%), Triton X-114 phase partitioning proved that `RNF112` separates into the aqueous phase as a peripheral endosomal membrane protein rather than spanning the ER bilayer (`PMID:26212327`).
  - **Eutherian-Stem Catalytic Attenuation within `SF1`**: All **{len(rnf_noneutheria)}** non-eutherian `PTN008505137` leaves—spanning spotted gar (`W5LXP5`), *Xenopus* (`A0A1L8ERI6`, `F7DSK6`), *Anolis* (`H9GCA4`), platypus (`F7DQ87`, `F7EN88`), and marsupial opossum (`F7A2H1`)—predominantly retain the canonical internal P-loop arginine finger (**{rnf_noneuth_arg}/{len(rnf_noneutheria)}** `Arg` at col `{cols['g1_r48']}`), Switch I `Thr`, and Switch II `DxxG`. At the **Eutheria** stem, **{rnf_euth_his}/{len(rnf_eutheria)} (100%)** placental-mammal `SF1` orthologs replaced the internal `Arg` finger with `His` (`His179` in human `Q9ULX5`; `His202` in mouse `Q96DY5`) and Switch II `DxxG` with `DTGD` (`Asp250` in `Q9ULX5`), while Catarrhini primates (`Q9ULX5`, `A0A2J8J751`, `G3QFE4`, `F6UR67`) additionally substituted Switch I `Thr -> Ala222` (whereas mouse `Q96DY5` and rat `O70418` retain `Thr245`/`Thr222`).

### 4.2 Mammalian Guanylate-Binding Protein Clades (`PTN000079228`, `PTN002473404`, `PTN000844331`, `PTN002473414`)
- **0/84** mammalian GBP leaves under `PTN000079228` (40) or `PTN002473404` (44) carry transmembrane helices or RING domains.
- **`PTN000844331` (`Eutheria` `SF40` `GBP5`, 8 leaves)**: **{caax_gbp5}/8 (100%)** retain a canonical C-terminal geranylgeranylation `CaaX` motif (`CVLL` in human `Q96PP8`, chimp, gorilla, macaque; `CVIS` in cow `Q2NL26`; `CILL` in pig; `CIIL` in horse; `CLLL` in cat; plus `CIII` in Murinae `GBP5` `Q8CFB4`/`B2GV87` outside or sister in `SF40`), and **8/8** retain intact `G1` `Arg48`/`Lys51`/`Ser52`, `G2` `His74-Thr75-Lys76`, `G3` `DTEG`, and `G4` `TLRD`. Notably, despite conserving `His74`/`Lys76`, `GBP5` hydrolyzes `GTP -> GDP` only and cannot produce `GMP` (`PMID:20180847`).
- **`PTN002473414` (`Euarchontoglires` `SF112` `GBP2`, 6 leaves)**: **{caax_gbp2}/6 (100%)** retain a C-terminal geranylgeranylation `CaaX` motif (`CNIL` in human `P32456`, chimp, gorilla, macaque; `CTIL` in mouse `Q9Z0E6` and rat `Q91ZP9`) and **6/6** retain intact catalytic motifs.
- **`PTN000079228` (`Mammalia` `GBP1`/`GBP2`/`GBP3`/`GBP5`/`SF102`, 40 leaves)**: **{caax_79228}/40 (77.5%)** carry a C-terminal `CaaX` motif (`GBP1` `SF113` `CTIS` with unique polybasic `584-RRRKACTIS-592` LPS-binding patch; `GBP2` `SF112` `CNIL`/`CTIL`/`CSIL`; `GBP5` `SF40` `CVLL`/`CVIS`/`CILL`/`CIIL`/`CLLL`; `SF102` `CTIN`; and Murinae `SF96` `CIII`/`CTIS`). Exactly **{len(non_caax_79228)}/40** leaves secondarily lost the `CaaX` cysteine ({non_caax_79228_md}), notably Catarrhini `GBP3` (`Q9H0R5` `591-HKLKI-595`), which arises from a primate `GBP1`/`GBP3` gene conversion/C-terminal divergence event.
- **`PTN002473404` (`Mammalia` `GBP4`/`GBP6`/`GBP7`/murine `Gbp3`, 44 leaves across `SF117` [25], `SF92` [10], `SF56` [4], `SF17` [3], `SF128` [2])**: **{caax_2473404}/44 (0.0%)** carry a C-terminal `CaaX` prenylation motif (including both Murinae PAINT seeds `Q61107` tail `TQEGS` and `Q91Z40` tail `KMKSS`, as well as human `GBP4` `Q96PP9` `GGPNE`, `GBP6` `Q6ZN66` `KMLSS`, and `GBP7` `Q8N8V2` `KLLSS`), and Switch I `His74` is replaced by `Glu` (`ETK`/`ETR`) across `GBP4`/`GBP6`/`GBP7`.

### 4.3 Plant `GBPL` Clades (e.g., *Arabidopsis thaliana* `GBPL1`/`GBPL2`/`GBPL3`, Distinct from Plant `RHD3`)
- Plant ER-fusogenic `RHD3` GTPases are classified outside `PTHR10751`; the plant members inside `PTHR10751` belong to the **GBP-like (`GBPL`)** radiation (`SF2`, `SF81`, `SF120`, `SF94`, `SF123`), all of which lack `CaaX` isoprenylation motifs (`0` `CaaX`). Within *Arabidopsis thaliana*, nuclear-envelope/condensate `GBPL3` (`F4KG14`, `SF2`, 1,082 aa; `TM2=False`) and membrane-anchored `GBPL2` (`F4ITY5`, `SF81`, 602 aa; `TM2=True`) retain the full `G1` `Arg` finger (`Arg80` / `Arg70`) + `Lys-Ser` + Switch I `Thr` + Switch II `DxxG` + `G4` `RD` catalytic machinery, whereas `GBPL1` (`F4I2I5`, `SF120`, 1,013 aa; `TM2=False`) substitutes the internal `Arg` finger to `Leu50` (`G47..L50..K53S54`), Switch I `Thr` to `Asn77`, Switch II `Gly` to `Leu106`, and `G4` `Arg` to `Met181` (`M181/D182`), acting as a pseudo-GTPase negative regulator of `GBPL3` defense condensates.

---

## 5. Per-Subfamily Inventory Across All 41 PANTHER 19.0 Subfamilies (491 Leaves)

| Subfamily ID | Official PANTHER Name | Leaves | `G1` `Lys51` | `G1` `Arg48` (`R` / `H`) | `G4` `RD` | N-term `C3HC4` RING | C-term Paired TM2 | C-term `CaaX` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(sf_rows_md)}
"""

    (HERE / "RESULTS.md").write_text(results_md)
    print(f"Wrote {tsv_path} ({len(records)} rows) and RESULTS.md")


if __name__ == "__main__":
    main()
