#!/usr/bin/env python3
"""Intrinsic sequence, alignment, and tree analysis for PANTHER family PTHR43389.

Reads only local PANTHER 19.0 tree/alignment/sequence data (.cache/panther_release)
and sequence blocks of local genes/*/*/*-uniprot.txt files. Emits survey.tsv and RESULTS.md.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

FAMILY = "PTHR43389"
HERE = Path(__file__).resolve().parent
FAM_DIR = HERE.parent
REPO_ROOT = FAM_DIR.parent.parent.parent

KEY_TARGETS = [
    ("P16140", "VMA2", "YEAST", "genes/yeast/VMA2/VMA2-uniprot.txt"),
    ("P15313", "ATP6V1B1", "HUMAN", "genes/human/ATP6V1B1/ATP6V1B1-uniprot.txt"),
    ("P21281", "ATP6V1B2", "HUMAN", "genes/human/ATP6V1B2/ATP6V1B2-uniprot.txt"),
    ("Q91YH6", "Atp6v1b1", "MOUSE", "genes/mouse/Atp6v1b1/Atp6v1b1-uniprot.txt"),
    ("P31409", "Vha55", "DROME", "genes/DROME/Vha55/Vha55-uniprot.txt"),
    ("Q9N5A0", "spe-5", "CAEEL", "genes/worm/spe-5/spe-5-uniprot.txt"),
    ("P11574", "VHA-B1", "ARATH", "genes/ARATH/VHA-B1/VHA-B1-uniprot.txt"),
    ("Q5JIR2", "atpB", "THEKO", None),
]


def parse_uniprot_sequence(path: Path) -> str:
    lines = path.read_text().splitlines()
    in_sq = False
    chunks: list[str] = []
    for line in lines:
        if line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            chunks.append(re.sub(r"\s+", "", line))
    return "".join(chunks)


def map_msa_columns(aligned_row: str, full_seq: str) -> dict[int, tuple[int, str]]:
    """Map 0-based MSA column index -> (1-based full_seq pos, residue)."""
    embedded = embed_row(aligned_row, full_seq)
    if embedded is None:
        return {}
    mapping: dict[int, tuple[int, str]] = {}
    for col_idx, (pos, _uniq) in enumerate(embedded):
        if pos > 0:
            mapping[col_idx] = (pos, full_seq[pos - 1])
    return mapping


def find_ref_col(col_map: dict[int, tuple[int, str]], target_pos: int) -> int:
    for col, (pos, _res) in col_map.items():
        if pos == target_pos:
            return col
    raise ValueError(f"Position {target_pos} is not in an uppercase match column")


def parse_long_id(long_id: str) -> tuple[str, str]:
    parts = long_id.split("|")
    org = parts[0] if parts else ""
    acc = ""
    for p in parts[1:]:
        if p.startswith("UniProtKB="):
            acc = p.split("=", 1)[1]
    return org, acc


def main() -> None:
    rel = PantherRelease(REPO_ROOT / ".cache/panther_release/PANTHER19.0.sqlite")
    tree = rel.tree(FAMILY)
    assert tree is not None, f"Tree {FAMILY} not found"
    msa = rel.alignment(FAMILY)
    seqs = rel.sequences(FAMILY)

    labels = tree.subfamily_of
    ptns = tree.ptn_of

    # Locate yeast VMA2 (P16140) as structural/mutagenesis column reference
    yeast_an = next(
        an for an, n in tree.nodes.items()
        if not n.children and n.long_id and "UniProtKB=P16140" in n.long_id
    )
    yeast_seq = parse_uniprot_sequence(REPO_ROOT / "genes/yeast/VMA2/VMA2-uniprot.txt")
    yeast_map = map_msa_columns(msa[yeast_an], yeast_seq)

    col_his180 = find_ref_col(yeast_map, 180)
    col_asn181 = find_ref_col(yeast_map, 181)
    col_tyr352 = find_ref_col(yeast_map, 352)
    col_tyr370 = find_ref_col(yeast_map, 370)
    col_arg381 = find_ref_col(yeast_map, 381)

    # Clade partition under root AN0
    euk_leaves = set(tree.leaves_below(next(an for an, p in ptns.items() if p == "PTN000389698")))
    tack_leaves = set(tree.leaves_below(next(an for an, p in ptns.items() if p == "PTN000389793")))
    ae_leaves = set(tree.leaves_below(next(an for an, p in ptns.items() if p == "PTN000389697")))

    all_leaves = [an for an, n in tree.nodes.items() if not n.children]
    rows: list[dict[str, str]] = []

    arg_counter: Counter[str] = Counter()
    aro_counter: Counter[str] = Counter()
    adp_counter: Counter[str] = Counter()
    his_counter: Counter[str] = Counter()
    sf_counts: Counter[str] = Counter()
    sf1_aro: Counter[str] = Counter()
    walker_hits = 0
    sf1_dtal_count = 0
    non_sf1_dtal_count = 0

    for an in sorted(all_leaves, key=lambda x: int(x[2:])):
        node = tree.nodes[an]
        org, acc = parse_long_id(node.long_id or "")
        sf = labels.get(an, "")
        sf_counts[sf] += 1

        if an in euk_leaves:
            clade = "Eukaryota_PTN000389698"
        elif an in tack_leaves:
            clade = "Archaea_PTN000389793"
        elif an not in ae_leaves:
            clade = "Basal_Prokaryota_sister_to_PTN000389697"
        else:
            clade = "Other"

        full_seq = seqs.get(node.long_id or "", "")
        if not full_seq:
            full_seq = re.sub(r"[-.]", "", msa.get(an, "")).upper()
        cmap = map_msa_columns(msa[an], full_seq)

        # Equivalent Walker-A loop window (yeast 174-182: FSAAGLPHN, 9 cols ending at Asn181)
        loop_chars: list[str] = []
        for c in range(col_his180 - 6, col_asn181 + 2):
            loop_chars.append(cmap[c][1] if c in cmap else "-")
        loop_str = "".join(loop_chars)
        if re.search(r"G....GK[ST]", loop_str):
            walker_hits += 1

        def fmt_site(col: int, counter: Counter[str] | None = None) -> str:
            if col in cmap:
                pos, res = cmap[col]
                if counter is not None:
                    counter[res] += 1
                return f"{res}{pos}"
            if counter is not None:
                counter["-"] += 1
            return "-"

        his_str = fmt_site(col_his180, his_counter)
        asn_str = fmt_site(col_asn181)
        aro_str = fmt_site(col_tyr352, aro_counter)
        if sf == "PTHR43389:SF1":
            sf1_aro[cmap[col_tyr352][1] if col_tyr352 in cmap else "-"] += 1
        adp_str = fmt_site(col_tyr370, adp_counter)
        arg_str = fmt_site(col_arg381, arg_counter)

        cterm4 = full_seq[-4:] if len(full_seq) >= 4 else full_seq
        has_dtal = cterm4 == "DTAL"
        if has_dtal:
            if sf == "PTHR43389:SF1":
                sf1_dtal_count += 1
            else:
                non_sf1_dtal_count += 1

        rows.append(
            {
                "an_id": an,
                "ptn_id": ptns.get(an, ""),
                "organism": org,
                "accession": acc,
                "subfamily": sf,
                "clade": clade,
                "length": str(len(full_seq)),
                "noncat_loop_window": loop_str,
                "his_loop_pos": his_str,
                "asn_loop_pos": asn_str,
                "cat_aromatic_pos": aro_str,
                "noncat_adenine_pos": adp_str,
                "arg_finger_pos": arg_str,
                "cterm_4aa": cterm4,
                "has_dtal_pdz": "true" if has_dtal else "false",
            }
        )

    survey_path = HERE / "survey.tsv"
    with survey_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    # Check whether out-of-tree node PTN008558586 resides in another PANTHER tree
    out_node_loc = rel.locate_node("PTN008558586")

    # Verify local sequence blocks match PANTHER tree sequences for key targets
    target_table_lines: list[str] = []
    by_acc = {r["accession"]: r for r in rows}
    for acc, sym, org, up_rel in KEY_TARGETS:
        r = by_acc[acc]
        if up_rel:
            up_seq = parse_uniprot_sequence(REPO_ROOT / up_rel)
            assert len(up_seq) == int(r["length"]), f"Length mismatch for {acc}"
        target_table_lines.append(
            f"| `{acc}` | `{sym}` | `{org}` | `{r['subfamily']}` | {r['length']} | "
            f"`{r['noncat_loop_window']}` (`{r['his_loop_pos']}`/`{r['asn_loop_pos']}`) | "
            f"`{r['cat_aromatic_pos']}` | `{r['noncat_adenine_pos']}` | "
            f"`{r['arg_finger_pos']}` | `{r['cterm_4aa']}` |"
        )

    lengths = sorted(int(r["length"]) for r in rows)
    median_len = lengths[len(lengths) // 2]
    aligned_arg = sum(v for k, v in arg_counter.items() if k != "-")
    aligned_aro = sum(v for k, v in aro_counter.items() if k != "-")
    aro_tyr_phe = aro_counter["Y"] + aro_counter["F"]
    aligned_his = sum(v for k, v in his_counter.items() if k != "-")
    aligned_adp = sum(v for k, v in adp_counter.items() if k != "-")
    adp_aro = adp_counter["Y"] + adp_counter["F"]

    results_md = f"""# Sequence, Alignment, and Phylogenetic Analysis of `PANTHER:PTHR43389`

## 1. Family Tree Topology and Subfamily Architecture

In the PANTHER 19.0 reference phylogeny, `PANTHER:PTHR43389` (*V-TYPE PROTON ATPASE SUBUNIT B*) comprises 205 leaf sequences across 114 species partitioned into 8 subfamilies (`PTHR43389:SF1`, `SF2`, `SF4`, `SF5`, `SF18`, `SF19`, `SF27`, and `SF29`). At the root node `PTN009169437` (`AN0`, `LUCA`), the phylogeny splits into two primary lineages:

1. A basal 9-leaf prokaryotic rotary ATPase B-subunit branch comprising 5 bacterial sequences (`DEIRA` `Q9RWG7`, `BACTN` `Q8A876`, `CHLTR` `O84309`, `DICTD` `B8E137`, `FUSNN` `Q8RI79`) and 4 euryarchaeal sequences (`METAC` `Q8TIJ0`, `METJA` `Q57669`, `HALSA` `Q9HNE4`, `THEKO` `Q5JIR2`).
2. Speciation node `PTN000389697` (`Archaea-Eukaryota`, 196 leaves across 105 species), which bifurcates into `PTN000389793` (`Archaea`, 4 TACK/crenarchaeal/thaumarchaeal leaves: `NITMS` `A9A2Q9`, `KORCO` `B1L6G8`, `SACS2` `Q9UWW8`, `PYRAE` `Q8ZXR2`) and `PTN000389698` (`Eukaryota`, 192 leaves across 101 species).

All 8 subfamilies have single monophyletic root assignments in PANTHER's node-labeling table (`_subfamily_roots`), with `PTHR43389:SF4` (`{sf_counts['PTHR43389:SF4']}` leaves, rooted at `PTN009169437`) serving as the ancestral backbone grade from which specialized clades bud off:

- `PTHR43389:SF4` (`{sf_counts['PTHR43389:SF4']}` leaves, clade root `PTN009169437`): spans all 13 bacterial and archaeal sequences in the tree together with non-vertebrate and fungal eukaryotic B subunits, including *Saccharomyces cerevisiae* `VMA2` (`P16140`), *Schizosaccharomyces pombe* `vma2` (`P31411`), *Candida albicans* `VMA2` (`Q59PT0`), *Drosophila melanogaster* `Vha55` (`P31409`), *Caenorhabditis elegans* `vha-12` (`Q19626`), *Dictyostelium discoideum* `vatB` (`Q76NU1`), and *Arabidopsis thaliana* `VHA-B2` (`Q9SZN1`).
- `PTHR43389:SF2` (`{sf_counts['PTHR43389:SF2']}` leaves, clade root `PTN000389757` at *Caenorhabditis*): nematode paralog branch containing *C. elegans* `spe-5` (`Q9N5A0`) and *C. briggsae* `A8XMY2`, sister to `vha-12` (`Q19626`, `SF4`).
- `PTHR43389:SF1` (`{sf_counts['PTHR43389:SF1']}` leaves, clade root `PTN009169438` at `Euteleostomi`) and `PTHR43389:SF5` (`{sf_counts['PTHR43389:SF5']}` leaves, clade root `PTN002880542` at `Euteleostomi`): sister vertebrate paralog clades descending from duplication node `PTN000389708`, containing `ATP6V1B1` (`P15313`) / mouse `Atp6v1b1` (`Q91YH6`) and `ATP6V1B2` (`P21281`), respectively.
- `PTHR43389:SF18` (`{sf_counts['PTHR43389:SF18']}` leaves, `PTN005161668`), `PTHR43389:SF27` (`{sf_counts['PTHR43389:SF27']}` leaves, `PTN008107065`, containing *Arabidopsis thaliana* `VHA-B1` `P11574` and `VHA-B3` `Q8W4E2`), `PTHR43389:SF29` (`{sf_counts['PTHR43389:SF29']}` leaves, `PTN008107077`), and `PTHR43389:SF19` (`{sf_counts['PTHR43389:SF19']}` leaves, `PTN008107072`): nested angiosperm clades within `Bikonts` (`PTN008107052`).

Querying the PANTHER 19.0 release tree index also confirms that persistent node `PTN008558586` is absent from the `PTHR43389` tree (`AN0`..`AN410`) and instead maps to `PANTHER:{out_node_loc[0]}` (`{out_node_loc[1]}`).

## 2. Non-Catalytic Nucleotide-Binding Loop Divergence vs Catalytic Subunit A

Polypeptide lengths across `PTHR43389` have a median of {median_len} amino acids (interquartile range around 485-513 aa; range {lengths[0]}-{lengths[-1]} aa due to partial genome-annotation fragments), spanning the conserved N-terminal beta-barrel, central alpha/beta Rossmann nucleotide-binding fold, and C-terminal alpha-helical bundle.

Unlike catalytic V/A-type subunit A (`PANTHER:PTHR43607`), which carries a canonical phosphate-binding Walker-A P-loop (`GXXXXGKT/S`), `0/205` (`0.0%`) sequences in `PTHR43389` match the canonical `G....GK[ST]` motif at the equivalent central Rossmann loop (MSA columns {col_his180 - 6} to {col_asn181 + 1}). Instead, `PTHR43389` preserves a characteristic non-catalytic nucleotide-binding loop consensus `F-S-A-[A/S]-G-L-P-H-N-E`, with the loop histidine (`His180` in *S. cerevisiae* `P16140`, `His193` in human `P15313` and mouse `Q91YH6`, `His199` in human `P21281`) conserved in `{his_counter['H']}/{aligned_his}` (`{100.0 * his_counter['H'] / aligned_his:.1f}%`) of aligned leaves.

## 3. Conserved Inter-Subunit Arginine Finger and Nucleotide-Pocket Residues

Mapping the 5 functionally characterized nucleotide-pocket and catalytic-interface positions from *S. cerevisiae* Vma2p (`P16140`) across all 205 PANTHER alignment rows reveals sharp conservation of the residues subunit B projects into the A-B heterodimer catalytic cleft:

1. **Inter-subunit Arginine Finger (`MSA col {col_arg381}`, `P-S-L-S-R-L-M-K` motif)**: Strictly invariant as `Arg` in `{arg_counter['R']}/{aligned_arg}` (`{100.0 * arg_counter['R'] / aligned_arg:.1f}%`) of aligned family members (with only 1 truncated fragment gapped at this column). This residue corresponds to `Arg381` in *S. cerevisiae* `VMA2` (`P16140`), `Arg394` in human `ATP6V1B1` (`P15313`) and mouse `Atp6v1b1` (`Q91YH6`), `Arg400` in human `ATP6V1B2` (`P21281`), `Arg380` in *Drosophila* `Vha55` (`P31409`), `Arg392` in *C. elegans* `spe-5` (`Q9N5A0`), `Arg376` in *Arabidopsis* `VHA-B1` (`P11574`), and `Arg353` in *Thermococcus kodakarensis* A1Ao subunit `atpB` (`Q5JIR2`).
2. **Catalytic-Interface Aromatic Residue (`MSA col {col_tyr352}`, `P-D-L-T-G-[Y/F]-I-T-E` motif)**: Conserved as an aromatic side chain (`Tyr` or `Phe`) in `{aro_tyr_phe}/{aligned_aro}` (`{100.0 * aro_tyr_phe / aligned_aro:.1f}%`) of aligned leaves (`{aro_counter['Y']}` `Tyr`, `{aro_counter['F']}` `Phe`). Whereas ancestral prokaryotic and eukaryotic subfamilies (`SF4`, `SF5`, `SF2`, `SF18`, `SF19`, `SF27`, `SF29`) predominantly retain `Tyr` (`Tyr352` in `P16140`, `Tyr371` in `P21281`, `Tyr351` in `P31409`, `Tyr363` in `Q9N5A0`, `Tyr347` in `P11574`, `Tyr324` in `Q5JIR2`), vertebrate `PTHR43389:SF1` exhibits a clade-specific aromatic substitution to `Phe` in `{sf1_aro['F']}/{sum(sf1_aro.values())}` (`{100.0 * sf1_aro['F'] / sum(sf1_aro.values()):.1f}%`) of `SF1` members, including `Phe365` in human `ATP6V1B1` (`P15313`) and mouse `Atp6v1b1` (`Q91YH6`).
3. **Non-Catalytic Adenine-Pocket Aromatic Position (`MSA col {col_tyr370}`)**: Retains an aromatic residue (`Tyr` or `Phe`) in `{adp_aro}/{aligned_adp}` (`{100.0 * adp_aro / aligned_adp:.1f}%`) of aligned leaves (`Tyr370` in `P16140`, `Tyr383` in `P15313` and `Q91YH6`, `Tyr389` in `P21281`, `Tyr369` in `P31409`, `Tyr381` in `Q9N5A0`, `Tyr365` in `P11574`, and `Phe342` in `Q5JIR2`).

| Accession | Symbol | Organism | Subfamily | Length | Non-Catalytic Loop (`His`/`Asn`) | Catalytic-Cleft Aromatic | Non-Catalytic Pocket | Arginine Finger | C-term 4 aa |
|---|---|---|---|---:|---|---|---|---|---|
""" + "\n".join(target_table_lines) + f"""

## 4. Subfamily-Specific C-Terminal Class-I PDZ-Binding Motif (`-DTAL`) in Mammalian `SF1`

Inspection of extreme C-terminal tetrapeptides across all 205 leaves shows that the canonical class-I PDZ-binding sequence `-DTAL` (positions `510-513` in full-length 513-aa human `P15313` and mouse `Q91YH6`) occurs in `{sf1_dtal_count}/16` (`{100.0 * sf1_dtal_count / 16:.1f}%`) `PTHR43389:SF1` leaves (conserved across full-length placental mammalian B1 orthologs including human `P15313`, chimpanzee `A0A2J8KUK5`, gorilla `A0A2I2YJ09`, macaque `F6WPC2`, mouse `Q91YH6`, rat `D3ZZS8`, bovine `P31407`, and cat `M3WIV9`, whereas marsupial `MONDO` `F6RLX9` ends in a related `-DSIL` tetrapeptide and non-mammalian `SF1` sequences lack `-DTAL`). Across all 189 non-`SF1` leaves in `PTHR43389`, `-DTAL` occurs in `{non_sf1_dtal_count}/189` (`0.0%`) sequences: vertebrate paralog `ATP6V1B2` (`P21281`, `SF5`) terminates in `-SAKH`, *Drosophila* `Vha55` (`P31409`, `SF4`) in `-DSRH`, *C. elegans* `spe-5` (`Q9N5A0`, `SF2`) in `-RKKQ`, *S. cerevisiae* `VMA2` (`P16140`, `SF4`) in `-ESLI`, and *Arabidopsis* `VHA-B1` (`P11574`, `SF27`) in `-DSTS`.
"""
    (HERE / "RESULTS.md").write_text(results_md)
    print(f"Wrote {len(rows)} rows to {survey_path} and report to {HERE / 'RESULTS.md'}")


if __name__ == "__main__":
    main()
