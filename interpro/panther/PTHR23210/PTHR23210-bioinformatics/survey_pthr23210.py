#!/usr/bin/env python3
"""Reproducible sequence, domain-architecture, and MSA residue survey of PANTHER PTHR23210.

Surveys all 55 leaves of the PANTHER 19.0 PTHR23210 phylogenetic tree across 31 species,
which is a strict superset of:
  1. All 6 reviewed Swiss-Prot entries in ``../PTHR23210-entries.csv``; and
  2. All 19 focal reference-proteome members in ``.cache/panther/panther-members-19.0.tsv``
     spanning subfamilies ``SF22``, ``SF23``, ``SF26``, ``SF27``, and ``SF28``.

Uses ONLY amino-acid sequences, non-GO domain/region annotations from UniProtKB flatfiles
(InterPro, Pfam, PROSITE, SMART, and sequence feature tables), and the PANTHER 19.0 tree
and 990-column multiple sequence alignment (ZERO Gene Ontology input). Explicitly reconciles
live UniProtKB sequences against PANTHER 19.0 stored leaf sequences where entries were
deleted from Ensembl/UniProtKB or updated in sequence version.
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
    "Q6VMQ6": ROOT / "genes/human/ATF7IP/ATF7IP-uniprot.txt",
    "Q5U623": ROOT / "genes/human/ATF7IP2/ATF7IP2-uniprot.txt",
    "Q7TT18": ROOT / "genes/mouse/Atf7ip/Atf7ip-uniprot.txt",
    "Q3UL97": ROOT / "genes/mouse/Atf7ip2/Atf7ip2-uniprot.txt",
    "Q7KMH9": ROOT / "genes/DROME/wde/wde-uniprot.txt",
    "Q5ZIE8": ROOT / "genes/CHICK/ATF7IP/ATF7IP-uniprot.txt",
}

SET_SIGNATURES = frozenset({"IPR001214", "IPR046341", "PF00856", "PS50280", "SM00317"})
PLOOP_ATPASE_SIGNATURES = frozenset({"IPR027417", "PF00004", "PS00017", "SM00382"})
DOMAIN1_SIGNATURES = frozenset({"IPR031870", "PF16788"})
FN3_SIGNATURES = frozenset({"IPR056565", "PF16794", "IPR003961", "PS50853", "SM00060"})

# Anchor positions on human ATF7IP (UniProtKB:Q6VMQ6, SV=3, 1270 aa)
ANCHOR_ACC = "Q6VMQ6"
ANCHOR_SITES_1BASED = {
    "k16_mimic": 16,
    "t17_mimic": 17,
    "f615_d1": 615,
    "d616_d1": 616,
    "c631_d1": 631,
    "i646_d1": 646,
    "l649_d1": 649,
    "k651_d1": 651,
    "v966_sim": 966,
    "i967_sim": 967,
    "d968_sim": 968,
    "l969_sim": 969,
    "t970_sim": 970,
    "w1181_fn3": 1181,
    "y1196_fn3": 1196,
    "w1213_fn3": 1213,
    "l1224_fn3": 1224,
    "f1241_fn3": 1241,
    "r1251_fn3": 1251,
}


def load_entries_csv_ids() -> set[str]:
    out: set[str] = set()
    with (FAMILY_DIR / "PTHR23210-entries.csv").open() as fh:
        for row in csv.DictReader(fh):
            out.add(row["id"].strip())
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
    """Parse sequence, non-GO domain signatures, and disorder/coiled-coil spans."""
    lines = txt.splitlines()
    reviewed = False
    sv = 1
    gene = ""
    interpro: list[str] = []
    pfam: list[str] = []
    prosite: list[str] = []
    smart: list[str] = []
    coiled_spans: list[str] = []
    nls_spans: list[str] = []
    disordered_aa = 0
    seq_parts: list[str] = []
    in_seq = False

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version\s+(\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   ") and not gene:
            for key in ("Name=", "ORFNames=", "OrderedLocusNames="):
                if key in line:
                    gene = line.split(key, 1)[1].split(";")[0].split("{")[0].strip()
                    break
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
        elif line.startswith("FT   COILED"):
            coiled_spans.append(line.split()[2])
        elif line.startswith("FT   MOTIF"):
            span = line.split()[2]
            j = i + 1
            note = ""
            while j < len(lines) and lines[j].startswith("FT                   "):
                if '/note="' in lines[j]:
                    note = lines[j].split('/note="', 1)[1].split('"', 1)[0]
                    break
                j += 1
            if "Nuclear localization" in note:
                nls_spans.append(span)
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
        "gene": gene,
        "seq": seq,
        "interpro": interpro,
        "pfam": pfam,
        "prosite": prosite,
        "smart": smart,
        "coiled_spans": coiled_spans,
        "nls_spans": nls_spans,
        "disorder_fraction": round(disordered_aa / len(seq), 3) if seq else 0.0,
    }


def classify_architecture(
    uniprot_deleted: bool,
    has_d1_hmm: bool,
    d1_msa_occ: int,
    d1_conserved_count: int,
    has_fn3_hmm: bool,
    fn3_msa_occ: int,
    fn3_conserved_count: int,
    other_pfam: set[str],
) -> str:
    if uniprot_deleted and d1_msa_occ >= 80 and fn3_msa_occ >= 90 and fn3_conserved_count == 6:
        return "canonical_Domain1+FN3_uniprot_deleted"
    if has_d1_hmm and d1_msa_occ >= 60 and has_fn3_hmm and fn3_msa_occ >= 60:
        return "canonical_Domain1+FN3"
    if not has_d1_hmm and d1_msa_occ >= 60 and has_fn3_hmm and fn3_msa_occ >= 60:
        return "metazoan_divergent_CC+FN3"
    if has_d1_hmm and d1_msa_occ >= 60 and not has_fn3_hmm:
        return "N_term_Domain1_only_fragment"
    if d1_msa_occ < 60 and has_fn3_hmm and fn3_msa_occ >= 60:
        if other_pfam:
            return "mosaic_or_divergent+FN3"
        return "FN3_only_or_N_truncated"
    if "PF00172" in other_pfam:
        return "non_mcaf_fungal_Zn2Cys6_outgroup"
    if d1_conserved_count == 0 and fn3_conserved_count == 0:
        return "diverged_lacking_Domain1_and_FN3"
    return "diverged_lacking_Domain1_and_FN3"


def main() -> int:
    entries_csv = load_entries_csv_ids()
    arts = panther_artifacts(ROOT / "interpro" / "panther")
    focal_19 = {acc for acc, sf in arts.members.items() if sf.startswith("PTHR23210")}

    rel = PantherRelease(ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite")
    tree = rel.tree("PTHR23210")
    if tree is None:
        raise RuntimeError("PTHR23210 tree not found in PANTHER 19.0 database")
    msa = rel.alignment("PTHR23210")
    pthr_seqs = rel.sequences("PTHR23210")

    anchor_txt = fetch_uniprot_txt(ANCHOR_ACC)
    if anchor_txt is None:
        raise RuntimeError(f"Anchor {ANCHOR_ACC} missing")
    anchor_info = parse_uniprot_non_go(anchor_txt)
    anchor_seq = str(anchor_info["seq"])
    anchor_emb = embed_row(msa["AN42"], anchor_seq)
    if anchor_emb is None:
        raise RuntimeError("Anchor Q6VMQ6 failed MSA embedding")

    site_cols: dict[str, int] = {}
    for name, pos1 in ANCHOR_SITES_1BASED.items():
        col = column_of_position(anchor_emb, pos1)
        if col is None:
            raise RuntimeError(f"Anchor site {name} at {pos1} has no MSA column")
        site_cols[name] = col

    d1_cols = [
        c
        for pos in range(574, 667)
        if (c := column_of_position(anchor_emb, pos)) is not None
    ]
    fn3_cols = [
        c
        for pos in range(1160, 1271)
        if (c := column_of_position(anchor_emb, pos)) is not None
    ]

    rows_out: list[dict[str, object]] = []
    for an in tree.leaves_below(tree.root):
        lf = tree.leaf(an)
        acc = lf.accession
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
            coiled = "-"
            nls = "-"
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
            coiled = ";".join(info["coiled_spans"]) if info["coiled_spans"] else "-"  # type: ignore[arg-type]
            nls = ";".join(info["nls_spans"]) if info["nls_spans"] else "-"  # type: ignore[arg-type]
            disorder = f"{info['disorder_fraction']:.3f}"
            eval_seq = useq

        all_sigs = set(interpro) | set(pfam) | set(prosite) | set(smart)
        has_set = bool(all_sigs & SET_SIGNATURES)
        has_ploop = bool(all_sigs & PLOOP_ATPASE_SIGNATURES)
        has_mcaf_ipr = "IPR026085" in all_sigs
        has_d1_hmm = bool(all_sigs & DOMAIN1_SIGNATURES)
        has_fn3_hmm = bool(all_sigs & FN3_SIGNATURES)
        other_pfam = set(pfam) - {"PF16788", "PF16794"}

        d1_msa_occ = sum(1 for c in d1_cols if msa[an][c] != "-")
        fn3_msa_occ = sum(1 for c in fn3_cols if msa[an][c] != "-")

        # Project anchor sites via PANTHER 19.0 MSA; when UniProt updated length (D3ZS88),
        # verify residue position in current UniProt sequence as well.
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
            # Fallback for updated isoform (e.g. D3ZS88 SV=5) where an unaligned region changed:
            # locate exact surrounding 9-mer from PANTHER sequence inside current UniProt sequence.
            lo = max(0, p_pos - 5)
            hi = min(len(pseq), p_pos + 4)
            kmer = pseq[lo:hi]
            idx = eval_seq.find(kmer)
            if idx >= 0:
                mapped_pos = idx + (p_pos - lo)
                return f"{eval_seq[mapped_pos - 1]}{mapped_pos}"
            return f"{aa}{p_pos}(pthr)"

        mimic_block = "".join(
            pseq[emb_pthr[c][0] - 1] if emb_pthr[c][0] > 0 else "-"
            for c in range(22, 26)
        )
        mimic_msa_hit = bool(re.fullmatch(r"[AG][RK]KT", mimic_block))
        # Reconcile full-sequence N-terminus (aa 1..80) against PANTHER MSA cols 22..25:
        # Murinae Atf7ip2 (Q3UL97, A0A8I5ZM83) carries an internal ~230-aa disordered linker
        # contraction that leaves its intact N-terminal 14-AKKT-17 (K16/T17) unaligned in MSA cols 22..25.
        nterm_match = re.search(r"[KVILF][RK]([AG][RK]KT)M", eval_seq[:80])
        has_h3k9_mimic = mimic_msa_hit or bool(nterm_match)
        if mimic_msa_hit:
            mimic_report = f"{mimic_block}({proj(site_cols['k16_mimic'])})"
        elif nterm_match:
            k_pos1 = nterm_match.start(1) + 3
            mimic_report = f"{nterm_match.group(1)}(K{k_pos1}_unaligned_in_msa:{mimic_block})"
        else:
            mimic_report = f"{mimic_block}({proj(site_cols['k16_mimic'])})"

        sim_block = "".join(
            pseq[emb_pthr[c][0] - 1] if emb_pthr[c][0] > 0 else "-"
            for c in range(790, 795)
        )
        sim_msa_hit = bool(re.fullmatch(r"[VIL][ILV]DLT", sim_block))
        sim_seq_match = re.search(r"([VIL][ILV]DLT)", eval_seq)
        has_canonical_sim = sim_msa_hit or bool(sim_seq_match)
        if sim_msa_hit:
            sim_report = f"{sim_block}({proj(site_cols['d968_sim'])}/{proj(site_cols['l969_sim'])})"
        elif sim_seq_match:
            d_pos1 = sim_seq_match.start(1) + 3
            sim_report = f"{sim_seq_match.group(1)}(D{d_pos1}/L{d_pos1 + 1}_unaligned_in_msa:{sim_block})"
        else:
            sim_report = f"{sim_block}({proj(site_cols['d968_sim'])}/{proj(site_cols['l969_sim'])})"
        has_basic_nls = nls != "-" or bool(re.search(r"[KR]{4,}", eval_seq))

        d1_expected_sets = [
            {"F", "Y", "L", "I", "V"},
            {"D", "E"},
            {"C"},
            {"I", "L", "V"},
            {"L", "I", "V"},
            {"K", "R"},
        ]
        d1_keys = ("f615_d1", "d616_d1", "c631_d1", "i646_d1", "l649_d1", "k651_d1")
        d1_conserved_count = sum(
            1
            for k, exp in zip(d1_keys, d1_expected_sets)
            if (v := proj(site_cols[k])) != "-" and v[0] in exp
        )
        fn3_expected = ["W", "Y", "W", "L", "F", "R"]
        fn3_keys = (
            "w1181_fn3",
            "y1196_fn3",
            "w1213_fn3",
            "l1224_fn3",
            "f1241_fn3",
            "r1251_fn3",
        )
        fn3_conserved_count = sum(
            1
            for k, exp in zip(fn3_keys, fn3_expected)
            if (v := proj(site_cols[k])) != "-" and v[0] == exp
        )

        arch = classify_architecture(
            uniprot_deleted=(u_status == "deleted_in_uniprot"),
            has_d1_hmm=has_d1_hmm,
            d1_msa_occ=d1_msa_occ,
            d1_conserved_count=d1_conserved_count,
            has_fn3_hmm=has_fn3_hmm,
            fn3_msa_occ=fn3_msa_occ,
            fn3_conserved_count=fn3_conserved_count,
            other_pfam=other_pfam,
        )

        rows_out.append(
            {
                "an_id": an,
                "ptn_id": ptn,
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
                "has_set_domain": has_set,
                "has_ploop_atpase": has_ploop,
                "has_mcaf_ipr026085": has_mcaf_ipr,
                "has_domain1_pf16788": has_d1_hmm,
                "d1_msa_aligned_of_93": d1_msa_occ,
                "has_fn3_domain": has_fn3_hmm,
                "fn3_msa_aligned_of_109": fn3_msa_occ,
                "has_h3k9_mimic_arkt": has_h3k9_mimic,
                "n_term_mimic_msa": mimic_report,
                "d1_core_sites": "/".join(
                    proj(site_cols[k])
                    for k in ("f615_d1", "d616_d1", "c631_d1", "i646_d1", "l649_d1", "k651_d1")
                ),
                "has_sim_vidlt": has_canonical_sim,
                "sim_msa": sim_report,
                "fn3_core_sites": "/".join(
                    proj(site_cols[k])
                    for k in (
                        "w1181_fn3",
                        "y1196_fn3",
                        "w1213_fn3",
                        "l1224_fn3",
                        "f1241_fn3",
                        "r1251_fn3",
                    )
                ),
                "has_basic_nls": has_basic_nls,
                "coiled_spans": coiled,
                "disorder_fraction": disorder,
                "interpro_ids": ";".join(interpro) if interpro else "-",
                "pfam_ids": ";".join(pfam) if pfam else "-",
                "prosite_ids": ";".join(prosite) if prosite else "-",
                "architecture_class": arch,
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    fieldnames = list(rows_out[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {out_tsv} ({len(rows_out)} PANTHER 19.0 leaves)")
    print("  in_entries_csv:", sum(1 for r in rows_out if r["in_entries_csv"]))
    print("  in_focal_19:", sum(1 for r in rows_out if r["in_focal_19"]))
    print("  has_set_domain:", sum(1 for r in rows_out if r["has_set_domain"]))
    print("  has_ploop_atpase:", sum(1 for r in rows_out if r["has_ploop_atpase"]))
    print("  subfamily counts:", dict(Counter(str(r["subfamily"]) for r in rows_out)))
    print("  architecture counts:", dict(Counter(str(r["architecture_class"]) for r in rows_out)))
    print("  reconciliation counts:", dict(Counter(str(r["seq_reconciliation"]) for r in rows_out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
