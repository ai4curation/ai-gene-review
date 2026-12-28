"""Reproducible, non-circular sequence and motif survey of PANTHER:PTHR24092.

Data sources (strictly non-GO):
  1. PANTHER 19.0 release SQLite database (``.cache/panther_release/PANTHER19.0.sqlite``):
     phylogenetic tree, full-length ungapped native sequences, and alignment rows.
  2. ``interpro/panther/PTHR24092/PTHR24092-entries.csv``: reviewed UniProtKB/Swiss-Prot
     member metadata (including non-tree Swiss-Prot members).
  3. Committed ``genes/<species>/<gene>/<gene>-uniprot.txt`` flatfiles for the six Batch 54
     target genes (reading ONLY ``ID``, ``AC``, ``DT``, ``FT``, and ``SQ`` blocks; lines
     beginning with ``DR   GO;`` and ``*-goa.tsv`` files are never read).

Coordinate discipline:
  Every motif slice is mapped from 0-based PANTHER 19.0 MSA columns to 1-based ungapped
  UniProt coordinates via ``embed_row`` and then sliced directly from the ungapped native
  UniProt sequence (never across gapped MSA rows).
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import LEAF, PantherRelease, embed_row

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
REPO_ROOT = FAMILY_DIR.parents[2]
FAMILY_ID = "PTHR24092"

# 0-based MSA columns anchored on human ATP8A2 (UniProtKB:Q9NTI2, 1188 aa, SV=3)
COL_TM1_DYAD_1 = 70    # Q9NTI2 Gln107 (TM1 entry-gate dyad pos 1)
COL_TM1_DYAD_2 = 71    # Q9NTI2 Gln108 (TM1 entry-gate dyad pos 2)
COL_DGET_GLU = 171     # Q9NTI2 Glu210 (A-domain dephosphorylation DGE[TS] catalytic Glu)
COL_TM4_EXO = 329      # Q9NTI2 Asn371 (TM4 exoplasmic headgroup-pocket polar sensor)
COL_TM4_EXO2 = 330     # Q9NTI2 Asn372 (adjacent TM4 exoplasmic residue; Asn504 in DRS2)
COL_TM4_PRO = 333      # Q9NTI2 Pro375 (TM4 P[IVL]S[LM] helix-breaker Pro)
COL_TM4_HYD = 334      # Q9NTI2 Ile376 (TM4 central hydrophobic gate Ile/Val)
COL_TM4_SER = 335      # Q9NTI2 Ser377 (TM4 sn-2 ester / headgroup Ser)
COL_DKTGT_ASP = 386    # Q9NTI2 Asp428 (P-domain DKTGTLT phosphorylation nucleophile Asp)
COL_GDGXND_D1 = 764    # Q9NTI2 Asp821 (P-domain GDGxND Mg2+ ligand Asp1)
COL_GDGXND_D2 = 768    # Q9NTI2 Asp825 (P-domain GDGxND Mg2+ ligand Asp2)
COL_TM6_ASN = 860      # Q9NTI2 Asn917 (TM6 lipid-induced dephosphorylation sensor Asn)

CTAIL_MOTIF_RE = re.compile(r"[GA][YF]AFS")
CASPASE_MOTIF_RE = re.compile(r"(?:[DE][A-Z]{2}DG|EVDG|QTDG)")

TARGET_UNIPROT_FILES = {
    "Q9NTI2": REPO_ROOT / "genes/human/ATP8A2/ATP8A2-uniprot.txt",
    "O43520": REPO_ROOT / "genes/human/ATP8B1/ATP8B1-uniprot.txt",
    "O75110": REPO_ROOT / "genes/human/ATP9A/ATP9A-uniprot.txt",
    "O94823": REPO_ROOT / "genes/human/ATP10B/ATP10B-uniprot.txt",
    "Q8NB49": REPO_ROOT / "genes/human/ATP11C/ATP11C-uniprot.txt",
    "P39524": REPO_ROOT / "genes/yeast/DRS2/DRS2-uniprot.txt",
}

CLADE_BY_SUBFAMILY = {
    # Class 1a (ATP8A / DRS2 / tat-1)
    "PTHR24092:SF98": "P4A_Class1a_ATP8A2",
    "PTHR24092:SF221": "P4A_Class1a_ATP8A1",
    "PTHR24092:SF150": "P4A_Class1a_DRS2_TAT1",
    # Class 1b (ATP8B1-4 / FetA) & fungal DNF3
    "PTHR24092:SF48": "P4A_Class1b_ATP8B1",
    "PTHR24092:SF46": "P4A_Class1b_ATP8B2",
    "PTHR24092:SF78": "P4A_Class1b_ATP8B3",
    "PTHR24092:SF80": "P4A_Class1b_ATP8B4",
    "PTHR24092:SF52": "P4A_Class1b_Atp8b5_FetA",
    "PTHR24092:SF174": "P4A_Fungal_DNF3",
    # Class 2 / P4B monomeric CDC50-independent (ATP9A / ATP9B / NEO1 / tat-5)
    "PTHR24092:SF49": "P4B_Class2_ATP9A",
    "PTHR24092:SF50": "P4B_Class2_ATP9B",
    "PTHR24092:SF5": "P4B_Class2_NEO1_TAT5",
    # Class 3 fungal/plant broad-substrate (DNF1 / DNF2 / ALA3)
    "PTHR24092:SF180": "P4A_Class3_DNF1_DNF2_ALA3",
    "PTHR24092:SF206": "P4A_Class3_Fungal",
    # Class 5 metazoan PC / GlcCer (ATP10A / ATP10B / ATP10D)
    "PTHR24092:SF81": "P4A_Class5_ATP10A",
    "PTHR24092:SF79": "P4A_Class5_ATP10B",
    "PTHR24092:SF84": "P4A_Class5_ATP10D",
    # Class 6 metazoan PM PS/PE (ATP11A / ATP11B / ATP11C) & protist/apicomplexan SF175
    "PTHR24092:SF33": "P4A_Class6_ATP11A",
    "PTHR24092:SF57": "P4A_Class6_ATP11B",
    "PTHR24092:SF38": "P4A_Class6_ATP11C",
    "PTHR24092:SF175": "P4A_Protist_Apicomplexan_ALA9_GC",
}


def parse_uniprot_flatfile_non_go(path: Path) -> dict[str, object]:
    """Parse sequence, sequence version, TM count, and site features from ``*-uniprot.txt``.

    Lines starting with ``DR   GO;`` are explicitly ignored to preserve strict
    non-circularity with respect to GO annotations.
    """
    seq_chunks: list[str] = []
    in_sq = False
    tm_spans: list[str] = []
    sites: list[str] = []
    seq_version: int | None = None

    for raw in path.read_text().splitlines():
        if raw.startswith("DR   GO;"):
            continue
        if raw.startswith("DT   ") and "sequence version " in raw:
            m = re.search(r"sequence version (\d+)", raw)
            if m:
                seq_version = int(m.group(1))
        elif raw.startswith("FT   TRANSMEM"):
            parts = raw.split()
            if len(parts) >= 3:
                tm_spans.append(parts[2])
        elif raw.startswith(("FT   ACT_SITE", "FT   BINDING", "FT   SITE", "FT   MOTIF")):
            parts = raw.split()
            if len(parts) >= 3:
                sites.append(f"{parts[1]}:{parts[2]}")
        elif raw.startswith("SQ   "):
            in_sq = True
        elif raw.startswith("//"):
            in_sq = False
        elif in_sq:
            seq_chunks.append("".join(raw.split()))

    return {
        "sequence": "".join(seq_chunks),
        "sequence_version": seq_version,
        "tm_count": len(tm_spans),
        "tm_spans": ";".join(tm_spans),
        "ft_sites": ";".join(sites),
    }


def ungapped_window(seq: str, start_1based: int | None, length: int) -> str:
    """Slice ``length`` residues from ``seq`` starting at 1-based ``start_1based``."""
    if start_1based is None or start_1based < 1 or start_1based + length - 1 > len(seq):
        return "-"
    end_1based = start_1based + length - 1
    return f"{start_1based}-{seq[start_1based - 1 : end_1based]}-{end_1based}"


def res_at(seq: str, pos_1based: int | None) -> str:
    """Return ``<AA><pos>`` at 1-based ``pos_1based`` in ``seq``, or ``-``."""
    if pos_1based is None or not (1 <= pos_1based <= len(seq)):
        return "-"
    return f"{seq[pos_1based - 1]}{pos_1based}"


def classify_clade(subfamily: str) -> str:
    """Map a PANTHER subfamily ID to a human-readable P4-ATPase clade label."""
    if not subfamily:
        return "Unassigned_NonTree"
    if subfamily in CLADE_BY_SUBFAMILY:
        return CLADE_BY_SUBFAMILY[subfamily]
    return f"Other_{subfamily.split(':')[-1]}"


def find_ctail_motif(seq: str) -> str:
    """Search the C-terminal 150 residues of ungapped ``seq`` for ``[GA][YF]AFS``."""
    offset = max(0, len(seq) - 150)
    tail = seq[offset:]
    m = CTAIL_MOTIF_RE.search(tail)
    if not m:
        return "-"
    start_1 = offset + m.start() + 1
    end_1 = offset + m.end()
    return f"{start_1}-{m.group(0)}-{end_1}"


def find_caspase_n_domain_sites(seq: str, dktgt_pos: int | None) -> str:
    """Search the cytosolic N-domain caspase loop (``DKTGT + 15 .. DKTGT + 95``) for cleavage motifs."""
    if dktgt_pos is None:
        return "-"
    lo = min(len(seq), dktgt_pos + 14)
    hi = min(len(seq), dktgt_pos + 95)
    region = seq[lo:hi]
    hits = [
        f"{lo + m.start() + 1}-{m.group(0)}-{lo + m.end()}"
        for m in CASPASE_MOTIF_RE.finditer(region)
    ]
    return ";".join(hits) if hits else "-"


def classify_architecture(
    length: int,
    in_tree: bool,
    d_pos: int | None,
    d_aa: str,
    e_pos: int | None,
    e_aa: str,
) -> str:
    """Distinguish intact enzymes, multidomain fusions, genuine substitutions, and truncations."""
    if not in_tree:
        if length < 700:
            return "NON_TREE_TRUNCATED_OR_OUTLIER"
        if length >= 2000:
            return "NON_TREE_MULTIDOMAIN_GC_FUSION"
        return "NON_TREE_FULL_LENGTH"
    if length < 700 or d_pos is None or e_pos is None:
        return "TRUNCATED_GENE_MODEL"
    if d_aa != "D" or e_aa != "E":
        return "GENUINE_CATALYTIC_SUBSTITUTION"
    if length >= 2000:
        return "INTACT_MULTIDOMAIN_GC_FUSION"
    return "INTACT_CATALYTIC"


def main() -> None:
    db_path = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    rel = PantherRelease(db_path)
    tree = rel.tree(FAMILY_ID)
    aln = rel.alignment(FAMILY_ID)
    seqs = rel.sequences(FAMILY_ID)

    sp_entries: dict[str, dict[str, str]] = {}
    entries_csv = FAMILY_DIR / f"{FAMILY_ID}-entries.csv"
    with entries_csv.open() as fh:
        for row in csv.DictReader(fh):
            sp_entries[row["id"]] = row

    uniprot_checks: dict[str, dict[str, object]] = {
        acc: parse_uniprot_flatfile_non_go(path)
        for acc, path in TARGET_UNIPROT_FILES.items()
    }

    records: list[dict[str, object]] = []
    seen_accs: set[str] = set()

    for an, node in sorted(tree.nodes.items()):
        if node.event != LEAF or not node.long_id:
            continue
        m = re.search(r"UniProtKB=([A-Z0-9]+)", node.long_id)
        if not m:
            continue
        acc = m.group(1)
        seen_accs.add(acc)
        seq = seqs[node.long_id]
        ptn = tree.ptn_of.get(an, "")
        sf = tree.subfamily_of.get(an, "")
        org_parts = node.long_id.split("|")
        org = org_parts[0]
        fallback_gene = org_parts[1].split("=")[-1] if len(org_parts) > 1 else ""
        sp_row = sp_entries.get(acc)
        gene = sp_row["gene"] if sp_row and sp_row["gene"] else fallback_gene

        # Verify exact sequence identity against committed *-uniprot.txt for target genes
        if acc in uniprot_checks:
            expected_seq = str(uniprot_checks[acc]["sequence"])
            if seq != expected_seq:
                raise ValueError(f"Sequence mismatch between PANTHER 19.0 and uniprot.txt for {acc}")

        emb = embed_row(aln[an], seq)
        col2pos = {col: pos for col, (pos, _) in enumerate(emb) if pos > 0}

        p_tm1_1 = col2pos.get(COL_TM1_DYAD_1)
        p_tm1_2 = col2pos.get(COL_TM1_DYAD_2)
        p_dget_e = col2pos.get(COL_DGET_GLU)
        p_tm4_exo = col2pos.get(COL_TM4_EXO)
        p_tm4_exo2 = col2pos.get(COL_TM4_EXO2)
        p_tm4_pro = col2pos.get(COL_TM4_PRO)
        p_tm4_hyd = col2pos.get(COL_TM4_HYD)
        p_tm4_ser = col2pos.get(COL_TM4_SER)
        p_dktgt_d = col2pos.get(COL_DKTGT_ASP)
        p_gdg_d1 = col2pos.get(COL_GDGXND_D1)
        p_gdg_d2 = col2pos.get(COL_GDGXND_D2)
        p_tm6_n = col2pos.get(COL_TM6_ASN)

        d_aa = seq[p_dktgt_d - 1] if p_dktgt_d else "-"
        e_aa = seq[p_dget_e - 1] if p_dget_e else "-"
        tm1_dyad = (
            f"{seq[p_tm1_1 - 1]}{seq[p_tm1_2 - 1]}"
            if (p_tm1_1 and p_tm1_2 and p_tm1_2 == p_tm1_1 + 1)
            else "-"
        )

        records.append(
            {
                "accession": acc,
                "gene": gene,
                "organism": org,
                "in_swissprot": acc in sp_entries,
                "in_panther_tree": True,
                "ptn_id": ptn,
                "subfamily": sf,
                "clade": classify_clade(sf),
                "length": len(seq),
                "architecture": classify_architecture(len(seq), True, p_dktgt_d, d_aa, p_dget_e, e_aa),
                "tm1_dyad": tm1_dyad,
                "tm1_dyad_coords": f"{res_at(seq, p_tm1_1)}/{res_at(seq, p_tm1_2)}",
                "dget_glu": res_at(seq, p_dget_e),
                "dget_motif_ungapped": ungapped_window(seq, (p_dget_e - 2) if p_dget_e else None, 4),
                "tm4_exo_pair": f"{res_at(seq, p_tm4_exo)}/{res_at(seq, p_tm4_exo2)}",
                "tm4_gate_hyd": res_at(seq, p_tm4_hyd),
                "tm4_gate_ser": res_at(seq, p_tm4_ser),
                "tm4_pisl_ungapped": ungapped_window(seq, p_tm4_pro, 4),
                "dktgt_asp": res_at(seq, p_dktgt_d),
                "dktgt_motif_ungapped": ungapped_window(seq, p_dktgt_d, 7),
                "gdgxnd_asps": f"{res_at(seq, p_gdg_d1)}/{res_at(seq, p_gdg_d2)}",
                "gdgxnd_motif_ungapped": ungapped_window(seq, (p_gdg_d1 - 1) if p_gdg_d1 else None, 6),
                "tm6_sensor": res_at(seq, p_tm6_n),
                "tm6_window_ungapped": ungapped_window(seq, (p_tm6_n - 2) if p_tm6_n else None, 7),
                "ctail_autoinhibitory_motif": find_ctail_motif(seq),
                "n_domain_caspase_dxxdg": find_caspase_n_domain_sites(seq, p_dktgt_d),
            }
        )

    # Append reviewed Swiss-Prot members of PTHR24092 that are absent from the PANTHER 19.0 tree
    seq_cache_dir = REPO_ROOT / ".cache" / "uniprot_seq"
    for acc, sp_row in sorted(sp_entries.items()):
        if acc in seen_accs:
            continue
        cached_seq_path = seq_cache_dir / f"{acc}.seq"
        cached_seq = cached_seq_path.read_text().strip() if cached_seq_path.exists() else ""
        length = len(cached_seq) if cached_seq else int(sp_row["length"])
        sf = sp_row["subfamily"]
        dktgt_hit = "-"
        if cached_seq:
            m_dk = re.search(r"DKTGTLT", cached_seq)
            if m_dk:
                dktgt_hit = f"{m_dk.start() + 1}-DKTGTLT-{m_dk.end()}"
        records.append(
            {
                "accession": acc,
                "gene": sp_row["gene"],
                "organism": sp_row["source_tax_name"],
                "in_swissprot": True,
                "in_panther_tree": False,
                "ptn_id": "-",
                "subfamily": sf or "-",
                "clade": classify_clade(sf),
                "length": length,
                "architecture": classify_architecture(length, False, None, "-", None, "-"),
                "tm1_dyad": "-",
                "tm1_dyad_coords": "-",
                "dget_glu": "-",
                "dget_motif_ungapped": "-",
                "tm4_exo_pair": "-",
                "tm4_gate_hyd": "-",
                "tm4_gate_ser": "-",
                "tm4_pisl_ungapped": "-",
                "dktgt_asp": dktgt_hit.split("-")[0].replace(dktgt_hit.split("-")[0], f"D{dktgt_hit.split('-')[0]}")
                if dktgt_hit != "-"
                else "-",
                "dktgt_motif_ungapped": dktgt_hit,
                "gdgxnd_asps": "-",
                "gdgxnd_motif_ungapped": "-",
                "tm6_sensor": "-",
                "tm6_window_ungapped": "-",
                "ctail_autoinhibitory_motif": find_ctail_motif(cached_seq) if cached_seq else "-",
                "n_domain_caspase_dxxdg": "-",
            }
        )

    records.sort(key=lambda r: (not bool(r["in_swissprot"]), str(r["subfamily"]), str(r["accession"])))

    out_tsv = HERE / "survey.tsv"
    fieldnames = list(records[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    tree_recs = [r for r in records if r["in_panther_tree"]]
    arch_counts = Counter(str(r["architecture"]) for r in records)
    print(f"Wrote {len(records)} rows ({len(tree_recs)} tree leaves + {len(records) - len(tree_recs)} non-tree Swiss-Prot) to {out_tsv}")
    print("Architecture breakdown:", dict(arch_counts))

    print("\n=== Target 6 Batch 54 Genes + Key Reference Paralogs ===")
    highlight = [
        "Q9NTI2", "O43520", "O75110", "O94823", "Q8NB49", "P39524",
        "Q9Y2Q0", "C7EXK4", "A3FIN4", "P40527", "O43861", "O60312",
        "Q9P241", "P98196", "Q9Y2G3", "P32660", "Q12675", "Q8IHY1", "Q60379",
    ]
    rec_by_acc = {str(r["accession"]): r for r in records}
    for acc in highlight:
        r = rec_by_acc.get(acc)
        if not r:
            continue
        extra = ""
        if acc in uniprot_checks:
            u = uniprot_checks[acc]
            extra = f" | SV={u['sequence_version']} TM={u['tm_count']}"
        print(
            f"  {acc:8s} {str(r['gene']):8s} {str(r['subfamily']):15s} len={int(r['length']):4d} "
            f"TM1={r['tm1_dyad']}({r['tm1_dyad_coords']}) DGET={r['dget_motif_ungapped']} "
            f"TM4={r['tm4_exo_pair']}+{r['tm4_pisl_ungapped']} DKTGT={r['dktgt_motif_ungapped']} "
            f"GDGxND={r['gdgxnd_motif_ungapped']} TM6={r['tm6_sensor']} "
            f"Ctail={r['ctail_autoinhibitory_motif']} Casp={r['n_domain_caspase_dxxdg']}{extra}"
        )

    print("\n=== Clade Conservation Summary (Intact Tree Leaves) ===")
    intact = [r for r in tree_recs if str(r["architecture"]).startswith("INTACT")]
    by_clade: dict[str, list[dict[str, object]]] = {}
    for r in intact:
        by_clade.setdefault(str(r["clade"]), []).append(r)
    for clade, rows in sorted(by_clade.items()):
        tm1_top = Counter(str(r["tm1_dyad"]) for r in rows).most_common(3)
        tm4_top = Counter(str(r["tm4_exo_pair"]).split("/")[0][0] for r in rows if str(r["tm4_exo_pair"]) != "-/-").most_common(3)
        tm6_top = Counter(str(r["tm6_sensor"])[0] for r in rows if str(r["tm6_sensor"]) != "-").most_common(3)
        ctail_n = sum(1 for r in rows if r["ctail_autoinhibitory_motif"] != "-")
        print(f"  {clade:34s} n={len(rows):3d} | TM1={tm1_top} | TM4_329={tm4_top} | TM6_860={tm6_top} | Ctail_[GA][YF]AFS={ctail_n}/{len(rows)}")


if __name__ == "__main__":
    main()
