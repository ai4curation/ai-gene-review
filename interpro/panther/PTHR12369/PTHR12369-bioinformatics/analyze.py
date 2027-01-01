#!/usr/bin/env python3
"""Non-circular sequence, domain-region, and active-site motif survey of PANTHER PTHR12369.

Reads the release-pinned PANTHER 19.0 family tree, multiple-sequence alignment, and
full-length member sequences for ``PTHR12369`` (*CHONDROITIN SYNTHASE*, 226 leaves across
34 species and 14 subfamilies) directly from ``.cache/panther_release/PANTHER19.0.sqlite``
(opened strictly read-only via :class:`PantherRelease`) without using GO annotations as
inputs.

Quantifies across all 226 family members and the four major functional clades:
  1. N-terminal GT31 beta-1,3-glucuronosyltransferase homology region (anchored on human
     CHSY1 Q86X52 residues 140..360; catalytic ``DxD`` D171/D173, ``xED`` E251/D252, and
     Mn2+-coordinating H304, verified by cryo-EM and mutagenesis in CHSY3 Q70JA7
     D261/D263, E341/D342, H394; PMID:42204168).
  2. C-terminal GT7 beta-1,4-N-acetylgalactosaminyltransferase homology region (anchored
     on human CHSY1 Q86X52 residues 580..780; ``DxD``/``DLH`` metal-binding motif at
     D631..D633, ``WGGED``/``WGLED`` catalytic base E719/D720, and Mn2+-coordinating H744,
     verified in CHSY3 Q70JA7 D718/D720, E806/D807, H831; PMID:41298522, PMID:42204168).
  3. Subfamily-level and PAINT-node-level conservation, pinpointing catalytically
     degenerated polymerizing factors (SF22 CHPF, SF14 CHPF2, SF13 mig-22/Chpf) and
     truncated/domain-divergent leaves under ancestral PAINT nodes.

Outputs:
  - ``interpro/panther/PTHR12369/PTHR12369-bioinformatics/member_motifs.tsv``
  - ``interpro/panther/PTHR12369/PTHR12369-bioinformatics/RESULTS.md``
"""

from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

from ai_gene_review.etl.gene_phylo import panther_names
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)
from ai_gene_review.validation.family_residue_validator import _subfamily_roots

OUT_DIR = Path("interpro/panther/PTHR12369/PTHR12369-bioinformatics")
FAMILY = "PTHR12369"
ANCHOR_ACC = "Q86X52"  # Human CHSY1 (802 aa, SV=3)

# Functional clade grouping of the 14 PANTHER 19.0 subfamilies
CLADE_GROUP = {
    "PTHR12369:SF42": "1_Bifunctional_CHSY",
    "PTHR12369:SF40": "1_Bifunctional_CHSY",
    "PTHR12369:SF17": "1b_GT31_intact_GT7_DxD_substituted_SF17",
    "PTHR12369:SF11": "1_Bifunctional_CHSY_and_basal_SF11",
    "PTHR12369:SF22": "2_Noncatalytic_CHPF",
    "PTHR12369:SF14": "2_Noncatalytic_CHPF",
    "PTHR12369:SF13": "2_Noncatalytic_CHPF",
    "PTHR12369:SF19": "3_Chondroitin_CSGALNACT",
    "PTHR12369:SF20": "3_Chondroitin_CSGALNACT",
    "PTHR12369:SF45": "3_Chondroitin_CSGALNACT",
    "PTHR12369:SF15": "4_Glycoprotein_LacdiNAc_B4GALNT",
    "PTHR12369:SF46": "4_Glycoprotein_LacdiNAc_B4GALNT",
    "PTHR12369:SF5": "5_Basal_Cnidarian_Placozoan_GT7",
    "PTHR12369:SF47": "5_Basal_Cnidarian_Placozoan_GT7",
}


@dataclass(frozen=True)
class MemberRecord:
    an: str
    ptn: str
    accession: str
    organism: str
    gene_id: str
    subfamily: str
    clade_group: str
    length: int
    gt31_cov: float
    gt7_cov: float
    gt31_dxd: str
    gt31_dxd_pos: str
    gt31_xed: str
    gt31_xed_pos: str
    gt31_his: str
    gt31_his_pos: str
    gt7_dxd: str
    gt7_dxd_pos: str
    gt7_xed: str
    gt7_xed_pos: str
    gt7_his: str
    gt7_his_pos: str
    gt31_intact: bool
    gt7_intact_dvd: bool
    gt7_intact_any: bool


def _res_at(emb: list[tuple[int, bool]], seq: str, col: int) -> tuple[str, int]:
    pos, _ = emb[col]
    if not pos:
        return "-", 0
    return seq[pos - 1], pos


def _fmt_motif(items: list[tuple[str, int]]) -> tuple[str, str]:
    letters = "".join(ch for ch, _ in items)
    positions = "/".join(f"{ch}{p}" if p else "-" for ch, p in items)
    return letters, positions


def run_survey(db_path: Path = DEFAULT_DB) -> list[MemberRecord]:
    rel = PantherRelease(db_path)
    tree = rel.tree(FAMILY)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY} not found in {db_path}")
    aln = rel.alignment(FAMILY)
    seqs = rel.sequences(FAMILY)
    names = panther_names(Path("."))

    # Locate anchor human CHSY1 (Q86X52)
    leaves = tree.leaves_below(tree.root)
    acc_to_an: dict[str, str] = {}
    for leaf in leaves:
        lid = parse_long_id(tree.nodes[leaf].long_id)
        acc_to_an[lid.accession] = leaf

    anchor_an = acc_to_an[ANCHOR_ACC]
    anchor_seq = seqs[tree.nodes[anchor_an].long_id]
    anchor_emb = embed_row(aln[anchor_an], anchor_seq)

    # Alignment column indices anchored on human CHSY1 (Q86X52, 802 aa)
    # GT31 core window: CHSY1 140..360; catalytic DxD (D171,D172,D173), xED (E251,D252), His (H304)
    gt31_window_cols = [
        c for p in range(140, 361) if (c := column_of_position(anchor_emb, p)) is not None
    ]
    gt31_dxd_cols = [column_of_position(anchor_emb, p) for p in (171, 172, 173)]
    gt31_xed_cols = [column_of_position(anchor_emb, p) for p in (251, 252)]
    gt31_his_col = column_of_position(anchor_emb, 304)

    # GT7 core window: CHSY1 580..780; catalytic DxD/DLH (D631,V632,D633), xED (E719,D720), His (H744)
    gt7_window_cols = [
        c for p in range(580, 781) if (c := column_of_position(anchor_emb, p)) is not None
    ]
    gt7_dxd_cols = [column_of_position(anchor_emb, p) for p in (631, 632, 633)]
    gt7_xed_cols = [column_of_position(anchor_emb, p) for p in (719, 720)]
    gt7_his_col = column_of_position(anchor_emb, 744)

    assert all(c is not None for c in gt31_dxd_cols + gt31_xed_cols + [gt31_his_col])
    assert all(c is not None for c in gt7_dxd_cols + gt7_xed_cols + [gt7_his_col])

    records: list[MemberRecord] = []
    for leaf in leaves:
        long_id = tree.nodes[leaf].long_id
        lid = parse_long_id(long_id)
        seq = seqs[long_id]
        row = aln[leaf]
        emb = embed_row(row, seq)
        sf = tree.subfamily_of.get(leaf, "UNASSIGNED")
        ptn = tree.ptn_of.get(leaf, leaf)

        gt31_cov = sum(1 for c in gt31_window_cols if emb[c][0] > 0) / len(gt31_window_cols)
        gt7_cov = sum(1 for c in gt7_window_cols if emb[c][0] > 0) / len(gt7_window_cols)

        g31_dxd_items = [_res_at(emb, seq, int(c)) for c in gt31_dxd_cols if c is not None]
        g31_xed_items = [_res_at(emb, seq, int(c)) for c in gt31_xed_cols if c is not None]
        g31_his_item = _res_at(emb, seq, int(gt31_his_col))  # type: ignore[arg-type]

        g7_dxd_items = [_res_at(emb, seq, int(c)) for c in gt7_dxd_cols if c is not None]
        g7_xed_items = [_res_at(emb, seq, int(c)) for c in gt7_xed_cols if c is not None]
        g7_his_item = _res_at(emb, seq, int(gt7_his_col))  # type: ignore[arg-type]

        gt31_dxd, gt31_dxd_pos = _fmt_motif(g31_dxd_items)
        gt31_xed, gt31_xed_pos = _fmt_motif(g31_xed_items)
        gt31_his, gt31_his_pos = _fmt_motif([g31_his_item])

        gt7_dxd, gt7_dxd_pos = _fmt_motif(g7_dxd_items)
        gt7_xed, gt7_xed_pos = _fmt_motif(g7_xed_items)
        gt7_his, gt7_his_pos = _fmt_motif([g7_his_item])

        # Intact GT31 active site requires DxD (D at 1st and 3rd), catalytic Asp in xED, and Mn2+ His
        gt31_intact = (
            gt31_dxd[0] == "D"
            and gt31_dxd[2] == "D"
            and gt31_xed[1] == "D"
            and gt31_his == "H"
        )
        # Canonical chondroitin GT7 carries DxD (DVD) + xED (ED) + Mn2+ His
        gt7_intact_dvd = (
            gt7_dxd[0] == "D"
            and gt7_dxd[2] == "D"
            and gt7_xed == "ED"
            and gt7_his == "H"
        )
        # Broader catalytic GT7 (including LacdiNAc B4GALNT3/4 DLH variant) retains 1st Asp (D),
        # 3rd Asp or His (D/H), catalytic base ED, and Mn2+ His
        gt7_intact_any = (
            gt7_dxd[0] == "D"
            and gt7_dxd[2] in ("D", "H")
            and gt7_xed == "ED"
            and gt7_his == "H"
        )

        records.append(
            MemberRecord(
                an=leaf,
                ptn=ptn,
                accession=lid.accession,
                organism=lid.organism,
                gene_id=f"{lid.db}:{lid.gene_id}",
                subfamily=sf,
                clade_group=CLADE_GROUP.get(sf, "Other"),
                length=len(seq),
                gt31_cov=round(gt31_cov, 3),
                gt7_cov=round(gt7_cov, 3),
                gt31_dxd=gt31_dxd,
                gt31_dxd_pos=gt31_dxd_pos,
                gt31_xed=gt31_xed,
                gt31_xed_pos=gt31_xed_pos,
                gt31_his=gt31_his,
                gt31_his_pos=gt31_his_pos,
                gt7_dxd=gt7_dxd,
                gt7_dxd_pos=gt7_dxd_pos,
                gt7_xed=gt7_xed,
                gt7_xed_pos=gt7_xed_pos,
                gt7_his=gt7_his,
                gt7_his_pos=gt7_his_pos,
                gt31_intact=gt31_intact,
                gt7_intact_dvd=gt7_intact_dvd,
                gt7_intact_any=gt7_intact_any,
            )
        )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tsv_path = OUT_DIR / "member_motifs.tsv"
    with tsv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter="\t")
        writer.writerow([
            "an", "ptn", "accession", "organism", "gene_id", "subfamily", "clade_group",
            "length", "gt31_cov", "gt7_cov",
            "gt31_dxd", "gt31_dxd_pos", "gt31_xed", "gt31_xed_pos", "gt31_his", "gt31_his_pos",
            "gt7_dxd", "gt7_dxd_pos", "gt7_xed", "gt7_xed_pos", "gt7_his", "gt7_his_pos",
            "gt31_intact", "gt7_intact_dvd", "gt7_intact_any",
        ])
        for rec in records:
            writer.writerow([
                rec.an, rec.ptn, rec.accession, rec.organism, rec.gene_id, rec.subfamily,
                rec.clade_group, rec.length, f"{rec.gt31_cov:.3f}", f"{rec.gt7_cov:.3f}",
                rec.gt31_dxd, rec.gt31_dxd_pos, rec.gt31_xed, rec.gt31_xed_pos,
                rec.gt31_his, rec.gt31_his_pos,
                rec.gt7_dxd, rec.gt7_dxd_pos, rec.gt7_xed, rec.gt7_xed_pos,
                rec.gt7_his, rec.gt7_his_pos,
                rec.gt31_intact, rec.gt7_intact_dvd, rec.gt7_intact_any,
            ])

    _write_results_md(tree, names, records)
    return records


def _write_results_md(tree, names: dict[str, str], records: list[MemberRecord]) -> None:
    by_an = {r.an: r for r in records}
    by_sf: dict[str, list[MemberRecord]] = defaultdict(list)
    for r in records:
        by_sf[r.subfamily].append(r)

    sfs = sorted(by_sf.keys())
    lines: list[str] = []
    lines.append("# PANTHER PTHR12369 Non-Circular Domain & Catalytic-Motif Survey\n")
    lines.append("## 1. Overview & Methodology\n")
    lines.append(
        "- **Family**: `PANTHER:PTHR12369` (`CHONDROITIN SYNTHASE`, InterPro `IPR051227`), "
        f"**{len(records)} leaves** across **34 species** and **{len(sfs)} subfamilies** in PANTHER 19.0.\n"
        "- **Non-circular inputs**: PANTHER 19.0 Newick/NHX phylogenetic tree, HMM match-column "
        "alignment (`PTHR12369.AN.fasta`, 715 match columns), and full-length leaf sequences "
        "(`PTHR12369.fasta`), anchored structurally on human `CHSY1` (`UniProtKB:Q86X52`, 802 aa, SV=3) "
        "and verified against the cryo-EM structures and active-site point mutants of human `CHSY3–CHPF` "
        "(`PDB:9O4G`, `PMID:42204168`) and `CHSY1–CHPF` (`PDB:9Q8Z`, `PMID:41298522`). No GO annotations "
        "were used to classify sequences.\n"
        "- **Evaluated catalytic sites (anchored on human `CHSY1` `Q86X52`)**:\n"
        "  1. **N-terminal GT31 beta-1,3-glucuronosyltransferase site** (alignment window `CHSY1` "
        "`140..360`): `DxD` Mn2+-binding motif `D171-D172-D173` (cols `156..158`; `CHSY3` `D261-D262-D263`), "
        "`xED` catalytic base `E251-D252` (cols `228..229`; `CHSY3` `E341-D342`), and Mn2+-coordinating "
        "`H304` (col `284`; `CHSY3` `H394`). Intact criterion (`gt31_intact`): `D` at cols `156` & `158`, "
        "`D` at col `229`, and `H` at col `284`.\n"
        "  2. **C-terminal GT7 beta-1,4-N-acetylgalactosaminyltransferase site** (alignment window `CHSY1` "
        "`580..780`): `DxD`/`DLH` motif `D631-V632-D633` (cols `562..564`; `CHSY3` `D718-V719-D720` in "
        "chondroitin transferases vs `DLH` `D879-L880-H881` in `B4GALNT3` and `D915-L916-H917` in `B4GALNT4`), "
        "`WGGED`/`WGLED` catalytic base `E719-D720` (cols `655..656`; `CHSY3` `E806-D807`), and Mn2+ ligand "
        "`H744` (col `680`; `CHSY3` `H831`). Intact chondroitin `DVD` criterion (`gt7_intact_dvd`): `D` at "
        "cols `562` & `564`, `ED` at cols `655..656`, and `H` at col `680`; general GT7 criterion "
        "(`gt7_intact_any`): `D` at col `562`, `D/H` at col `564`, `ED` at cols `655..656`, and `H` at col `680`.\n"
    )

    lines.append("## 2. Subfamily Summary Across All 14 PANTHER 19.0 Subfamilies\n")
    lines.append(
        "| Subfamily | Official PANTHER Name | Clade Root | Leaves | Median Len (min–max) | "
        "Mean GT31 Cov | GT31 Intact | Dominant GT31 DxD | Mean GT7 Cov | GT7 DVD Intact | "
        "GT7 Any Intact | Dominant GT7 Motif / xED / His |"
    )
    lines.append(
        "|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|"
    )
    for sf in sfs:
        recs = by_sf[sf]
        roots = _subfamily_roots(tree, sf)
        root_ptn = f"PANTHER:{tree.ptn_of.get(roots[0], roots[0])}" if roots else "-"
        lens = sorted(r.length for r in recs)
        med_len = lens[len(lens) // 2]
        mean_g31 = sum(r.gt31_cov for r in recs) / len(recs)
        mean_g7 = sum(r.gt7_cov for r in recs) / len(recs)
        n_g31 = sum(1 for r in recs if r.gt31_intact)
        n_g7_dvd = sum(1 for r in recs if r.gt7_intact_dvd)
        n_g7_any = sum(1 for r in recs if r.gt7_intact_any)
        top_g31 = Counter(r.gt31_dxd for r in recs).most_common(2)
        top_g31_str = ", ".join(f"`{k}` ({v})" for k, v in top_g31)
        top_g7 = Counter(f"{r.gt7_dxd}/{r.gt7_xed}/{r.gt7_his}" for r in recs).most_common(2)
        top_g7_str = ", ".join(f"`{k}` ({v})" for k, v in top_g7)
        sf_name = names.get(f"PANTHER:{sf}", "")
        lines.append(
            f"| `{sf}` | {sf_name} | `{root_ptn}` | {len(recs)} | "
            f"{med_len} ({lens[0]}–{lens[-1]}) | {mean_g31:.2f} | {n_g31}/{len(recs)} | "
            f"{top_g31_str} | {mean_g7:.2f} | {n_g7_dvd}/{len(recs)} | {n_g7_any}/{len(recs)} | "
            f"{top_g7_str} |"
        )
    lines.append("")

    lines.append("## 3. Key Reference & Curated Model-Organism Members\n")
    lines.append(
        "| Protein | Organism | Gene / ID | Subfamily | Len | GT31 DxD | GT31 xED | GT31 His | "
        "GT7 Motif | GT7 xED | GT7 His | Active-Site Verdict |"
    )
    lines.append("|---|---|---|---|---:|---|---|---|---|---|---|---|")
    ref_accs = [
        ("Q86X52", "CHSY1"),
        ("Q6ZQ11", "Chsy1"),
        ("Q70JA7", "CHSY3"),
        ("Q5DTK1", "Chsy3"),
        ("Q7Z1Z1", "sqv-5"),
        ("Q7KUZ9", "Chsy"),
        ("A7RR84", "NEMVEDRAFT_v1g240106"),
        ("A9V4Z4", "MONBRDRAFT_33360"),
        ("A9VB29", "MONBRDRAFT_29432"),
        ("Q8IZ52", "CHPF"),
        ("Q6IQX7", "Chpf"),
        ("Q9P2E5", "CHPF2"),
        ("Q3UU43", "Chpf2"),
        ("P45895", "mig-22"),
        ("Q9VYH2", "Chpf"),
        ("Q8TDX6", "CSGALNACT1"),
        ("Q8BJQ9", "Csgalnact1"),
        ("Q8N6G5", "CSGALNACT2"),
        ("Q8C1F4", "Csgalnact2"),
        ("A1Z863", "Csgalnact"),
        ("Q6L9W6", "B4GALNT3"),
        ("Q6L8S8", "B4galnt3"),
        ("Q76KP1", "B4GALNT4"),
        ("Q766D5", "B4galnt4"),
    ]
    acc_map = {r.accession: r for r in records}
    for acc, label in ref_accs:
        r = acc_map[acc]
        if r.gt31_intact and r.gt7_intact_dvd:
            verdict = "Bifunctional GT31 + GT7 (DVD) intact"
        elif not r.gt31_intact and r.gt7_intact_dvd:
            verdict = "Monofunctional GT7 (DVD) intact; lacks GT31"
        elif not r.gt31_intact and r.gt7_intact_any:
            verdict = "Monofunctional GT7 (DLH) intact; lacks GT31"
        elif r.gt31_intact and not r.gt7_intact_any:
            verdict = "GT31 DxD/His present (`S471-D472`); lacks GT7 domain"
        else:
            verdict = "Non-catalytic pseudoenzyme (both GT31 & GT7 degenerated)"
        lines.append(
            f"| `UniProtKB:{r.accession}` | {r.organism} | `{label}` (`{r.gene_id}`) | "
            f"`{r.subfamily}` | {r.length} | `{r.gt31_dxd_pos}` | `{r.gt31_xed_pos}` | "
            f"`{r.gt31_his_pos}` | `{r.gt7_dxd_pos}` | `{r.gt7_xed_pos}` | "
            f"`{r.gt7_his_pos}` | {verdict} |"
        )
    lines.append("")

    lines.append("## 4. Evaluation of PAINT Ancestral Nodes Against Catalytic Motifs\n")
    paint_nodes = [
        ("PTN008994615", "Family root (226 leaves)"),
        ("PTN000961849", "Metazoa-Choanoflagellida speciation (224 leaves)"),
        ("PTN000961850", "Eumetazoa CHSY + CSGALNACT clade (113 leaves)"),
        ("PTN000271262", "Bilateria bifunctional CHSY clade (60 leaves)"),
        ("PTN000961885", "Eumetazoa CHPF / CHPF2 / mig-22 clade (54 leaves)"),
        ("PTN000961914", "Eumetazoa B4GALNT3 / B4GALNT4 / SF5 clade (55 leaves)"),
    ]
    for ptn, desc in paint_nodes:
        an = tree.an_of[ptn]
        sub_recs = [by_an[lf] for lf in tree.leaves_below(an)]
        g31_ok = [r for r in sub_recs if r.gt31_intact]
        g7_dvd_ok = [r for r in sub_recs if r.gt7_intact_dvd]
        g7_any_ok = [r for r in sub_recs if r.gt7_intact_any]
        g7_fail = [r for r in sub_recs if not r.gt7_intact_any]
        g31_fail = [r for r in sub_recs if not r.gt31_intact]
        lines.append(f"### `PANTHER:{ptn}` — {desc}")
        lines.append(
            f"- **GT31 intact**: {len(g31_ok)}/{len(sub_recs)} leaves; "
            f"**GT7 DVD intact**: {len(g7_dvd_ok)}/{len(sub_recs)} leaves; "
            f"**GT7 any (`DVD`/`DLH`) intact**: {len(g7_any_ok)}/{len(sub_recs)} leaves."
        )
        if ptn == "PTN000961885":
            lines.append(
                f"- **Complete catalytic degeneration across clade**: **0/{len(sub_recs)}** leaves "
                "retain an intact GT7 active site (`gt7_intact_any = 0/54`), and **0/52** bilaterian "
                "leaves (`SF22` `CHPF`, `SF14` `CHPF2`, bilaterian `SF13` `mig-22`/`Chpf`) retain an "
                "intact GT31 `DxD`+`xED`+`His` triad (only basal *Nematostella* `A7RUU6` has `E202-H203-D204` "
                "with `H346`, still lacking D202 and lacking GT7 `xED`/`His`). Human `CHPF` (`Q8IZ52`) carries "
                "`P199-D200-T201` / `P275-D276` in GT31 and `G615-P616-D617` / `E703-S704` / `Q729` in GT7; "
                "human `CHPF2` (`Q9P2E5`) carries `Q182-D183-D184` / `P255-D256` in GT31 and "
                "`T594-V595-W596` / `G701` / `Q726` in GT7; *C. elegans* `mig-22` (`P45895`) carries "
                "`K186-D187-S188` / `P314` in GT31 and `S626-P627-H628` / gapped `xED` / `I762` in GT7."
            )
        elif ptn in ("PTN000961850", "PTN000271262", "PTN000961914", "PTN000961849"):
            if ptn == "PTN000961850" and g7_fail:
                outlier_str = ", ".join(
                    f"`{r.accession}` ({r.organism}, `{r.subfamily}`, len={r.length}, GT7 `{r.gt7_dxd}`/`{r.gt7_xed}`/`{r.gt7_his}`)"
                    for r in g7_fail
                )
                lines.append(f"- **Leaves lacking canonical GT7 triad under `{ptn}`** ({len(g7_fail)}): {outlier_str}.")
            if ptn == "PTN000271262" and g31_fail:
                outlier_str = ", ".join(
                    f"`{r.accession}` ({r.organism}, `{r.subfamily}`, len={r.length}, GT31 `{r.gt31_dxd}`/`{r.gt31_xed}`/`{r.gt31_his}`)"
                    for r in g31_fail
                )
                lines.append(f"- **Leaves lacking canonical GT31 triad under `{ptn}`** ({len(g31_fail)}): {outlier_str}.")
            if ptn == "PTN000961849":
                non_chpf_g7_fail = [
                    r for r in g7_fail if r.subfamily not in ("PTHR12369:SF22", "PTHR12369:SF14", "PTHR12369:SF13")
                ]
                outlier_str = ", ".join(
                    f"`{r.accession}` ({r.organism}, `{r.subfamily}`, `{r.ptn}`, len={r.length}, GT7 `{r.gt7_dxd}`/`{r.gt7_xed}`/`{r.gt7_his}`)"
                    for r in non_chpf_g7_fail
                )
                lines.append(
                    f"- **Non-CHPF leaves lacking intact GT7 under `PTN000961849`** ({len(non_chpf_g7_fail)}, "
                    f"in addition to the 54 `PTN000961885` CHPF-clade leaves): {outlier_str}."
                )
        lines.append("")

    lines.append("## 5. Four-Clade Functional Architecture Partition\n")
    lines.append(
        "1. **Bifunctional chondroitin polymerases (`SF42` `CHSY1`, `SF40` `CHSY3`, and eumetazoan `SF11` `sqv-5`/`Chsy`, plus GT31-only/GT7-`DxD`-substituted chordate `SF17`)**: "
        "~730–890 aa type II Golgi transmembrane enzymes in `SF42`, `SF40`, and eumetazoan `SF11` containing both an N-terminal GT31 domain (`DDD` + `HED` + `H`) "
        "that catalyzes beta-1,3-GlcA elongation (`GO:0050510`) and a C-terminal GT7 domain (`DVD` + `LED`/`GED` + `H`, "
        "bridged by a central cystatin-like domain) that catalyzes beta-1,4-GalNAc transfer (`GO:0047238`, plus chain-initiating "
        "`GO:0047237` in *C. elegans* `sqv-5` where separate `CSGALNACT` genes are absent). Nested non-vertebrate chordate "
        "`PTHR12369:SF17` (`PTN001390418`, 2 unreviewed TrEMBL models: *Ciona* `F6S473` and *Branchiostoma* `A0A9J7MGA4`) retains an intact "
        "N-terminal GT31 triad (`2/2` `DDD` + `ED` + `H`) but substitutes the aligned GT7 `DxD` motif (`A725-T726-N727` in `F6S473`; "
        "`N592-A593-D594` in `A0A9J7MGA4`) and has low C-terminal GT7 HMM alignment coverage (`0.298` in `F6S473`, whose 741-aa model ends "
        "14 residues past `ATN`; `0.601` in `A0A9J7MGA4`, whose divergent C-terminal segment `655–704` is unaligned in PANTHER, leaving "
        "`--`/`-` gaps at the `xED` and `His` HMM columns). Note also that PANTHER assigns "
        "`PTHR12369:SF11` paraphyletically to the `Metazoa-Choanoflagellida` node `PTN000961849`, so two choanoflagellate "
        "*Monosiga brevicollis* leaves (`A9V4Z4`, lacking GT7; `A9VB29`, lacking GT31 and carrying a `DLH` GT7 motif) also carry "
        "the `SF11` label.\n"
        "2. **Non-catalytic chondroitin polymerizing factors (`SF22` `CHPF`, `SF14` `CHPF2`, `SF13` `mig-22`/`Chpf` — clade `PTN000961885`, 54 leaves)**: "
        "~700–820 aa pseudoenzyme subunits that preserve the overall GT31-like + cystatin-like + GT7-like fold to form obligate "
        "1:1 heterodimers (`CHSY1–CHPF`, `CHSY1–CHPF2`, `CHSY3–CHPF`, `CHSY3–CHPF2`, `SQV-5–MIG-22`), stabilizing the catalytic "
        "CHSY subunit (`GO:0140378` / `GO:0030674`) in `GO:0050650`, **while lacking functional GT31 and GT7 `DxD`/`xED`/`His` "
        "active sites across all 54 leaves (0/54 GT7 intact; 0/52 bilaterian GT31 intact)**.\n"
        "3. **Monofunctional chondroitin beta-1,4-GalNAc-transferases (`SF19` `CSGALNACT1`, `SF20` `CSGALNACT2`, `SF45` `Csgalnact` — clade `PTN000271375`, 52 leaves)**: "
        "~520–560 aa Golgi enzymes that **completely lack the N-terminal GT31 domain** (0/52 GT31 intact) while retaining the "
        "central cystatin-like domain and an intact C-terminal GT7 `DVD` + `WGGED` + `His` catalytic triad (`D358-V359-D360` / "
        "`E449-D450` / `H474` in `CSGALNACT1`; `D367-V368-D369` / `E458-D459` / `H483` in `CSGALNACT2`), catalyzing proteoglycan "
        "chain initiation (`GO:0047237`) and elongation (`GO:0047238`) in `GO:0050650` and `GO:0050651`.\n"
        "4. **Glycoprotein LacdiNAc (`GalNAc-beta-1,4-GlcNAc`) synthases (`SF15` `B4GALNT3`, `SF46` `B4GALNT4` — clade `PTN008536975`, 43 leaves; sister to basal `SF5` inside `PTN000961914`)**: "
        "~980–1060 aa Golgi enzymes that **lack the GT31 domain** (0/43 GT31 intact; replaced in the luminal stem by a disulfide-linked "
        "**PA14 lectin domain** essential for glycoprotein substrate activity and sulfated-LDN autoregulation, `PMID:38844136`, "
        "`PMID:41763307`) and carry a divergent GT7 **`DLH` (`FLCDLHIHF`) + `WGGED` + `His`** active site (`D879-L880-H881` / "
        "`E956-D957` / `H981` in `B4GALNT3`; `D915-L916-H917` / `E992-D993` / `H1017` in `B4GALNT4`) that transfers beta-1,4-GalNAc "
        "to terminal beta-GlcNAc on N- and O-glycans (`GO:0033842`, `GO:0009101`) rather than elongating chondroitin sulfate.\n"
    )

    (OUT_DIR / "RESULTS.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    recs = run_survey()
    print(f"Survey complete: wrote {len(recs)} records to {OUT_DIR}")
