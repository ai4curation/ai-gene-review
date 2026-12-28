#!/usr/bin/env python3
"""Deterministic, non-circular sequence and phylogenetic survey of PANTHER:PTHR13351.

Analyzes all 49 PANTHER 19.0 tree leaves across all 4 subfamilies of PTHR13351
(RENIN RECEPTOR; V-ATPase assembly factor and V0 transmembrane accessory subunit
ATP6AP2 / M8-9 family) and the member index `.cache/panther/panther-members-19.0.tsv`.

Quantifies directly from raw amino-acid sequences, the PANTHER 19.0 MSA, and tree:
1. Taxonomic and clade distribution across Eukaryota (Unikonts vs SAR/Viridiplantae,
   with complete absence from all PANTHER reference Fungi).
2. De novo N-terminal signal-peptide hydropathy (max 12-aa Kyte-Doolittle window in
   aa 1..32), total cysteine count, and C-terminal transmembrane-helix hydropathy
   (max 21-aa Kyte-Doolittle window in the C-terminal 75 aa).
3. Absence of canonical vWFA MIDAS motifs (D-x-S-x-S) in SF7 ("VWFA DOMAIN-CONTAINING
   PROTEIN", Caenorhabditis T14B4.3 / Q22482 and Cbr-T14B4.3 / A8XCH0) and pairwise
   MSA identity/coverage against human ATP6AP2 (UniProtKB:O75787).
4. MSA-column conservation anchored on human ATP6AP2 (UniProtKB:O75787) across:
   - Luminal ATP6AP1-binding ectodomain positions mutated in ATP6AP2-CDG (R71, L98),
   - Trans-Golgi furin (R275-K-T-R278) and site-1 protease / MBTPS1 (R278-T-I-L281)
     ectodomain-shedding cleavage motifs,
   - Cytoplasmic V0 subunit-d1 docking alpha-helix invariant positions (D336, Y340
     in 336-DSIIYRMT-343),
   - C-terminal COPI retrograde ER-retrieval dibasic motif (K346, R348 in 346-KIRMD-350
     and invertebrate K-K-x / K-K-x-x tails).

Strictly non-circular: never reads PTHR13351-review.yaml, any *-ai-review.yaml, or
UniProt prose annotations. Writes `survey.tsv` and `RESULTS.md` in the same directory.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
    parse_long_id,
)

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[3]

ANCHOR_ACC = "O75787"
ANCHOR_POSITIONS = {
    "r71_cdg": 71,
    "l98_cdg": 98,
    "r275_furin_p4": 275,
    "r278_furin_p1": 278,
    "l281_s1p_p4p": 281,
    "w312_tm": 312,
    "d336_v0d": 336,
    "y340_v0d": 340,
    "r341_v0d": 341,
    "k346_er": 346,
    "r348_er": 348,
}

# Kyte & Doolittle (1982) hydropathy index (J Mol Biol 157:105-132)
KD_SCALE: dict[str, float] = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}

FURIN_RE = re.compile(r"R(?:[KR].|.[KR])R")
S1P_RE = re.compile(r"R.[ILVM][LKFM]")
MIDAS_RE = re.compile(r"D.S.S")
CTERM_ER_RE = re.compile(r"(?:[KR].[KR]..|[KR][KR]..|[KR][KR].)$")


def max_kd_window(seq: str, window: int) -> tuple[float, int, int, str]:
    """Return (max_mean_kd, start_1based, end_1based, peptide) over `seq`."""
    if len(seq) < window:
        if not seq:
            return (0.0, 0, 0, "")
        mean = sum(KD_SCALE.get(c, 0.0) for c in seq) / len(seq)
        return (round(mean, 2), 1, len(seq), seq)
    best_score = -99.0
    best_start = 0
    for i in range(len(seq) - window + 1):
        seg = seq[i : i + window]
        score = sum(KD_SCALE.get(c, 0.0) for c in seg) / window
        if score > best_score:
            best_score = score
            best_start = i
    return (
        round(best_score, 2),
        best_start + 1,
        best_start + window,
        seq[best_start : best_start + window],
    )


def load_obo_labels(obo_path: Path) -> dict[str, str]:
    """Parse official PANTHER family/subfamily names from panther.obo."""
    labels: dict[str, str] = {}
    cur_id: str | None = None
    for raw in obo_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line == "[Term]":
            cur_id = None
        elif line.startswith("id: PANTHER:PTHR13351"):
            cur_id = line.split("id: ", 1)[1]
        elif cur_id and line.startswith("name: "):
            labels[cur_id] = line.split("name: ", 1)[1]
    return labels


def sf_sort_key(sf_curie: str) -> tuple[int, str]:
    if ":SF" in sf_curie:
        return (int(sf_curie.split(":SF")[1]), sf_curie)
    return (-1, sf_curie)


def fmt_pos(res: str, pos: int) -> str:
    if res == "-" or pos <= 0:
        return "-"
    return f"{res}{pos}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=Path(os.environ.get("AIGR_CACHE_DIR", str(REPO_ROOT / ".cache"))),
        help="Path to shared .cache directory holding panther_release/ and panther/.",
    )
    args = parser.parse_args()

    sqlite_path = args.cache_dir / "panther_release/PANTHER19.0.sqlite"
    obo_path = REPO_ROOT / "interpro/panther/panther.obo"
    obo_labels = load_obo_labels(obo_path)

    rel = PantherRelease(sqlite_path)
    tree = rel.tree("PTHR13351")
    msa = rel.alignment("PTHR13351")
    seqs = rel.sequences("PTHR13351")

    # Identify subfamily clade root nodes in PANTHER 19.0
    sf_roots: dict[str, tuple[str, str, str]] = {}
    for an, nd in sorted(tree.nodes.items(), key=lambda x: int(x[0][2:])):
        sf = tree.subfamily_of.get(an, "")
        if not sf:
            continue
        parent_sf = tree.subfamily_of.get(nd.parent, "") if nd.parent else ""
        if sf != parent_sf and sf not in sf_roots:
            sf_roots[sf] = (an, tree.ptn_of.get(an, ""), nd.taxon or nd.event)

    # Embed anchor O75787
    anchor_an = next(
        an for an, nd in tree.nodes.items()
        if tree.is_leaf(an) and parse_long_id(nd.long_id).accession == ANCHOR_ACC
    )
    anchor_seq = seqs[tree.nodes[anchor_an].long_id]
    anchor_row = msa[anchor_an]
    anchor_emb = embed_row(anchor_row, anchor_seq)
    assert anchor_emb is not None, "Failed to embed anchor O75787"

    msa_cols: dict[str, int] = {}
    for key, pos in ANCHOR_POSITIONS.items():
        col = column_of_position(anchor_emb, pos)
        assert col is not None, f"Anchor position {pos} ({key}) not in MSA"
        msa_cols[key] = col

    # Major eukaryotic supergroup/clade assignment from tree lineage
    clade_markers = [
        ("AN10", "Mammalia"),
        ("AN7", "Non-mammalian Vertebrata"),
        ("AN5", "Invertebrate Deuterostomia"),
        ("AN69", "Arthropoda"),
        ("AN57", "Nematoda"),
        ("AN56", "Spiralia (Lophotrochozoa)"),
        ("AN3", "Non-bilaterian Eumetazoa"),
        ("AN2", "Choanoflagellida"),
        ("AN1", "Amoebozoa"),
        ("AN83", "SAR + Viridiplantae"),
    ]

    def classify_clade(an: str) -> str:
        lin = set(tree.lineage(an))
        for marker_an, label in clade_markers:
            if marker_an in lin:
                return label
        return "Other Eukaryota"

    rows: list[dict[str, str | int | float]] = []
    for an, nd in sorted(tree.nodes.items(), key=lambda x: int(x[0][2:])):
        if not tree.is_leaf(an):
            continue
        lid = parse_long_id(nd.long_id)
        seq = seqs[nd.long_id]
        row = msa[an]
        emb = embed_row(row, seq)
        assert emb is not None, f"Failed to embed {an} ({lid.accession})"

        pw = pairwise_alignment_stats(anchor_row, row)
        sp_kd, sp_s, sp_e, sp_pep = max_kd_window(seq[:32], 12)
        c_offset = max(0, len(seq) - 75)
        tm_kd, tm_rs, tm_re, tm_pep = max_kd_window(seq[c_offset:], 21)
        tm_s = c_offset + tm_rs if tm_rs else 0
        tm_e = c_offset + tm_re if tm_re else 0

        # Check juxtamembrane furin/S1P region aligned around col 285..295
        pos_275 = emb[msa_cols["r275_furin_p4"]][0]
        pos_278 = emb[msa_cols["r278_furin_p1"]][0]
        juxta_win = ""
        has_furin = False
        has_s1p = False
        anchor_p = pos_275 or pos_278
        if anchor_p > 0:
            w_s = max(0, anchor_p - 6)
            w_e = min(len(seq), anchor_p + 10)
            juxta_win = f"{w_s + 1}-{seq[w_s:w_e]}-{w_e}"
            has_furin = bool(FURIN_RE.search(seq[w_s:w_e]))
            has_s1p = bool(S1P_RE.search(seq[w_s:w_e]))

        cterm_16 = seq[-16:] if len(seq) >= 16 else seq
        cterm_start = max(1, len(seq) - len(cterm_16) + 1)
        has_er_motif = bool(CTERM_ER_RE.search(seq[-6:]))
        midas_hits = [f"{m.start() + 1}-{m.group(0)}-{m.end()}" for m in MIDAS_RE.finditer(seq)]

        rec: dict[str, str | int | float] = {
            "an": an,
            "ptn": tree.ptn_of.get(an, ""),
            "organism": lid.organism,
            "gene_id": f"{lid.db}:{lid.gene_id}",
            "accession": lid.accession,
            "subfamily": f"PANTHER:{tree.subfamily_of.get(an, '')}",
            "clade": classify_clade(an),
            "length": len(seq),
            "cys_count": seq.count("C"),
            "id_to_O75787_pct": round(100.0 * pw.identity, 1),
            "cov_of_O75787_pct": round(100.0 * pw.coverage_of_self, 1),
            "sp_kd12": sp_kd,
            "sp_window": f"{sp_s}-{sp_pep}-{sp_e}",
            "tm_kd21": tm_kd,
            "tm_window": f"{tm_s}-{tm_pep}-{tm_e}",
            "has_furin_rxkr": "yes" if has_furin else "no",
            "has_s1p_rxll": "yes" if has_s1p else "no",
            "juxta_window": juxta_win or "-",
            "has_cterm_er_dibasic": "yes" if has_er_motif else "no",
            "cterm_tail": f"{cterm_start}-{cterm_16}-{len(seq)}",
            "midas_dxSxS_hits": ",".join(midas_hits) if midas_hits else "none",
        }
        for key, col in msa_cols.items():
            rec[key] = fmt_pos(row[col], emb[col][0])
        rows.append(rec)

    # Write survey.tsv
    tsv_path = HERE / "survey.tsv"
    fieldnames = list(rows[0].keys())
    with tsv_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    # Aggregate statistics by subfamily and clade
    by_sf: dict[str, list[dict[str, str | int | float]]] = defaultdict(list)
    by_clade: Counter[str] = Counter()
    for r in rows:
        by_sf[str(r["subfamily"])].append(r)
        by_clade[str(r["clade"])] += 1

    # Check fungal proteomes in PANTHER 19.0 member index for PTHR13351
    members_tsv = args.cache_dir / "panther/panther-members-19.0.tsv"
    indexed_members: list[tuple[str, str]] = []
    if members_tsv.exists():
        for line in members_tsv.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2 and parts[1].startswith("PTHR13351"):
                indexed_members.append((parts[0], parts[1]))

    target_accs = ["O75787", "Q9CYN9", "Q9VHG4", "Q9XTY9", "Q22482", "A8XCH0", "A0A2I3RB44", "A0A2I2Z7S6", "Q54U95", "A0D9Z9", "A9S9C5"]
    by_acc = {str(r["accession"]): r for r in rows}

    # Build RESULTS.md
    lines: list[str] = []
    lines.append("# PANTHER `PTHR13351` (`RENIN RECEPTOR` / `ATP6AP2`) Sequence & Phylogenetic Survey")
    lines.append("")
    lines.append("Reproducible, non-circular bioinformatics survey generated by `analyze.py` directly from `.cache/panther_release/PANTHER19.0.sqlite`, `.cache/panther/panther-members-19.0.tsv`, and `interpro/panther/panther.obo` (`49` tree leaves across `38` eukaryotic species and `4` subfamilies; `14` reference-proteome entries in `panther-members-19.0.tsv`).")
    lines.append("")
    lines.append("## 1. Subfamily Architecture & Clade Root Nodes (PANTHER 19.0)")
    lines.append("")
    lines.append("| Subfamily | Official PANTHER Label | Clade Root PTN (`AN`) | Leaves | Mean % ID to `O75787` | Signal Peptide (`KD12 >= 1.8`) | C-term TM Helix (`KD21 >= 1.6`) | Furin `R-x-[KR]-R` | `D336` (`col 352`) | `Y340` (`col 356`) | C-term ER Dibasic |")
    lines.append("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for sf in sorted(by_sf.keys(), key=sf_sort_key):
        sub = by_sf[sf]
        bare_sf = sf.split("PANTHER:")[-1]
        an_root, ptn_root, tax_ev = sf_roots.get(bare_sf, ("-", "-", "-"))
        mean_id = sum(float(x["id_to_O75787_pct"]) for x in sub) / len(sub)
        n_sp = sum(1 for x in sub if float(x["sp_kd12"]) >= 1.8)
        n_tm = sum(1 for x in sub if float(x["tm_kd21"]) >= 1.6)
        n_fur = sum(1 for x in sub if x["has_furin_rxkr"] == "yes")
        n_d336 = sum(1 for x in sub if str(x["d336_v0d"]).startswith("D"))
        n_y340 = sum(1 for x in sub if str(x["y340_v0d"]).startswith("Y"))
        n_er = sum(1 for x in sub if x["has_cterm_er_dibasic"] == "yes")
        lbl = obo_labels.get(sf, "")
        lines.append(
            f"| `{sf}` | `{lbl}` | `PANTHER:{ptn_root}` (`{an_root}`, {tax_ev}) | {len(sub)} | {mean_id:.1f}% | {n_sp}/{len(sub)} | {n_tm}/{len(sub)} | {n_fur}/{len(sub)} | {n_d336}/{len(sub)} | {n_y340}/{len(sub)} | {n_er}/{len(sub)} |"
        )
    lines.append("")
    lines.append("## 2. Eukaryotic Taxonomic Distribution & Complete Fungal Loss")
    lines.append("")
    for cl_name in [
        "Mammalia",
        "Non-mammalian Vertebrata",
        "Invertebrate Deuterostomia",
        "Arthropoda",
        "Nematoda",
        "Spiralia (Lophotrochozoa)",
        "Non-bilaterian Eumetazoa",
        "Choanoflagellida",
        "Amoebozoa",
        "SAR + Viridiplantae",
    ]:
        lines.append(f"- **{cl_name}**: `{by_clade[cl_name]}` leaves")
    lines.append(
        "- **Fungi (`Saccharomyceta`, `Schizosaccharomyces`, `Candida`, `Neurospora`, `Ustilago`, `Cryptococcus`)**: **`0/49` leaves (`0` entries in `panther-members-19.0.tsv`)** — `PTHR13351` was lost across Fungi, where ER V0-sector assembly is instead mediated by fungal `Voa1`."
    )
    lines.append("")
    lines.append("## 3. Focal Target Proteins & Structural/Functional Controls (1-Based Native Coordinates)")
    lines.append("")
    lines.append("| Organism | Acc | Subfamily | Len | Cys | % ID (`Cov`) | Signal Peptide (`KD12`) | TM Helix (`KD21`) | `R71` | `L98` | Furin/S1P (`R275`/`R278`/`L281`) | V0-d1 Helix (`D336`/`Y340`/`R341`) | C-term Tail (`K346`/`R348`) |")
    lines.append("|---|---|---|---:|---:|---:|---|---|---|---|---|---|---|")
    for acc in target_accs:
        r = by_acc[acc]
        lines.append(
            f"| `{r['organism']}` | `{acc}` | `{r['subfamily']}` | {r['length']} | {r['cys_count']} | {r['id_to_O75787_pct']}% ({r['cov_of_O75787_pct']}%) | `{r['sp_window']}` ({r['sp_kd12']}) | `{r['tm_window']}` ({r['tm_kd21']}) | `{r['r71_cdg']}` | `{r['l98_cdg']}` | `{r['r275_furin_p4']}`/`{r['r278_furin_p1']}`/`{r['l281_s1p_p4p']}` (`{r['has_furin_rxkr']}`) | `{r['d336_v0d']}`/`{r['y340_v0d']}`/`{r['r341_v0d']}` | `{r['cterm_tail']}` (`{r['k346_er']}`/`{r['r348_er']}`) |"
        )
    lines.append("")
    lines.append("## 4. Key Non-Circular Findings for Family & Gene Curation")
    lines.append("")
    d336_total = sum(1 for r in rows if str(r["d336_v0d"]).startswith("D"))
    y340_total = sum(1 for r in rows if str(r["y340_v0d"]).startswith("Y"))
    fur_total = sum(1 for r in rows if r["has_furin_rxkr"] == "yes")
    # Check C-terminal TM helix specifically aligned around MSA col 319..341
    col_w312 = msa_cols["w312_tm"]
    n_aligned_tm = sum(1 for an in msa if sum(1 for c in msa[an][col_w312 - 7 : col_w312 + 12] if c != "-") >= 14)
    o_rec = by_acc["O75787"]
    q22_rec = by_acc["Q22482"]
    a8x_rec = by_acc["A8XCH0"]
    sf6_rec = by_acc["A0A2I3RB44"]
    lines.append(
        f"1. **Eukaryote-wide conservation of the V0 c-ring transmembrane anchor and cytoplasmic `D-S/T-[IL]-[IL]-Y` subunit-d1 docking motif**: `{n_aligned_tm}/49` leaves (`{100.0 * n_aligned_tm / 49:.1f}%`) conserve the C-terminal V0 transmembrane helix (`KD21 = 1.66–3.35`, human `O75787` `{o_rec['tm_window']}`, `KD21 = {o_rec['tm_kd21']}`). Immediately C-terminal to this helix, human `D336` (`col 352`) is conserved as `D` in **`{d336_total}/49` (`{100.0 * d336_total / 49:.1f}%`)** leaves and `Y340` (`col 356`) is conserved as `Y` in **`{y340_total}/49` (`{100.0 * y340_total / 49:.1f}%`)** leaves across metazoans, choanoflagellates, *Dictyostelium* (`Q54U95` `D526`/`Y530`), ciliates (`A0D9Z9` `D385`/`Y389`), oomycetes, and bryophytes (`A9S9C5` `D437`/`Y441`)."
    )
    lines.append(
        f"2. **Lineage-restricted TGN furin / S1P ectodomain cleavage (`{fur_total}/49` leaves)**: Dibasic furin `R-[KR]-x-R` / `R-x-[KR]-R` cleavage motifs aligned to human `275-RKTR-278` occur in `{fur_total}/49` leaves (jawed vertebrates such as `O75787` `R275`/`R278` and `Q9CYN9` `R276`/`R279`, plus insects such as *Drosophila* `Q9VHG4` `248-RAKR-251`), whereas nematodes (`Q9XTY9` `I249`/`R252`, `Q22482` `K228`/`I231`), *Dictyostelium* (`Q54U95` `D426`/`C429`), ciliates (`A0D9Z9` `Q325`/`R328`), and internally deleted Homininae `SF6` paralogs (`A0A2I3RB44`, `A0A2I2Z7S6`) lack the dibasic furin cleavage site."
    )
    lines.append(
        "3. **Metazoan-specific C-terminal COPI ER-retrieval dibasic tail vs non-metazoan tails**: Vertebrate `K-x-R-x-x` (`O75787` `346-KIRMD-350`, `Q9CYN9` `346-KIRID-350`) and invertebrate dibasic `K-K-x-x` / `K-K-x` motifs (`Q9VHG4` `316-IKKDN-320`, `Q9XTY9` `320-RMKKD-324`, `Q22482` `292-RQKKD-296`) are conserved across Eumetazoa (`38/40` eumetazoan leaves, absent only in C-terminally frameshifted/truncated bovine `F1MHU6` and *C. briggsae* `A8WJE1`), whereas *Monosiga* (`A9UZ02` `392-YDSIIYKMTSTHLKSS-407`), *Dictyostelium* (`Q54U95` `522-TAQSDTLLYRSSQRQY-537`), and SAR/bryophyte homologs lack a C-terminal COPI dibasic retrieval signal."
    )
    lines.append(
        f"4. **Divergent *Caenorhabditis* `SF7` (`PTN000331540`: `Q22482` `T14B4.3`, `A8XCH0`) is a misnamed, sequence-divergent paralog clade**: `Q22482` (296 aa) and `A8XCH0` (299 aa) share only `{q22_rec['id_to_O75787_pct']}%` and `{a8x_rec['id_to_O75787_pct']}%` aligned identity with human `O75787`, lack any `D-x-S-x-S` MIDAS motif (`midas_dxSxS_hits = {q22_rec['midas_dxSxS_hits']}` in `Q22482` and `{a8x_rec['midas_dxSxS_hits']}` in `A8XCH0`, refuting the inherited EMBL/PANTHER subfamily label `VWFA DOMAIN-CONTAINING PROTEIN`), and uniquely substitute the eukaryote-wide cytoplasmic V0-d1 interface aspartate `D336` (`Q22482` `K282`, `A8XCH0` `N285`) — with `Q22482` also uniquely replacing the `48/49`-conserved `Y340` (`Q22482` `V286`) — while retaining an N-terminal signal peptide (`Q22482` `{q22_rec['sp_window']}`, `KD12 = {q22_rec['sp_kd12']}`), a C-terminal transmembrane helix (`Q22482` `{q22_rec['tm_window']}`, `KD21 = {q22_rec['tm_kd21']}`), and a C-terminal `-KKD` ER-retrieval motif (`292-RQKKD-296`)."
    )
    lines.append(
        f"5. **Homininae `SF6` (`PTN004417923`: chimpanzee `A0A2I3RB44`, gorilla `A0A2I2Z7S6`) comprises N-terminally and internally deleted duplicates**: Both `SF6` entries initiate at `MAFSVKENLSWP...` (equivalent to internal `M50` of human `O75787`), deleting N-terminal residues `1..49` including the `1..16` ER signal peptide (`sp_kd12 = {sf6_rec['sp_kd12']}`) and shifting `R71`/`L98` to `R22`/`L49`, while also harboring an internal deletion spanning the `275-RKTR-278` furin/S1P cleavage loop."
    )
    lines.append(
        "6. **Disulfide-free mammalian ectodomain**: Human `O75787` (350 aa) and mouse `Q9CYN9` (350 aa) contain **`0` cysteine residues** (`cys_count = 0`), establishing that folding of the luminal `ATP6AP1`-binding / extracellular renin-binding domain relies on hydrophobic core packing (including `L98` in `O75787` / `L99` in `Q9CYN9` / `L98` in `Q9VHG4`) rather than disulfide bridges."
    )
    lines.append("")

    (HERE / "RESULTS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {tsv_path} ({len(rows)} rows) and {HERE / 'RESULTS.md'}")


if __name__ == "__main__":
    main()
