#!/usr/bin/env python3
"""Reproducible sequence, domain-architecture, and MSA residue survey of PANTHER PTHR13430.

Surveys:
  1. All 161 leaves of the PANTHER 19.0 PTHR13430 phylogenetic tree across 90 species
     (739 alignment columns) spanning all five subfamilies (SF4, SF15, SF17, SF18, SF19);
  2. All 17 additional reviewed Swiss-Prot entries in ``../PTHR13430-entries.csv`` from
     non-reference proteomes (yielding 35/35 coverage of ``PTHR13430-entries.csv``); and
  3. All 8 additional focal entries in ``panther_artifacts.members`` outside the reference
     tree (yielding 31/31 coverage of indexed focal members, 186 total proteins).

Uses ONLY amino-acid sequences, non-GO domain/region annotations from UniProtKB flatfiles
(InterPro, Pfam, PROSITE, SMART, Gene3D, and sequence feature tables), and the PANTHER 19.0
tree and 739-column multiple sequence alignment (ZERO Gene Ontology input). Explicitly
reconciles live UniProtKB sequences against PANTHER 19.0 stored leaf sequences where entries
were deleted from Ensembl/UniProtKB or updated in sequence version.
"""

from __future__ import annotations

import csv
import re
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_families import panther_artifacts
from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]
CACHE_DIR = ROOT / ".cache" / "uniprot_seq"

LOCAL_UNIPROT = {
    "O75143": ROOT / "genes/human/ATG13/ATG13-uniprot.txt",
    "Q91YI1": ROOT / "genes/mouse/Atg13/Atg13-uniprot.txt",
    "Q7SYE0": ROOT / "genes/DANRE/atg13/atg13-uniprot.txt",
    "Q9VHR6": ROOT / "genes/DROME/Atg13/Atg13-uniprot.txt",
    "Q06628": ROOT / "genes/yeast/ATG13/ATG13-uniprot.txt",
    "F4J8V5": ROOT / "genes/ARATH/ATG13B/ATG13B-uniprot.txt",
    "O36019": ROOT / "genes/SCHPO/atg13/atg13-uniprot.txt",
    "P34379": ROOT / "genes/worm/atg-13/atg-13-uniprot.txt",
}

HORMA_SIGNATURES = frozenset({"PF10033", "IPR018731", "IPR036570", "3.30.900.10"})
ATG13_FAMILY_SIGNATURES = frozenset({"IPR040182", "PF10033", "IPR018731"})
PROTEIN_KINASE_SIGNATURES = frozenset(
    {"IPR000719", "IPR011009", "PF00069", "PF07714", "PS50011", "SM00220"}
)
PI3_KINASE_SIGNATURES = frozenset(
    {"IPR000403", "PF00454", "PS50290", "SM00146"}
)

# Anchor positions on canonical human ATG13 (UniProtKB:O75143, SV=1, 517 aa)
ANCHOR_ACC = "O75143"
ANCHOR_SITES_1BASED = {
    "k15_atg9": 15,
    "f16_atg9": 16,
    "k18_atg9": 18,
    "f19_atg9": 19,
    "w50_atg9": 50,
    "y115_atg9": 115,
    "y118_atg9": 118,
    "s127_atg101": 127,
    "i131_atg101": 131,
    "r133_atg101": 133,
    "v134_atg101": 134,
    "s224_phos": 224,
    "s259_phos": 259,
    "s355_phos": 355,
    "f444_lir": 444,
    "v445_lir": 445,
    "m446_lir": 446,
    "i447_lir": 447,
    "l495_mim": 495,
    "l499_mim": 499,
    "f509_mim": 509,
    "f512_mim": 512,
}


def load_entries_csv() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    with (FAMILY_DIR / "PTHR13430-entries.csv").open() as fh:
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
    """Parse sequence, non-GO domain signatures, and disorder/motif spans (ZERO GO read)."""
    lines = txt.splitlines()
    reviewed = False
    sv = 1
    organism_code = ""
    gene = ""
    panther_sf = ""
    tax_parts: list[str] = []
    interpro: list[str] = []
    pfam: list[str] = []
    prosite: list[str] = []
    smart: list[str] = []
    gene3d: list[str] = []
    lir_spans: list[str] = []
    disordered_aa = 0
    seq_parts: list[str] = []
    in_seq = False

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
            entry_name = line.split()[1]
            if "_" in entry_name:
                organism_code = entry_name.split("_", 1)[1]
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version\s+(\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   ") and not gene:
            for key in ("Name=", "ORFNames=", "OrderedLocusNames="):
                if key in line:
                    gene = line.split(key, 1)[1].split(";")[0].split("{")[0].strip()
                    break
        elif line.startswith("OC   "):
            tax_parts.append(line[5:].strip())
        elif line.startswith("DR   PANTHER;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2 and ":SF" in parts[1]:
                panther_sf = parts[1]
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("DR   Pfam;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                pfam.append(parts[1])
        elif line.startswith("DR   PROSITE;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                prosite.append(parts[1])
        elif line.startswith("DR   SMART;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                smart.append(parts[1])
        elif line.startswith("DR   Gene3D;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                gene3d.append(parts[1])
        elif line.startswith("FT   MOTIF"):
            span = line.split()[2]
            j = i + 1
            note = ""
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            if "LIR" in note:
                lir_spans.append(span)
        elif line.startswith("FT   REGION"):
            span = line.split()[2]
            j = i + 1
            note = ""
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            if note == "Disordered":
                m = re.match(r"^(\d+)\.\.(\d+)$", span)
                if m:
                    disordered_aa += int(m.group(2)) - int(m.group(1)) + 1
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"\s+", "", line))
        i += 1

    seq = "".join(seq_parts)
    return {
        "status": "reviewed" if reviewed else "unreviewed",
        "sv": sv,
        "organism_code": organism_code,
        "gene": gene,
        "panther_sf": panther_sf,
        "tax_lineage": " ".join(tax_parts),
        "seq": seq,
        "interpro": interpro,
        "pfam": pfam,
        "prosite": prosite,
        "smart": smart,
        "gene3d": gene3d,
        "lir_spans": lir_spans,
        "disorder_fraction": round(disordered_aa / len(seq), 3) if seq else 0.0,
    }


def classify_architecture(
    *,
    source_set: str,
    uniprot_deleted: bool,
    subfamily: str,
    in_ptn_euk: bool,
    in_saccharomycetales: bool,
    seq_len: int,
    has_horma_sig: bool,
    horma_msa_occ: int,
    idr_tail_aa: int,
    s127_aa: str,
    r133_aa: str,
    other_pfam: set[str],
) -> str:
    if uniprot_deleted:
        if horma_msa_occ >= 130 and idr_tail_aa >= 150:
            return "canonical_HORMA+IDR_uniprot_deleted"
        return "fragment_or_diverged_uniprot_deleted"
    if subfamily == "PTHR13430:SF17" or (not in_ptn_euk and source_set == "panther19_tree"):
        return "basal_SF17_diverged_HORMA_outgroup"
    if other_pfam:
        return "domain_fusion_HORMA+IDR+" + "+".join(sorted(other_pfam))
    if source_set != "panther19_tree":
        if has_horma_sig and seq_len >= 400:
            if in_saccharomycetales:
                return "saccharomycetales_ATG101_independent_HORMA+IDR_non_tree"
            return "canonical_HORMA_ATG101_type+IDR_non_tree"
        if has_horma_sig and seq_len < 400:
            return "C_truncated_HORMA_isoform_or_fragment"
        return "N_truncated_IDR_only_isoform_or_fragment"
    if horma_msa_occ < 90 and idr_tail_aa >= 150:
        return "N_truncated_HORMA_partial+IDR"
    if horma_msa_occ >= 90 and idr_tail_aa < 100:
        return "C_truncated_HORMA_only_fragment"
    if in_saccharomycetales:
        return "saccharomycetales_ATG101_independent_HORMA+IDR"
    if horma_msa_occ >= 90 and idr_tail_aa >= 100:
        if s127_aa == "S":
            return "canonical_HORMA_ATG101_heterodimer+IDR"
        return "divergent_alphaC_HORMA+IDR"
    return "partial_or_diverged_fragment"


def main() -> int:
    entries_csv = load_entries_csv()
    arts = panther_artifacts(ROOT / "interpro" / "panther")
    focal_19 = {acc: sf for acc, sf in arts.members.items() if sf.startswith("PTHR13430")}

    rel = PantherRelease(ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree("PTHR13430")
    if tree is None:
        raise RuntimeError("PTHR13430 tree not found in PANTHER 19.0 database")
    msa = rel.alignment("PTHR13430")
    pthr_seqs = rel.sequences("PTHR13430")

    euk_leaves: set[str] = set()
    sacc_leaves: set[str] = set()
    for an_node, ptn_id in tree.ptn_of.items():
        if ptn_id == "PTN001268151":
            euk_leaves = set(tree.leaves_below(an_node))
        elif ptn_id == "PTN001268154":
            sacc_leaves = set(tree.leaves_below(an_node))

    anchor_txt = fetch_uniprot_txt(ANCHOR_ACC)
    if anchor_txt is None:
        raise RuntimeError(f"Anchor {ANCHOR_ACC} missing")
    anchor_info = parse_uniprot_non_go(anchor_txt)
    anchor_seq = str(anchor_info["seq"])
    anchor_an = next(an for an in tree.leaves_below(tree.root) if tree.leaf(an).accession == ANCHOR_ACC)
    anchor_emb = embed_row(msa[anchor_an], anchor_seq)
    if anchor_emb is None:
        raise RuntimeError("Anchor O75143 failed MSA embedding")

    site_cols: dict[str, int] = {}
    for name, pos1 in ANCHOR_SITES_1BASED.items():
        col = column_of_position(anchor_emb, pos1)
        if col is None:
            raise RuntimeError(f"Anchor site {name} at {pos1} has no MSA column")
        site_cols[name] = col

    # HORMA domain match columns (O75143 aa 1..191) and IDR match columns (aa 192..517)
    horma_cols = [
        c for pos in range(1, 192) if (c := column_of_position(anchor_emb, pos)) is not None
    ]
    idr_cols = [
        c for pos in range(192, 518) if (c := column_of_position(anchor_emb, pos)) is not None
    ]
    mim_cols = [
        c for pos in range(460, 518) if (c := column_of_position(anchor_emb, pos)) is not None
    ]

    rows_out: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    for an in tree.leaves_below(tree.root):
        lf = tree.leaf(an)
        acc = lf.accession
        seen_accs.add(acc)
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        pseq = pthr_seqs.get(tree.nodes[an].long_id, "")
        emb_pthr = embed_row(msa[an], pseq)
        if emb_pthr is None:
            raise RuntimeError(f"Leaf {an} ({acc}) failed PANTHER sequence embedding")

        txt = fetch_uniprot_txt(acc)
        if txt is None:
            u_status = "deleted_in_uniprot"
            sv = "-"
            u_len = 0
            seq_reconciliation = "deleted_in_uniprot_used_panther19_seq"
            gene = lf.gene_id
            interpro: list[str] = []
            pfam: list[str] = []
            prosite: list[str] = []
            smart: list[str] = []
            gene3d: list[str] = []
            disorder = "-"
            eval_seq = pseq
        else:
            info = parse_uniprot_non_go(txt)
            useq = str(info["seq"])
            u_status = str(info["status"])
            sv = str(info["sv"])
            u_len = len(useq)
            seq_reconciliation = (
                "identical"
                if useq == pseq
                else f"version_updated_uniprot_{u_len}_vs_panther_{len(pseq)}"
            )
            gene = str(info["gene"]) or lf.gene_id
            interpro = list(info["interpro"])  # type: ignore[arg-type]
            pfam = list(info["pfam"])  # type: ignore[arg-type]
            prosite = list(info["prosite"])  # type: ignore[arg-type]
            smart = list(info["smart"])  # type: ignore[arg-type]
            gene3d = list(info["gene3d"])  # type: ignore[arg-type]
            disorder = f"{info['disorder_fraction']:.3f}"
            eval_seq = useq

        all_sigs = set(interpro) | set(pfam) | set(prosite) | set(smart) | set(gene3d)
        has_prot_kinase = bool(all_sigs & PROTEIN_KINASE_SIGNATURES)
        has_pi3_kinase = bool(all_sigs & PI3_KINASE_SIGNATURES)
        has_horma_sig = bool(all_sigs & HORMA_SIGNATURES)
        other_pfam = set(pfam) - {"PF10033"}

        horma_msa_occ = sum(1 for c in horma_cols if msa[an][c] != "-")
        idr_msa_occ = sum(1 for c in idr_cols if msa[an][c] != "-")
        mim_msa_occ = sum(1 for c in mim_cols if msa[an][c] != "-")

        # Estimate C-terminal IDR tail length after last aligned HORMA residue
        horma_positions = [emb_pthr[c][0] for c in horma_cols if emb_pthr[c][0] > 0]
        horma_end_pthr = max(horma_positions) if horma_positions else 0
        idr_tail_aa = max(0, len(eval_seq) - horma_end_pthr) if horma_end_pthr else len(eval_seq)

        emb_eval = embed_row(msa[an], eval_seq)

        def proj(col: int) -> str:
            p_pos, _cert = emb_pthr[col]
            if p_pos == 0:
                return "-"
            aa = pseq[p_pos - 1]
            if emb_eval is not None:
                e_pos, _ec = emb_eval[col]
                if e_pos > 0:
                    return f"{eval_seq[e_pos - 1]}{e_pos}"
            lo = max(0, p_pos - 5)
            hi = min(len(pseq), p_pos + 4)
            kmer = pseq[lo:hi]
            idx = eval_seq.find(kmer)
            if idx >= 0:
                mapped_pos = idx + (p_pos - lo)
                return f"{eval_seq[mapped_pos - 1]}{mapped_pos}"
            return f"{aa}{p_pos}(pthr)"

        atg9_sites = "/".join(
            proj(site_cols[k])
            for k in ("k15_atg9", "f16_atg9", "k18_atg9", "f19_atg9", "w50_atg9", "y115_atg9", "y118_atg9")
        )
        atg101_sites = "/".join(
            proj(site_cols[k])
            for k in ("s127_atg101", "i131_atg101", "r133_atg101", "v134_atg101")
        )
        lir_block = "".join(
            pseq[emb_pthr[c][0] - 1] if emb_pthr[c][0] > 0 else "-"
            for c in (
                site_cols["f444_lir"],
                site_cols["v445_lir"],
                site_cols["m446_lir"],
                site_cols["i447_lir"],
            )
        )
        has_fvmi_lir = bool(re.fullmatch(r"[FWY].[ILMV][ILMV]", lir_block)) or bool(
            re.search(r"[DE][DE]FVMI", eval_seq)
        )
        lir_report = f"{lir_block}({proj(site_cols['f444_lir'])}/{proj(site_cols['i447_lir'])})"
        mim_sites = "/".join(
            proj(site_cols[k]) for k in ("l495_mim", "l499_mim", "f509_mim", "f512_mim")
        )

        s127_proj = proj(site_cols["s127_atg101"])
        r133_proj = proj(site_cols["r133_atg101"])
        s127_aa = s127_proj[0] if s127_proj != "-" else "-"
        r133_aa = r133_proj[0] if r133_proj != "-" else "-"

        arch = classify_architecture(
            source_set="panther19_tree",
            uniprot_deleted=(u_status == "deleted_in_uniprot"),
            subfamily=sf,
            in_ptn_euk=(an in euk_leaves),
            in_saccharomycetales=(an in sacc_leaves),
            seq_len=len(eval_seq),
            has_horma_sig=has_horma_sig,
            horma_msa_occ=horma_msa_occ,
            idr_tail_aa=idr_tail_aa,
            s127_aa=s127_aa,
            r133_aa=r133_aa,
            other_pfam=other_pfam,
        )

        rows_out.append(
            {
                "source_set": "panther19_tree",
                "an_id": an,
                "ptn_id": ptn,
                "in_ptn001268151": an in euk_leaves,
                "organism": lf.organism,
                "accession": acc,
                "gene": gene,
                "subfamily": sf,
                "in_entries_csv": acc in entries_csv,
                "in_focal_19": acc in focal_19,
                "uniprot_status": u_status,
                "uniprot_sv": sv,
                "uniprot_len": u_len if u_len else "-",
                "panther19_len": len(pseq),
                "seq_reconciliation": seq_reconciliation,
                "has_protein_kinase_domain": has_prot_kinase,
                "has_pi3_kinase_domain": has_pi3_kinase,
                "has_horma_pf10033": has_horma_sig,
                "horma_msa_aligned_of_190": horma_msa_occ,
                "idr_msa_aligned_of_309": idr_msa_occ,
                "mim_msa_aligned_of_58": mim_msa_occ,
                "idr_tail_len_aa": idr_tail_aa,
                "atg9_groove_sites": atg9_sites,
                "atg101_alphaC_sites": atg101_sites,
                "has_fvmi_type_lir": has_fvmi_lir,
                "lir_msa": lir_report,
                "ulk1_mim_sites": mim_sites,
                "disorder_fraction": disorder,
                "interpro_ids": ";".join(interpro) if interpro else "-",
                "pfam_ids": ";".join(pfam) if pfam else "-",
                "architecture_class": arch,
            }
        )

    # Append non-tree Swiss-Prot entries from PTHR13430-entries.csv + non-tree focal_19 entries
    extra_accs = sorted((set(entries_csv) | set(focal_19)) - seen_accs)
    for acc in extra_accs:
        source_set = (
            "entries_csv_non_ref_proteome" if acc in entries_csv else "focal19_non_tree"
        )
        txt = fetch_uniprot_txt(acc)
        if txt is None:
            u_status = "deleted_in_uniprot"
            sv = "-"
            u_len = 0
            org = "-"
            gene = entries_csv.get(acc, {}).get("name", "-")
            sf = focal_19.get(acc, entries_csv.get(acc, {}).get("subfamily", "-"))
            interpro = []
            pfam = []
            prosite = []
            smart = []
            gene3d = []
            disorder = "-"
            eval_seq = ""
            non_tree_sacc = False
        else:
            info = parse_uniprot_non_go(txt)
            useq = str(info["seq"])
            u_status = str(info["status"])
            sv = str(info["sv"])
            u_len = len(useq)
            org = str(info["organism_code"]) or "-"
            gene = str(info["gene"]) or acc
            sf = str(info["panther_sf"]) or focal_19.get(acc, "PTHR13430:SF4")
            interpro = list(info["interpro"])  # type: ignore[arg-type]
            pfam = list(info["pfam"])  # type: ignore[arg-type]
            prosite = list(info["prosite"])  # type: ignore[arg-type]
            smart = list(info["smart"])  # type: ignore[arg-type]
            gene3d = list(info["gene3d"])  # type: ignore[arg-type]
            disorder = f"{info['disorder_fraction']:.3f}"
            eval_seq = useq
            non_tree_sacc = "Saccharomycotina" in str(info["tax_lineage"])

        all_sigs = set(interpro) | set(pfam) | set(prosite) | set(smart) | set(gene3d)
        has_prot_kinase = bool(all_sigs & PROTEIN_KINASE_SIGNATURES)
        has_pi3_kinase = bool(all_sigs & PI3_KINASE_SIGNATURES)
        has_horma_sig = bool(all_sigs & HORMA_SIGNATURES)
        other_pfam = set(pfam) - {"PF10033"}

        # Detect conserved P.Y/P.F...S/Y...R/K/H/Q alphaC motif in non-tree entries
        m_ac = re.search(r"P[A-Z][YFC][A-Z]{2}([A-Z])[A-Z]{3}[A-Z]([A-Z])[A-Z]", eval_seq[:260])
        s127_aa = m_ac.group(1) if m_ac else "-"
        r133_aa = m_ac.group(2) if m_ac else "-"
        s127_str = f"{s127_aa}{m_ac.start(1) + 1}" if m_ac else "-"
        r133_str = f"{r133_aa}{m_ac.start(2) + 1}" if m_ac else "-"
        has_fvmi_lir = bool(re.search(r"[DE][DE]FVMI", eval_seq))

        arch = classify_architecture(
            source_set=source_set,
            uniprot_deleted=(u_status == "deleted_in_uniprot"),
            subfamily=sf,
            in_ptn_euk=False,
            in_saccharomycetales=non_tree_sacc,
            seq_len=len(eval_seq),
            has_horma_sig=has_horma_sig,
            horma_msa_occ=0,
            idr_tail_aa=max(0, len(eval_seq) - 200),
            s127_aa=s127_aa,
            r133_aa=r133_aa,
            other_pfam=other_pfam,
        )

        rows_out.append(
            {
                "source_set": source_set,
                "an_id": "-",
                "ptn_id": "-",
                "in_ptn001268151": False,
                "organism": org,
                "accession": acc,
                "gene": gene,
                "subfamily": sf,
                "in_entries_csv": acc in entries_csv,
                "in_focal_19": acc in focal_19,
                "uniprot_status": u_status,
                "uniprot_sv": sv,
                "uniprot_len": u_len if u_len else "-",
                "panther19_len": "-",
                "seq_reconciliation": "non_tree_uniprot_only",
                "has_protein_kinase_domain": has_prot_kinase,
                "has_pi3_kinase_domain": has_pi3_kinase,
                "has_horma_pf10033": has_horma_sig,
                "horma_msa_aligned_of_190": "-",
                "idr_msa_aligned_of_309": "-",
                "mim_msa_aligned_of_58": "-",
                "idr_tail_len_aa": max(0, len(eval_seq) - 200) if eval_seq else "-",
                "atg9_groove_sites": "-",
                "atg101_alphaC_sites": f"{s127_str}/-/{r133_str}/-" if m_ac else "-",
                "has_fvmi_type_lir": has_fvmi_lir,
                "lir_msa": "FVMI_seq" if has_fvmi_lir else "-",
                "ulk1_mim_sites": "-",
                "disorder_fraction": disorder,
                "interpro_ids": ";".join(interpro) if interpro else "-",
                "pfam_ids": ";".join(pfam) if pfam else "-",
                "architecture_class": arch,
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    tree_rows = [r for r in rows_out if r["source_set"] == "panther19_tree"]
    print(f"Wrote {out_tsv} ({len(rows_out)} total rows: {len(tree_rows)} PANTHER 19.0 leaves + {len(rows_out) - len(tree_rows)} non-tree)")
    print("  in_entries_csv:", sum(1 for r in rows_out if r["in_entries_csv"]))
    print("  in_focal_19:", sum(1 for r in rows_out if r["in_focal_19"]))
    print("  has_protein_kinase_domain:", sum(1 for r in rows_out if r["has_protein_kinase_domain"]))
    print("  has_pi3_kinase_domain:", sum(1 for r in rows_out if r["has_pi3_kinase_domain"]))
    print("  tree subfamily counts:", dict(Counter(str(r["subfamily"]) for r in tree_rows)))
    print("  architecture counts:", dict(Counter(str(r["architecture_class"]) for r in rows_out)))
    print("  tree reconciliation counts:", dict(Counter(str(r["seq_reconciliation"]) for r in tree_rows)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
