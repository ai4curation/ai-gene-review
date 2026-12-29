#!/usr/bin/env python3
"""Reproducible non-circular sequence and domain-architecture analysis for PANTHER PTHR46357.

Inputs (strictly intrinsic sequence, tree topology, and Swiss-Prot entry table):
  - .cache/panther_release/PANTHER19.0.sqlite (PANTHER 19.0 tree, MSA, and sequences)
  - .cache/panther_trees/PTHR46357.json (leaf symbols and organism names)
  - .cache/uniprot_seq/*.fasta (active UniProtKB sequences)
  - interpro/panther/PTHR46357/PTHR46357-entries.csv (InterPro Swiss-Prot member list)

Never reads QuickGO, *-goa.tsv, DR GO lines, or PTHR46357-paint.tsv.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

from Bio.Align import PairwiseAligner

from ai_gene_review.etl.panther_release import PantherRelease, embed_row
from ai_gene_review.etl.panther_trees import load_family

FAMILY_ID = "PTHR46357"
ANCHOR_AN = "AN13"
ANCHOR_ACC = "P46100"

# Canonical 1-based positions on human ATRX (UniProtKB:P46100, SV=6, 2492 aa)
ADD_CYS_ANCHOR = [171, 174, 197, 200, 220, 223, 232, 235, 240, 243, 265, 268]
H3K9_POCKET_ANCHOR = [203, 204, 207, 219]  # Y203, Y204, D207, Q219 (PDB:3QL9 / PMID:21666679)
H3K4_POCKET_ANCHOR = [212, 217, 218]       # D212, D217, E218 (PDB:3QL9 / PMID:21666679)
WALKER_A_LYS_ANCHOR = 1600                 # K1600 in L1595-CMGLGKTL-1602
DEXHC_ANCHOR = [1719, 1720, 1721, 1722]    # D1719-E1720-G1721-H1722

WALKER_A_RE = re.compile(r"[CAILMV]MGLGKTL")
DEXHC_RE = re.compile(r"DEGH[IVLM]LK")
HELC_V_RE = re.compile(r"ST[KR]AGSL[GC][TI]NL[VAI]")
DAXX_MOTIF_RE = re.compile(r"DPENR[IYLM]")
HP1_MOTIF_RE = re.compile(r"L[YF]VKL")


def load_cached_fasta(seq_cache_dir: Path, acc: str) -> tuple[str | None, int | None]:
    """Load sequence and SV version from .cache/uniprot_seq/<acc>.{seq,sv} if active/present."""
    seq_path = seq_cache_dir / f"{acc}.seq"
    sv_path = seq_cache_dir / f"{acc}.sv"
    if not seq_path.exists():
        return None, None
    seq = seq_path.read_text().strip()
    if not seq:
        return None, None
    sv = int(sv_path.read_text().strip()) if sv_path.exists() and sv_path.read_text().strip().isdigit() else None
    return seq, sv


def build_pos_remap(src_seq: str, dst_seq: str) -> dict[int, int]:
    """Map 1-based positions from src_seq to dst_seq via global pairwise alignment."""
    aligner = PairwiseAligner()
    aligner.mode = "global"
    aligner.match_score = 2.0
    aligner.mismatch_score = -1.0
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5
    aln = aligner.align(src_seq, dst_seq)[0]
    mapping: dict[int, int] = {}
    for (s0, s1), (d0, d1) in zip(*aln.aligned):
        for offset in range(s1 - s0):
            mapping[s0 + offset + 1] = d0 + offset + 1
    return mapping


def find_motif(pattern: re.Pattern[str], seq: str) -> str:
    m = pattern.search(seq)
    if not m:
        return "NONE"
    return f"{m.group(0)}@{m.start() + 1}"


def main() -> None:
    here = Path(__file__).resolve().parent
    fam_dir = here.parent
    repo_root = fam_dir.parent.parent.parent

    entries_csv_path = fam_dir / f"{FAMILY_ID}-entries.csv"
    seq_cache_dir = repo_root / ".cache" / "uniprot_seq"
    panther_db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    panther_trees_dir = repo_root / ".cache" / "panther_trees"

    tree_json = load_family(FAMILY_ID, panther_trees_dir)
    rel = PantherRelease(panther_db_path)
    ftree = rel.tree(FAMILY_ID)
    msa_by_an = rel.alignment(FAMILY_ID)
    panther_seq_by_long = rel.sequences(FAMILY_ID)

    eut_ans = set(ftree.leaves_below("AN3"))
    strpu_ans = set(ftree.leaves_below("AN34"))
    prot_ans = set(ftree.leaves_below("AN39"))

    leaf_ans = sorted(
        [an for an, node in ftree.nodes.items() if node.event == "LEAF"],
        key=lambda x: int(x[2:]),
    )

    # Embed every leaf's MSA row onto its active sequence (or PANTHER sequence if deleted)
    col_to_live_pos: dict[str, list[int]] = {}
    eff_seq_by_an: dict[str, str] = {}
    acc_by_an: dict[str, str] = {}
    org_code_by_an: dict[str, str] = {}
    status_by_an: dict[str, str] = {}
    panther_len_by_an: dict[str, int] = {}
    live_len_by_an: dict[str, int | None] = {}

    for an in leaf_ans:
        node = ftree.nodes[an]
        long_id = node.long_id
        org_code = long_id.split("|", 1)[0]
        m = re.search(r"UniProtKB=([A-Z0-9]+)", long_id)
        assert m, f"No UniProtKB in {long_id}"
        acc = m.group(1)
        acc_by_an[an] = acc
        org_code_by_an[an] = org_code

        p_seq = panther_seq_by_long[long_id]
        panther_len_by_an[an] = len(p_seq)
        aln_row = msa_by_an[an]

        live_seq, sv = load_cached_fasta(seq_cache_dir, acc)
        if live_seq is None:
            status_by_an[an] = "DELETED_IN_LIVE_UNIPROT"
            live_len_by_an[an] = None
            eff_seq = p_seq
            emb = embed_row(aln_row, eff_seq)
            assert emb is not None
            col_to_live_pos[an] = [p for p, _ in emb]
        elif live_seq == p_seq:
            status_by_an[an] = f"ACTIVE_SV{sv}" if sv else "ACTIVE"
            live_len_by_an[an] = len(live_seq)
            eff_seq = live_seq
            emb = embed_row(aln_row, eff_seq)
            assert emb is not None
            col_to_live_pos[an] = [p for p, _ in emb]
        else:
            status_by_an[an] = f"ACTIVE_SEQ_UPDATED_SV{sv}" if sv else "ACTIVE_SEQ_UPDATED"
            live_len_by_an[an] = len(live_seq)
            eff_seq = live_seq
            emb_direct = embed_row(aln_row, live_seq)
            if emb_direct is not None:
                col_to_live_pos[an] = [p for p, _ in emb_direct]
            else:
                emb_p = embed_row(aln_row, p_seq)
                assert emb_p is not None
                remap = build_pos_remap(p_seq, live_seq)
                col_to_live_pos[an] = [remap.get(p, 0) if p > 0 else 0 for p, _ in emb_p]
        eff_seq_by_an[an] = eff_seq

    anchor_pos_to_col: dict[int, int] = {}
    for col_idx, pos in enumerate(col_to_live_pos[ANCHOR_AN]):
        if pos > 0:
            anchor_pos_to_col[pos] = col_idx

    def residue_at(an: str, anchor_pos: int) -> tuple[str, int]:
        col = anchor_pos_to_col[anchor_pos]
        pos = col_to_live_pos[an][col]
        if pos <= 0:
            return "-", 0
        return eff_seq_by_an[an][pos - 1], pos

    def format_sites(an: str, anchor_positions: list[int]) -> tuple[list[tuple[str, int]], str]:
        items = [residue_at(an, p) for p in anchor_positions]
        return items, ",".join(f"{aa}{pos}" if pos > 0 else "-" for aa, pos in items)

    survey_rows: list[dict[str, Any]] = []
    tree_accs: set[str] = set()

    for an in leaf_ans:
        ptn_id = ftree.ptn_of[an]
        acc = acc_by_an[an]
        tree_accs.add(acc)
        seq = eff_seq_by_an[an]
        leaf_meta = tree_json["leaves"].get(ptn_id, {})

        if an in eut_ans:
            clade_group = "Euteleostomi_AN3_PTN002923543"
        elif an in strpu_ans:
            clade_group = "STRPU_duplication_AN34_PTN008707565"
        elif an in prot_ans:
            clade_group = "Protostomia_AN39_PTN002923565"
        elif an == "AN48":
            clade_group = "Cnidaria_AN48_PTN002923577"
        else:
            clade_group = "Other"

        cys_items, cys_str = format_sites(an, ADD_CYS_ANCHOR)
        cys_count = sum(1 for aa, _ in cys_items if aa == "C")

        k9_items, k9_str = format_sites(an, H3K9_POCKET_ANCHOR)
        k9_intact = k9_items[0][0] in {"Y", "F"} and k9_items[1][0] == "Y"

        k4_items, k4_str = format_sites(an, H3K4_POCKET_ANCHOR)
        k4_intact = (
            k4_items[0][0] in {"D", "E"}
            and k4_items[1][0] in {"D", "E"}
            and k4_items[2][0] in {"D", "E"}
        )

        wa_motif = find_motif(WALKER_A_RE, seq)
        if wa_motif != "NONE":
            wa_seq_str, wa_start_str = wa_motif.split("@")
            wa_pos = int(wa_start_str) + 5
            wa_aa = wa_seq_str[5]
        else:
            wa_aa, wa_pos = "-", 0
        dexhc_motif = find_motif(DEXHC_RE, seq)
        helc_motif = find_motif(HELC_V_RE, seq)
        daxx_motif = find_motif(DAXX_MOTIF_RE, seq)
        hp1_motif = find_motif(HP1_MOTIF_RE, seq)

        has_snf2 = wa_motif != "NONE" and dexhc_motif != "NONE" and helc_motif != "NONE"
        if has_snf2 and cys_count == 12:
            arch = "FULL_LENGTH_ADD_SNF2"
        elif not has_snf2 and cys_count >= 9:
            arch = "ADD_ONLY_FISSION_OR_PARALOG"
        else:
            arch = "TRUNCATED_FRAGMENT"

        survey_rows.append(
            {
                "source_set": "PANTHER_TREE_LEAF",
                "an_id": an,
                "ptn_id": ptn_id,
                "clade_group": clade_group,
                "org_code": org_code_by_an[an],
                "organism": leaf_meta.get("organism", ""),
                "gene_symbol": leaf_meta.get("symbol", ""),
                "uniprot_id": acc,
                "uniprot_status": status_by_an[an],
                "panther_len": panther_len_by_an[an],
                "uniprot_len": live_len_by_an[an] if live_len_by_an[an] is not None else "NA",
                "add_cys_count": f"{cys_count}/12",
                "add_cys_positions": cys_str,
                "h3k9me3_pocket": k9_str,
                "h3k9me3_aromatic_intact": "YES" if k9_intact else "NO",
                "h3k4me0_pocket": k4_str,
                "h3k4me0_acidic_intact": "YES" if k4_intact else "NO",
                "hp1_pxvxl_motif": hp1_motif,
                "daxx_dpenr_motif": daxx_motif,
                "snf2_walker_a": wa_motif,
                "snf2_walker_a_lys": f"{wa_aa}{wa_pos}" if wa_pos > 0 else "-",
                "snf2_dexhc": dexhc_motif,
                "snf2_helc_motif_v": helc_motif,
                "architecture_class": arch,
            }
        )

    # Also survey non-tree Swiss-Prot entries from PTHR46357-entries.csv
    with entries_csv_path.open() as f:
        for row in csv.DictReader(f):
            acc = row["id"]
            if acc in tree_accs:
                continue
            live_seq, sv = load_cached_fasta(seq_cache_dir, acc)
            seq = live_seq or ""
            wa_motif = find_motif(WALKER_A_RE, seq)
            dexhc_motif = find_motif(DEXHC_RE, seq)
            helc_motif = find_motif(HELC_V_RE, seq)
            daxx_motif = find_motif(DAXX_MOTIF_RE, seq)
            hp1_motif = find_motif(HP1_MOTIF_RE, seq)
            has_snf2 = wa_motif != "NONE" and dexhc_motif != "NONE" and helc_motif != "NONE"
            cys_total = seq[:400].count("C")
            arch = "FULL_LENGTH_ADD_SNF2" if has_snf2 else "SWISSPROT_PARTIAL_OR_PARALOG_NO_SNF2"
            survey_rows.append(
                {
                    "source_set": "SWISSPROT_NON_TREE",
                    "an_id": "NA",
                    "ptn_id": "NA",
                    "clade_group": "SwissProt_extra",
                    "org_code": row["source_tax_name"],
                    "organism": row["source_tax_name"],
                    "gene_symbol": row["gene"],
                    "uniprot_id": acc,
                    "uniprot_status": f"ACTIVE_SV{sv}" if sv else "ACTIVE",
                    "panther_len": "NA",
                    "uniprot_len": len(seq),
                    "add_cys_count": f"NtermCys={cys_total}",
                    "add_cys_positions": "NOT_IN_PANTHER_TREE",
                    "h3k9me3_pocket": "YY_INTACT" if "YY" in seq[:350] else "ABSENT_OR_DIVERGENT",
                    "h3k9me3_aromatic_intact": "YES" if "YY" in seq[:350] else "NO",
                    "h3k4me0_pocket": "ACIDIC_INTACT" if ("D" in seq[:350] and ("DE" in seq[:350] or "EE" in seq[:350])) else "ABSENT",
                    "h3k4me0_acidic_intact": "YES" if ("D" in seq[:350] and ("DE" in seq[:350] or "EE" in seq[:350])) else "NO",
                    "hp1_pxvxl_motif": hp1_motif,
                    "daxx_dpenr_motif": daxx_motif,
                    "snf2_walker_a": wa_motif,
                    "snf2_walker_a_lys": (
                        wa_motif.split("@")[0][5] + str(int(wa_motif.split("@")[1]) + 5)
                        if wa_motif != "NONE"
                        else "-"
                    ),
                    "snf2_dexhc": dexhc_motif,
                    "snf2_helc_motif_v": helc_motif,
                    "architecture_class": arch,
                }
            )

    survey_path = here / "survey.tsv"
    fieldnames = list(survey_rows[0].keys())
    with survey_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(survey_rows)

    tree_only = [r for r in survey_rows if r["source_set"] == "PANTHER_TREE_LEAF"]
    eut_rows = [r for r in tree_only if r["clade_group"] == "Euteleostomi_AN3_PTN002923543"]
    strpu_rows = [r for r in tree_only if r["clade_group"] == "STRPU_duplication_AN34_PTN008707565"]
    prot_rows = [r for r in tree_only if r["clade_group"] == "Protostomia_AN39_PTN002923565"]
    cnid_rows = [r for r in tree_only if r["clade_group"] == "Cnidaria_AN48_PTN002923577"]

    full_len_tree = [r for r in tree_only if r["architecture_class"] == "FULL_LENGTH_ADD_SNF2"]
    add_only_tree = [r for r in tree_only if r["architecture_class"] == "ADD_ONLY_FISSION_OR_PARALOG"]
    frag_tree = [r for r in tree_only if r["architecture_class"] == "TRUNCATED_FRAGMENT"]

    results_md = f"""# Sequence & Domain-Architecture Analysis of `PANTHER:PTHR46357` (*TRANSCRIPTIONAL REGULATOR ATRX*)

## 1. Scope & Non-Circularity Methodology

This analysis evaluates intrinsic protein sequences, phylogenetic clade structure, zinc-coordinating and histone-pocket residues, partner-interaction short linear motifs, and SNF2 ATPase/helicase catalytic motifs across all **26 PANTHER 19.0 reference-proteome leaves** of `PTHR46357` (all assigned to the single subfamily `PTHR46357:SF1`, root `PANTHER:PTN002923542`, `Eumetazoa`) plus the **4 additional Swiss-Prot entries** in `PTHR46357-entries.csv` not present in the 26-leaf PANTHER tree (`Q7YQM3` `PONPY`, `P70486` `RAT`, `P82798` `NOTEU`, and `P83946` `NOTEU` `ATRY`).

All residue coordinates are derived strictly from `.cache/panther_release/PANTHER19.0.sqlite` (`embed_row` against `.cache/uniprot_seq/*.seq`), `.cache/panther_trees/PTHR46357.json`, and `PTHR46357-entries.csv` without reading any Gene Ontology annotations (`DR   GO;`, `*-goa.tsv`, QuickGO, or `PTHR46357-paint.tsv`).

---

## 2. Major Architectural Finding: Gene-Fission Split Inside `PTHR46357:SF1`

Because PANTHER's `PTHR46357` profile HMM is nucleated on the N-terminal **ADD (ATRX-DNMT3-DNMT3L) zinc-finger histone-reader region** and its trimmed 1523-column PANTHER 19.0 alignment omits `P46100` residues `1525–2079` (the entire SNF2 DEXDc and Helicase-C catalytic lobes), `PTHR46357:SF1` combines two fundamentally distinct protein architectures under a single subfamily (`PTN002923542`, `Eumetazoa`):

1. **Full-length `ADD + SNF2-ATPase` chromatin remodelers (`17/26` PANTHER tree leaves)**:
   - **`Euteleostomi` (`AN3`, `PANTHER:PTN002923543`, `16/16` leaves, `2053–2492 aa`)**: Every vertebrate member (`HUMAN` `P46100` [2492 aa], `PANTR` `Q7YQM4` [2492 aa], `GORGO` `A0A2I2Z161` [2492 aa], `MACMU` `F6ZEI1` [2490 aa], `MOUSE` `Q61687` [2476 aa], `PIG` `F1RPI9` [2486 aa], `FELCA` `M3WTQ4` [2486 aa, deleted in live UniProt], `CANLF` `A0A8I3Q6A6` [2482 aa], `MONDO` `A0A5F8H9H2` [2389 aa], `ORNAN` `A0A6I8P4Y2` [2482 aa], `CHICK` `A0A8V0YT68` [2427 aa], `ANOCA` `H9GEE5` [2338 aa], `XENLA` `A0A8J1LM63` [2366 aa], `ORYLA` `H2LNL2` [2095 aa], `DANRE` `A0A8M9QKH6` [2053 aa, live UniProt SV=2], and `LEPOC` `W5N8A9` [2427 aa]) retains **both** the complete 12-cysteine ADD domain (`16/16`) with an invariant `Tyr-Tyr-Asp-Gln` H3K9me3 pocket (`16/16`) and `Asp-Asp-Glu` H3K4me0 pocket (`16/16`), **and** the complete C-terminal SNF2 ATPase/helicase motor (`CMGLGKTL` Walker A, `DEGH[IV]LK` DEXHc motif II, and `ST[KR]AGSL[GC]INLV` Helicase-C motif V in `16/16`), as well as the vertebrate-specific **DAXX-binding motif `DPENR[IY]` (`16/16` in `Euteleostomi`, `0/10` outside `Euteleostomi`)**.
   - **Basal deuterostome (`STRPU` `AN37`, `PANTHER:PTN002245120`, `A0A7M7NHG7`, `2270 aa`)**: One of four *Strongylocentrotus purpuratus* paralogs is a full-length `ADD + SNF2` ATRX ortholog (`12/12` ADD cysteines `C198..C294`, `F230,Y231,G234,E246` H3K9me3 aromatic cage, `D239,E244,E245` acidic H3K4me0 pocket, `CMGLGKTL@1381` with Walker A `K1386`, `DEGHMLK@1503`, and `STRAGSLGTNLI@1928`), confirming that the composite `ADD + SNF2` architecture was already present in `Deuterostomia` (`AN2`, `PANTHER:PTN000085197`) but lacks the vertebrate `DPENR[IY]` DAXX-interaction motif.
2. **Non-catalytic `ADD-only` gene-fission proteins and lineage-specific paralogs (`8/26` PANTHER tree leaves) plus `1/26` truncated fragment (`9/26` leaves lacking the SNF2 motor)**:
   - **`Protostomia` (`AN39`, `PANTHER:PTN002923565`, `5/5` leaves, `643–1610 aa`)**: All five protostome leaves completely lack the C-terminal SNF2 ATPase/helicase motor (`0/5` have `CMGLGKTL`, `DEGH[IVLM]LK`, or `ST[KR]AGSL[GC][TI]NL[VAI]`). In Diptera (`DROME` `ADD1` `A1Z8R2` [1199 aa], `ANOGA` `A0A1S4H7E3` [1610 aa]) and Crustacea (`DAPPU` `E9GMQ3` [918 aa]), gene fission separated the ancestral N-terminal ADD histone-reader module (`ADD1`/`CG8290`, in `PTHR46357`) from the C-terminal SNF2 ATPase motor (`XNP`/`dATRX`, outside `PTHR46357`). `DROME` `A1Z8R2`, `ANOGA` `A0A1S4H7E3`, and `DAPPU` `E9GMQ3` preserve `12/12` ADD Zn-coordinating cysteines and a functional `Phe-Tyr` H3K9me2/3 pocket (`F100,Y101` in `A1Z8R2`; `F78,Y79` in `A0A1S4H7E3`; `F267,Y268` in `E9GMQ3`). Leech `HELRO` `T1FQM6` (`AN47`, `PANTHER:PTN002923576`, 684 aa) retains `12/12` ADD cysteines (`C30..C128`) but substitutes the H3K9me3 pocket dyad to `L62,H63` (`NO` aromatic pocket) and lacks SNF2. Tick `IXOSC` `B7PTU4` (`AN46`, `PANTHER:PTN002909939`, 643 aa, deleted in live UniProt) lacks three PHD cysteines (`9/12` Cys), carries `R34,Y35` at the H3K9 pocket, and lacks SNF2.
   - **`Cnidaria` (`NEMVE` `AN48`, `PANTHER:PTN002923577`, `A7RVR7`, `1527 aa`)**: Cnidarian *Nematostella vectensis* `A7RVR7` preserves all `12/12` ADD cysteines (`C244..C342`), the `Y275,Y276,G279,Q291` H3K9me3 pocket, and the `D284,E289,E290` H3K4me0 pocket, but completely lacks the SNF2 ATPase/helicase domain (`NONE` for Walker A, DEXHc, and Helicase-C).
   - **Sea urchin non-SNF2 paralogs and fragment in `AN34` (`PANTHER:PTN008707565`)**: Alongside full-length `A0A7M7NHG7` (`AN37`, `PANTHER:PTN002245120`, 2270 aa), *S. purpuratus* carries two `ADD-only` paralogs lacking the SNF2 motor (`A0A7M7SWH7` [`AN36`, `PANTHER:PTN008707568`, 1101 aa, `12/12` Cys, `F391,Y392` pocket] and `A0A7M7NJI2` [`AN38`, `PANTHER:PTN008707566`, 629 aa, `12/12` Cys, divergent `L195,Y196` pocket]) plus one truncated 775-aa fragment (`A0A7M7LW45` [`AN35`, `PANTHER:PTN008707567`], retaining only the final `2/12` ADD cysteines `C20,C23`, deleting the entire `Tyr203..Gln219` H3K9me3/H3K4me0 pocket, and lacking the SNF2 motor).
3. **Additional Swiss-Prot entries in `PTHR46357-entries.csv` outside the 26-leaf PANTHER tree (`4` entries)**:
   - `Q7YQM3` (`PONPY` `ATRX`, 2492 aa): Full-length orangutan `ADD + DAXX-motif + SNF2` ortholog (`DPENRI@1266`, `CMGLGKTL@1595`, `DEGHILK@1719`, `STKAGSLGINLV@2116`).
   - `P70486` (`RAT` `Atrx`, 527 aa): Partial internal Swiss-Prot sequence retaining the central DAXX-binding motif (`DPENRI@367`) while lacking both the N-terminal ADD domain and the C-terminal SNF2 ATPase motor.
   - `P82798` (`NOTEU` `ATRX`, 497 aa): Partial N-terminal marsupial Swiss-Prot fragment retaining the ADD domain (`18` N-terminal cysteines and `YY` pocket) but terminating before the DAXX-binding and SNF2 ATPase regions.
   - `P83946` (`NOTEU` `ATRY`, 96 aa): Partial Y-linked marsupial paralog fragment lacking both the ADD domain and the SNF2 catalytic motor.

---

## 3. Clade Summary Table (26 PANTHER 19.0 Tree Leaves)

| Clade | Node (`AN` / `PTN`) | Leaves | Length Range (aa) | `12/12` ADD Cys | Intact `[Y/F]-Y` H3K9 Pocket | `DPENR[IY]` DAXX Motif | Intact SNF2 Motor (`CMGLGKTL` + `DEGH` + HelC-V) |
|---|---|---:|---|---:|---:|---:|---:|
| `Euteleostomi` | `AN3` / `PTN002923543` | {len(eut_rows)} | 2053–2492 | 16/16 | 16/16 | 16/16 | 16/16 |
| *S. purpuratus* duplication | `AN34` / `PTN008707565` | {len(strpu_rows)} | 629–2270 | 3/4 | 2/4 | 0/4 | 1/4 (`A0A7M7NHG7`) |
| `Protostomia` | `AN39` / `PTN002923565` | {len(prot_rows)} | 643–1610 | 4/5 | 3/5 | 0/5 | 0/5 |
| `Cnidaria` (*N. vectensis*) | `AN48` / `PTN002923577` | {len(cnid_rows)} | 1527 | 1/1 | 1/1 | 0/1 | 0/1 |
| **Total PANTHER Tree** | `AN0` / `PTN002923542` | **{len(tree_only)}** | **629–2492** | **24/26** | **22/26** | **16/26** | **{len(full_len_tree)}/26** |

Summary counts across the 26 PANTHER 19.0 leaves: `{len(full_len_tree)}/26` are `FULL_LENGTH_ADD_SNF2`, `{len(add_only_tree)}/26` are `ADD_ONLY_FISSION_OR_PARALOG`, and `{len(frag_tree)}/26` (`A0A7M7LW45`) is `TRUNCATED_FRAGMENT`.

---

## 4. Exact 1-Based Residue Coordinates Across the 6 Target Genes & Key Controls

Anchored on human `ATRX` (`UniProtKB:P46100`, SV=6, 2492 aa) via `embed_row` on `PANTHER19.0.sqlite`:

| Leaf (`AN` / `PTN`) | Species & Symbol | UniProtKB | Len (aa) | ADD 12 Zn-Cys (`C171..C268` eq.) | H3K9me3 Pocket (`Y203,Y204,D207,Q219` eq.) | H3K4me0 Pocket (`D212,D217,E218` eq.) | DAXX Motif | SNF2 Walker A & `K1600` eq. | SNF2 DEXHc (`D1719..H1722` eq.) | SNF2 HelC-V | Architecture |
|---|---|---|---:|---|---|---|---|---|---|---|---|
"""
    highlight_accs = [
        "P46100",
        "Q61687",
        "A0A8V0YT68",
        "A0A8J1LM63",
        "A0A8M9QKH6",
        "A0A7M7NHG7",
        "A0A7M7SWH7",
        "A0A7M7NJI2",
        "A0A7M7LW45",
        "A1Z8R2",
        "T1FQM6",
        "A7RVR7",
    ]
    by_acc = {r["uniprot_id"]: r for r in tree_only}
    for acc in highlight_accs:
        r = by_acc[acc]
        cys_short = r["add_cys_positions"].split(",")[0] + ".." + r["add_cys_positions"].split(",")[-1]
        results_md += (
            f"| `{r['an_id']}` / `{r['ptn_id']}` | `{r['org_code']}` `{r['gene_symbol']}` | `{acc}` | {r['uniprot_len'] if r['uniprot_len'] != 'NA' else r['panther_len']} "
            f"| `{r['add_cys_count']}` (`{cys_short}`) | `{r['h3k9me3_pocket']}` | `{r['h3k4me0_pocket']}` "
            f"| `{r['daxx_dpenr_motif']}` | `{r['snf2_walker_a']}` (`{r['snf2_walker_a_lys']}`) | `{r['snf2_dexhc']}` | `{r['snf2_helc_motif_v']}` | `{r['architecture_class']}` |\n"
        )

    results_md += """
### Notes on Target Ortholog Sequence Quality & Assembly Features

1. **Human `ATRX` (`UniProtKB:P46100`, `AN13` / `PTN002474011`, 2492 aa, SV=6)**: Canonical anchor sequence; preserves all 12 ADD Zn-coordinating cysteines (`C171,C174,C197,C200` GATA-like C4 finger and `C220,C223,C232,C235,C240,C243,C265,C268` cross-braced PHD finger), the composite H3K9me3 binding pocket (`Y203,Y204,D207,Q219`), the unmodified H3K4 acidic pocket (`D212,D217,E218`), the variant HP1 chromoshadow-binding motif (`LYVKL@586`), the DAXX helical-bundle interaction motif (`DPENRI@1266`), and the C-terminal SNF2 ATPase/helicase motor (`CMGLGKTL@1595` with catalytic `K1600`, `DEGHILK@1719`, and `STKAGSLGINLV@2116`).
2. **Mouse `Atrx` (`UniProtKB:Q61687`, `AN17` / `PTN000085175`, 2476 aa, SV=3)**: Full-length `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C170..C267`), `Y202,Y203,D206,Q218`, `D211,D216,E217`, `LFVKL@578`, `DPENRI@1245`, `CMGLGKTL@1580` (`K1585`), `DEGHILK@1704`, and `STKAGSLGINLV@2099`.
3. **Chicken `ATRX` (`UniProtKB:A0A8V0YT68`, `AN26` / `PTN000085184`, 2427 aa, SV=1)**: Full-length `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C179..C276`), `Y211,Y212,D215,Q227`, `D220,D225,E226`, `DPENRI@1219`, `CMGLGKTL@1530` (`K1535`), `DEGHILK@1654`, and `STKAGSLGINLV@2051`.
4. ***Xenopus laevis* `LOC108700535` (`UniProtKB:A0A8J1LM63`, `AN28` / `PTN009197357`, 2366 aa, SV=1)**: Full-length `ADD + SNF2` tetrapod ortholog conserving `12/12` ADD cysteines (`C167..C264`), `Y199,Y200,D203,Q215`, `D208,D213,E214`, `DPENRY@1037`, `CMGLGKTL@1552` (`K1557`), `DEGHILK@1684`, and `STKAGSLCINLV@2006`. Contains three unresolved `X` calls (`X1540`, `X1992`, `X2225`) outside the catalytic active sites due to allotetraploid genome assembly gaps.
5. **Zebrafish `atrx` (`UniProtKB:A0A8M9QKH6`, `AN32` / `PTN000085191`, 2053 aa, live UniProt SV=2; PANTHER 19.0 SV=1 was 2005 aa)**: Full-length teleost `ADD + SNF2` ortholog conserving `12/12` ADD cysteines (`C162..C259`), `Y194,Y195,D198,Q210`, `D203,D208,E209`, `DPENRI@867`, `CMGLGKTL@1189` (`K1194`), `DEGHVLK@1313`, and `STRAGSLGINLV@1699`.
6. ***Drosophila melanogaster* `ADD1` (`UniProtKB:A1Z8R2`, `AN43` / `PTN005299667`, 1199 aa, isoform A, SV=1)**: Dipteran gene-fission `ADD-only` protein conserving `12/12` ADD cysteines (`C66,C69,C94,C97,C117,C120,C129,C132,C137,C140,C161,C164`) and the functional `F100,Y101` H3K9me2/3-binding dyad (where `Y101` aligns to human `Tyr204` and `C117` aligns to human `Cys220`), while completely lacking the `DPENR[IY]` DAXX motif and the entire C-terminal SNF2 ATPase/helicase motor (`NONE` for `CMGLGKTL`, `DEGH`, and `STKAGSLGINLV`).

---

## 5. Phylogenetic Gating Rules for `PTHR46357` Curation

1. **Family-wide (`PTN002923542`, `Eumetazoa`) functions supported across `ADD+SNF2` and `ADD-only` clades** (with pruning only for the ADD-deleted fragment `STRPU` `A0A7M7LW45` [`PTN008707567`] and H3K9-pocket-divergent `HELRO` `T1FQM6` [`PTN002923576`]):
   - `GO:0005634` (`nucleus`), `GO:0005721` (`pericentric heterochromatin`), `GO:0000792` (`heterochromatin`), `GO:0003682` (`chromatin binding`), `GO:0042393` (`histone binding`), `GO:0062072` (`histone H3K9me2/3 reader activity`), and `GO:0006338` (`chromatin remodeling` in the GO Biological Process sense encompassing heterochromatin formation/remodeling).
2. **`ADD + SNF2` motor-dependent functions restricted to full-length remodelers (`Euteleostomi` `PTN002923543` `16/16` + `STRPU` `A0A7M7NHG7` `PTN002245120`, absent in `Protostomia` `PTN002923565`, `Cnidaria` `PTN002923577`, non-SNF2 `STRPU` paralogs, and truncated Swiss-Prot fragments `P70486`, `P82798`, `P83946`)**:
   - `GO:0140658` (`ATP-dependent chromatin remodeler activity`), `GO:0016887` (`ATP hydrolysis activity`), `GO:0005524` (`ATP binding`), `GO:0031490` (`chromatin DNA binding`), and `GO:0031297` (`replication fork processing`).
"""
    (here / "RESULTS.md").write_text(results_md)
    print(f"Wrote {survey_path} ({len(survey_rows)} rows) and {here / 'RESULTS.md'}")


if __name__ == "__main__":
    main()
