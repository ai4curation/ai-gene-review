#!/usr/bin/env python3
"""Reproducible non-circular sequence and domain-architecture survey of PANTHER:PTHR23069.

Quantifies across all 11 Swiss-Prot entries in PTHR23069-entries.csv, all 28 PANTHER 19.0
reference-proteome entries in .cache/panther/panther-members-19.0.tsv, and representative
leaves covering every PTHR23069 subfamily (SF0, SF4, SF5, SF7, SF10, SF11) plus the Bikont
PAINT seed Q385D4:
  1. Domain architecture from InterPro/Pfam/PROSITE signatures ONLY (zero GO term input).
  2. Exact 1-based positions and conservation of AAA1 (D1) catalytic and pore-loop residues
     (Walker A P-loop Lys, pore-loop 1 aromatic Trp/Tyr, Walker B Asp/Glu, Sensor-1 Asn,
     trans-acting arginine fingers Arg) versus AAA2 (D2) P-loop/Walker-B degeneration.
  3. Exact 1-based positions and conservation of the bromodomain acetyl-lysine-binding
     pocket (ZA-loop Tyr and BC-loop Tyr/Phe-Asn motif anchored on human ATAD2 Q6PL18 SV=1).
"""

from __future__ import annotations

import csv
import gzip
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
ENTRIES_CSV = ROOT / "interpro/panther/PTHR23069/PTHR23069-entries.csv"
PANTHER_MEMBERS_TSV = ROOT / ".cache/panther/panther-members-19.0.tsv"
TXT_CACHE = ROOT / ".cache/uniprot_txt"
SEQ_CACHE = ROOT / ".cache/uniprot_seq"
OUT_TSV = Path(__file__).resolve().parent / "member_architectures.tsv"

# Additional representative PANTHER 19.0 tree leaves covering SF10, SF11, green-algal SF7,
# and the Bikont PAINT seed Q385D4 (Trypanosoma brucei).
EXTRA_TREE_LEAVES: dict[str, str] = {
    "Q385D4": "PTHR23069:SF0",
    "B6K1H7": "PTHR23069:SF10",
    "M4EUG7": "PTHR23069:SF11",
    "A0A078FD79": "PTHR23069:SF11",
    "A0A2K3DMH1": "PTHR23069:SF7",
}


def fetch_uniprot_txt(acc: str) -> str:
    """Return UniProt flatfile text, caching under gitignored .cache/uniprot_txt/."""
    TXT_CACHE.mkdir(parents=True, exist_ok=True)
    SEQ_CACHE.mkdir(parents=True, exist_ok=True)
    path = TXT_CACHE / f"{acc}.txt"
    if not path.exists():
        req = urllib.request.Request(
            f"https://rest.uniprot.org/uniprotkb/{acc}.txt",
            headers={"User-Agent": "ai-gene-review-bioinformatics"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            if raw[:2] == bytes([31, 139]):
                raw = gzip.decompress(raw)
            path.write_text(raw.decode("utf-8"))
    return path.read_text()


def parse_uniprot_txt(acc: str, txt: str) -> dict[str, object]:
    """Extract sequence, version, taxonomy, and non-GO structural domain cross-references."""
    sv = 1
    reviewed = False
    gene = ""
    organism = ""
    tax_id = ""
    interpro: list[str] = []
    pfam: list[str] = []
    prosite: list[str] = []
    ft_domains: list[tuple[int, int, str]] = []
    has_signal = False
    seq_parts: list[str] = []
    in_sq = False

    lines = txt.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version (\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   ") and not gene:
            m = re.search(r"(?:Name|ORFNames|OrderedLocusNames)=([^;{]+)", line)
            if m:
                gene = m.group(1).strip().split()[0]
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].strip().rstrip(".")
        elif line.startswith("OX   ") and not tax_id:
            m = re.search(r"NCBI_TaxID=(\d+)", line)
            if m:
                tax_id = m.group(1)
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
        elif line.startswith("FT   SIGNAL"):
            has_signal = True
        elif line.startswith("FT   DOMAIN"):
            m = re.search(r"(\d+)\.\.(\d+)", line)
            note = ""
            if i + 1 < len(lines) and "/note=" in lines[i + 1]:
                nm = re.search(r'/note="([^"]+)"', lines[i + 1])
                if nm:
                    note = nm.group(1)
            if m:
                ft_domains.append((int(m.group(1)), int(m.group(2)), note))
        elif line.startswith("SQ   "):
            in_sq = True
        elif in_sq:
            if line.startswith("//"):
                break
            seq_parts.append(re.sub(r"\s+", "", line))

    seq = "".join(seq_parts)
    # Sync gitignored .cache/uniprot_seq for offline residue validation
    seq_file = SEQ_CACHE / f"{acc}.seq"
    sv_file = SEQ_CACHE / f"{acc}.sv"
    if seq and not seq_file.exists():
        seq_file.write_text(seq)
        sv_file.write_text(str(sv))

    return {
        "acc": acc,
        "sv": sv,
        "reviewed": reviewed,
        "gene": gene or acc,
        "organism": organism,
        "tax_id": tax_id,
        "length": len(seq),
        "seq": seq,
        "interpro": interpro,
        "pfam": pfam,
        "prosite": prosite,
        "ft_domains": ft_domains,
        "has_signal": has_signal,
    }


def analyze_aaa_and_bromo(info: dict[str, object]) -> dict[str, str]:
    """Identify 1-based AAA1 catalytic/pore sites, AAA2 degeneration, and bromodomain KAc pocket."""
    seq = str(info["seq"])
    interpro = set(info["interpro"])  # type: ignore[arg-type]
    ft_domains = list(info["ft_domains"])  # type: ignore[arg-type]

    # 1. AAA1 (D1) catalytic & pore-loop 1 motifs
    wa_match = re.search(r"G..GTGKT", seq)
    aaa1_status = "ABSENT"
    wa_motif = "-"
    wa_lys = "-"
    pl1_aromatic = "-"
    wb_motif = "-"
    wb_glu = "-"
    s1_asn = "-"
    rf_arg = "-"
    aaa2_ploop_like = "-"
    aaa2_wb_like = "-"

    if wa_match:
        wa0 = wa_match.start()  # 0-based start of GxxGTGKT
        wa_motif = f"{wa0 + 1}-{wa0 + 8}:{seq[wa0:wa0 + 8]}"
        wa_lys = f"{seq[wa0 + 6]}{wa0 + 7}"

        # Pore-loop 1 sits ~37-38 aa downstream of Walker A start ([KRH][WFY][IVLMCAH]G[ED])
        pl_win = seq[wa0 + 30 : wa0 + 48]
        pl_m = re.search(r"[KRH]([WFY])[IVLMCAH]G[ED]", pl_win)
        if pl_m:
            aro_idx = wa0 + 30 + pl_m.start(1)
            pl1_aromatic = f"{seq[aro_idx]}{aro_idx + 1}"

        # Walker B sits ~58-65 aa downstream ([ILVFM]{4}DE[IVL]D)
        wb_win = seq[wa0 + 52 : wa0 + 75]
        wb_m = re.search(r"[ILVFM]{4}D([E])[IVLA][DNAE]", wb_win)
        if wb_m:
            wb0 = wa0 + 52 + wb_m.start()
            glu_idx = wa0 + 52 + wb_m.start(1)
            wb_motif = f"{wb0 + 1}-{wb0 + 8}:{seq[wb0:wb0 + 8]}"
            wb_glu = f"{seq[glu_idx]}{glu_idx + 1}"

        # Sensor-1 (IGATN[RY]..) and Arginine fingers (RPGRFD) sit ~100-140 aa downstream
        sr_win = seq[wa0 + 100 : wa0 + 140]
        s1_m = re.search(r"IGAT(N)[RY]", sr_win) or re.search(r"T(N)R.[DNE]", sr_win)
        if s1_m:
            n_idx = wa0 + 100 + s1_m.start(1)
            s1_asn = f"{seq[n_idx]}{n_idx + 1}"
        rf_m = re.search(r"(R)PG(R)[FY]D", sr_win)
        if rf_m:
            r1_idx = wa0 + 100 + rf_m.start(1)
            r2_idx = wa0 + 100 + rf_m.start(2)
            rf_arg = f"{seq[r1_idx]}{r1_idx + 1}/{seq[r2_idx]}{r2_idx + 1}"

        if all(x != "-" for x in (wa_lys, pl1_aromatic, wb_glu, s1_asn, rf_arg)):
            aaa1_status = "INTACT_CATALYTIC_AND_PORE"
        else:
            aaa1_status = "PARTIAL"

        # 2. AAA2 (D2) region (~280-450 aa downstream of AAA1 Walker A): check for any canonical GxxGxGK[TS]
        aaa2_region = seq[wa0 + 250 : min(len(seq), wa0 + 480)]
        aaa2_wa = re.search(r"G..G.GK[TS]", aaa2_region)
        if aaa2_wa:
            p0 = wa0 + 250 + aaa2_wa.start()
            aaa2_ploop_like = f"ACTIVE:{p0 + 1}:{aaa2_region[aaa2_wa.start():aaa2_wa.end()]}"
        else:
            deg_m = re.search(r"G..G.GQ[GTSAQ]", aaa2_region)
            if deg_m:
                p0 = wa0 + 250 + deg_m.start()
                aaa2_ploop_like = f"DEGENERATE_NO_LYS({p0 + 1}:{deg_m.group(0)})"
            else:
                aaa2_ploop_like = "DEGENERATE_NO_PLOOP_LYS"
        aaa2_wb = re.search(r"[ILVFM]{4}DE[IVL][DE]", aaa2_region)
        aaa2_wb_like = "ACTIVE_DEID" if aaa2_wb else "DEGENERATE_NO_DEID"

    # 3. Chromatin reader module (C-terminal Bromodomain vs N-terminal EPHD vs absent)
    has_ephd = "IPR034732" in interpro or any("EPHD" in n or "PHD" in n for _, _, n in ft_domains)
    has_bromo_ipr = "IPR001487" in interpro or "IPR036427" in interpro
    bromo_span: tuple[int, int] | None = None
    for st, en, note in ft_domains:
        if "Bromo" in note:
            bromo_span = (st, en)
            break

    reader_arch = "NONE"
    za_tyr = "-"
    bc_motif = "-"
    kac_pocket = "ABSENT"

    if has_ephd and not has_bromo_ipr and bromo_span is None:
        reader_arch = "N_TERM_EPHD_NO_BROMODOMAIN"
        kac_pocket = "NO_BROMODOMAIN_EPHD_REPLACEMENT"
    elif bromo_span is not None or has_bromo_ipr:
        if bromo_span is not None:
            bst, ben = bromo_span
            reader_arch = f"BROMODOMAIN({bst}-{ben})"
            bseq = seq[bst - 1 : ben]
            b0 = bst - 1
        else:
            # Fallback window for unannotated bromodomain-like helical bundle (e.g., Q385D4)
            b0 = max(0, len(seq) - 420)
            bseq = seq[b0 : min(len(seq), b0 + 300)]
            reader_arch = f"BROMODOMAIN_LIKE_SF({b0 + 1}-{b0 + len(bseq)})"

        # Canonical ZA-loop Tyr sits between the PV/DV turn and the conserved PMD/PIC alpha-A anchor
        za_m = re.search(r"[PVD][VDTAI][A-Z]{2,4}[PVAEFQS][DENP]([Y])[A-Z]{5,6}[P][MI][DCST]", bseq)
        if za_m:
            yi = b0 + za_m.start(1)
            za_tyr = f"{seq[yi]}{yi + 1}"
        else:
            # Check aligned fungal non-canonical ZA-loop position (EPETSNDP in Yta7, DPETGHSY in Abo1)
            za_nc = re.search(r"[ED]PET[TG]?([SH])[NSY]", bseq)
            if za_nc:
                si = b0 + za_nc.start(1)
                za_tyr = f"{seq[si]}{si + 1}(subst)"

        # Canonical BC-loop KAc-coordinating motif: [LMIV]{2}[A-Z]{2}NA[A-Z]{2}([YF])(N)
        bc_canon = re.search(r"[LMIV]{2}[A-Z]{2}NA[A-Z]{2}([YF])(N)[PGHS]", bseq)
        if bc_canon:
            y_idx = b0 + bc_canon.start(1)
            n_idx = b0 + bc_canon.start(2)
            bc_motif = f"{seq[y_idx]}{y_idx + 1}-{seq[n_idx]}{n_idx + 1}({bseq[bc_canon.start():bc_canon.end()]})"
            if za_tyr.startswith("Y"):
                kac_pocket = "CANONICAL_TYR_ASN"
            else:
                kac_pocket = "PARTIAL_ASN_ONLY"
        else:
            # Check fungal/protist aligned αB C-terminus [DE]I.[LMIV]{2}..D[AC][A-Z]{2}([A-Z])([A-Z])[GSED]
            bc_alt = re.search(r"[LMIV]{2}[A-Z]{2}D[AC][A-Z]{2}([A-Z])([A-Z])[GSDE]", bseq)
            if bc_alt:
                p1 = b0 + bc_alt.start(1)
                p2 = b0 + bc_alt.start(2)
                bc_motif = f"{seq[p1]}{p1 + 1}-{seq[p2]}{p2 + 1}({bseq[bc_alt.start():bc_alt.end()]})"
                kac_pocket = "NONCANONICAL_SUBSTITUTED"
            else:
                bc_alt2 = re.search(r"[LMIV]{2}TN[A-Z]{2}([A-Z])([A-Z])[YH]", bseq)
                if bc_alt2:
                    p1 = b0 + bc_alt2.start(1)
                    p2 = b0 + bc_alt2.start(2)
                    bc_motif = f"{seq[p1]}{p1 + 1}-{seq[p2]}{p2 + 1}({bseq[bc_alt2.start():bc_alt2.end()]})"
                    kac_pocket = "NONCANONICAL_SUBSTITUTED"
                else:
                    kac_pocket = "DIVERGENT_NO_KAC_MOTIF"

    if bool(info["has_signal"]) and aaa1_status == "ABSENT":
        reader_arch = "SECRETED_SPORE_WALL_HMM_FALSE_POSITIVE"

    return {
        "aaa1_status": aaa1_status,
        "wa_motif": wa_motif,
        "wa_lys": wa_lys,
        "pl1_aromatic": pl1_aromatic,
        "wb_motif": wb_motif,
        "wb_glu": wb_glu,
        "s1_asn": s1_asn,
        "rf_arg": rf_arg,
        "aaa2_ploop": aaa2_ploop_like,
        "aaa2_wb": aaa2_wb_like,
        "reader_arch": reader_arch,
        "za_tyr": za_tyr,
        "bc_motif": bc_motif,
        "kac_pocket": kac_pocket,
    }


def main() -> None:
    subfamily_by_acc: dict[str, str] = {}
    in_entries_csv: set[str] = set()
    in_panther_ref: set[str] = set()

    with ENTRIES_CSV.open() as fh:
        for row in csv.DictReader(fh):
            acc = row["id"].strip()
            in_entries_csv.add(acc)
            subfamily_by_acc[acc] = row["subfamily"].strip()

    with PANTHER_MEMBERS_TSV.open() as fh:
        for line in fh:
            if "PTHR23069" in line:
                acc, sf = line.strip().split("\t")[:2]
                in_panther_ref.add(acc)
                subfamily_by_acc.setdefault(acc, sf)

    for acc, sf in EXTRA_TREE_LEAVES.items():
        subfamily_by_acc.setdefault(acc, sf)

    fieldnames = [
        "accession",
        "sequence_version",
        "reviewed",
        "in_entries_csv",
        "in_panther_ref",
        "subfamily",
        "gene",
        "tax_id",
        "organism",
        "length",
        "interpro_domains",
        "aaa1_status",
        "aaa1_walker_a_lys",
        "aaa1_pore_loop1_aromatic",
        "aaa1_walker_b_glu",
        "aaa1_sensor1_asn",
        "aaa1_arg_fingers",
        "aaa2_ploop_state",
        "aaa2_walkerb_state",
        "reader_architecture",
        "bromo_za_tyr",
        "bromo_bc_dyad",
        "kac_pocket_status",
    ]

    rows_out: list[dict[str, object]] = []
    for acc in sorted(subfamily_by_acc, key=lambda a: (subfamily_by_acc[a], a)):
        txt = fetch_uniprot_txt(acc)
        info = parse_uniprot_txt(acc, txt)
        res = analyze_aaa_and_bromo(info)
        rows_out.append(
            {
                "accession": acc,
                "sequence_version": info["sv"],
                "reviewed": info["reviewed"],
                "in_entries_csv": acc in in_entries_csv,
                "in_panther_ref": acc in in_panther_ref,
                "subfamily": subfamily_by_acc[acc],
                "gene": info["gene"],
                "tax_id": info["tax_id"],
                "organism": info["organism"],
                "length": info["length"],
                "interpro_domains": ";".join(sorted(set(info["interpro"]))),  # type: ignore[arg-type]
                "aaa1_status": res["aaa1_status"],
                "aaa1_walker_a_lys": res["wa_lys"],
                "aaa1_pore_loop1_aromatic": res["pl1_aromatic"],
                "aaa1_walker_b_glu": res["wb_glu"],
                "aaa1_sensor1_asn": res["s1_asn"],
                "aaa1_arg_fingers": res["rf_arg"],
                "aaa2_ploop_state": res["aaa2_ploop"],
                "aaa2_walkerb_state": res["aaa2_wb"],
                "reader_architecture": res["reader_arch"],
                "bromo_za_tyr": res["za_tyr"],
                "bromo_bc_dyad": res["bc_motif"],
                "kac_pocket_status": res["kac_pocket"],
            }
        )

    OUT_TSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_TSV.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows to {OUT_TSV}")
    for r in rows_out:
        print(
            f"{r['subfamily']:14s} | {r['accession']:10s} (SV={r['sequence_version']}) | "
            f"{str(r['gene']):12.12s} | {r['aaa1_status']:25s} | "
            f"WA={r['aaa1_walker_a_lys']:5s} PL1={r['aaa1_pore_loop1_aromatic']:5s} "
            f"WB={r['aaa1_walker_b_glu']:5s} S1={r['aaa1_sensor1_asn']:5s} RF={r['aaa1_arg_fingers']:9s} | "
            f"{r['kac_pocket_status']:31s} | ZA={r['bromo_za_tyr']:6s} BC={r['bromo_bc_dyad']}"
        )


if __name__ == "__main__":
    main()
