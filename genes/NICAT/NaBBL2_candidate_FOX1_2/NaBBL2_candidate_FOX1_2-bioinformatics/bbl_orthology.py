#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython>=1.85", "requests>=2.31"]
# ///
"""Place the five N. attenuata BBL/FOX candidates against the characterised
Nicotiana tabacum BBLs and other characterised BBE-like enzymes.

What it does (all from primary sequence, nothing hardcoded):

1. Fetches protein sequences from the UniProt REST API.
2. Computes an all-by-all percent-identity matrix from global pairwise
   alignments (BLOSUM62, open -11, extend -1); identity is
   identical_columns / aligned_length_without_terminal_gaps.
3. For every N. attenuata candidate, reports its best-matching reference and
   its identity to each characterised tobacco BBL.
4. Builds a neighbour-joining tree from (100 - identity)/100 distances.
5. Reports the residue aligned to the two covalent FAD-attachment residues of
   Eschscholzia californica reticuline oxidase (BBE, P30986): the positions are
   taken from the UniProt MOD_RES/CROSSLNK-style numbering used in the
   literature (His104, Cys166) and the script PRINTS the residue actually found
   at those positions in P30986 so the anchor can be checked.

Run: uv run --script bbl_orthology.py > bbl_orthology.out
"""

from __future__ import annotations

import sys
from io import StringIO

import requests
from Bio import Phylo, SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor

# accession -> short label. Groups:
#   NICAT   : the five reviewed Nicotiana attenuata candidates
#   TOBAC   : the characterised/curated N. tabacum BBLs (Swiss-Prot)
#   OTHER   : characterised BBE-like enzymes from elsewhere in PTHR32448
PROTEINS = [
    ("A0A1J6JGR6", "NaFOX1_0 (NICAT)"),
    ("A0A1J6KPK0", "NaFOX1_2 (NICAT)"),
    ("A0A1J6KZ94", "NaFOX1_4 (NICAT)"),
    ("A0A314LBC4", "NaFOX2_2 (NICAT)"),
    ("A0A1J6KAK0", "NaFOX2_4 (NICAT)"),
    ("F1T160", "NtBBLa (TOBAC)"),
    ("A7WPL6", "NtBBLb (TOBAC)"),
    ("F1T161", "NtBBLc1 (TOBAC)"),
    ("A0A1S3ZQ17", "NtBBLc2 (TOBAC)"),
    ("A0A1S3YTK9", "NtBBLd1 (TOBAC)"),
    ("A0A1S4CPU8", "NtBBLd2 (TOBAC)"),
    ("A0A1S3ZKS9", "NtOLADO (TOBAC)"),
    ("P30986", "EcBBE reticuline oxidase (OTHER)"),
    ("Q8GTB6", "CsTHCAS (OTHER)"),
    ("A0A2S1XB67", "CrASO (OTHER)"),
    ("O64743", "AtBBE-like15 monolignol oxidoreductase (OTHER)"),
    ("Q9FZC4", "AtBBE-like3 = AtFOX1 (OTHER)"),
    ("Q9FZC5", "AtBBE-like4 = AtFOX2 (OTHER)"),
    ("Q9SUC6", "AtBBE-like22 = AtFAD-OXR (OTHER)"),
]

NICAT = [a for a, lab in PROTEINS if "(NICAT)" in lab]
TOBAC_BBL = [a for a, lab in PROTEINS if lab.startswith("NtBBL")]
BBE_ANCHOR = "P30986"
BBE_FAD_SITES = [104, 166]  # His104 / Cys166 bicovalent FAD attachment (1-based)


def fetch(accessions: list[str]) -> dict[str, str]:
    seqs: dict[str, str] = {}
    for acc in accessions:
        url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
        resp = requests.get(url, timeout=60)
        resp.raise_for_status()
        record = next(SeqIO.parse(StringIO(resp.text), "fasta"))
        seqs[acc] = str(record.seq)
    return seqs


def make_aligner() -> PairwiseAligner:
    aligner = PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    aligner.mode = "global"
    aligner.end_gap_score = 0.0
    return aligner


def identity(aligner: PairwiseAligner, a: str, b: str) -> tuple[float, object]:
    aln = aligner.align(a, b)[0]
    top, bottom = aln[0], aln[1]
    # trim terminal gaps from the identity denominator
    start, end = 0, len(top)
    while start < end and (top[start] == "-" or bottom[start] == "-"):
        start += 1
    while end > start and (top[end - 1] == "-" or bottom[end - 1] == "-"):
        end -= 1
    span_t, span_b = top[start:end], bottom[start:end]
    ident = sum(1 for x, y in zip(span_t, span_b) if x == y and x != "-")
    return 100.0 * ident / max(1, len(span_t)), aln


def mapped_residue(aligner: PairwiseAligner, anchor: str, other: str, pos: int) -> str:
    """Residue of `other` aligned to 1-based `pos` of `anchor`."""
    aln = aligner.align(anchor, other)[0]
    top, bottom = aln[0], aln[1]
    idx = 0
    for col_t, col_b in zip(top, bottom):
        if col_t != "-":
            idx += 1
            if idx == pos:
                return col_b if col_b != "-" else "-"
    return "?"


def main() -> int:
    labels = dict(PROTEINS)
    order = [a for a, _ in PROTEINS]
    print("# BBL / BBE-like orthology check for the NICAT PTHR32448 candidates")
    print("# sequences: UniProt REST (rest.uniprot.org), fetched at run time")
    seqs = fetch(order)
    for acc in order:
        print(f"#   {acc}\t{len(seqs[acc])} aa\t{labels[acc]}")
    aligner = make_aligner()

    print("\n## FAD attachment anchor check")
    anchor_seq = seqs[BBE_ANCHOR]
    for pos in BBE_FAD_SITES:
        print(f"P30986 position {pos} is {anchor_seq[pos - 1]}")

    print("\n## Residues aligned to P30986 His104 / Cys166")
    print("accession\tlabel\tHis104\tCys166")
    for acc in order:
        if acc == BBE_ANCHOR:
            r = [anchor_seq[p - 1] for p in BBE_FAD_SITES]
        else:
            r = [mapped_residue(aligner, anchor_seq, seqs[acc], p) for p in BBE_FAD_SITES]
        print(f"{acc}\t{labels[acc]}\t{r[0]}\t{r[1]}")

    print("\n## Percent identity matrix (global, BLOSUM62)")
    ident: dict[tuple[str, str], float] = {}
    for i, a in enumerate(order):
        for b in order[i:]:
            if a == b:
                ident[(a, b)] = 100.0
            else:
                val, _ = identity(aligner, seqs[a], seqs[b])
                ident[(a, b)] = val
            ident[(b, a)] = ident[(a, b)]
    print("\t" + "\t".join(order))
    for a in order:
        print(a + "\t" + "\t".join(f"{ident[(a, b)]:.1f}" for b in order))

    print("\n## Identity of each NICAT candidate to the characterised tobacco BBLs")
    print("candidate\t" + "\t".join(labels[t] for t in TOBAC_BBL) + "\tbest overall match")
    for acc in NICAT:
        row = [f"{ident[(acc, t)]:.1f}" for t in TOBAC_BBL]
        best = max((b for b in order if b != acc), key=lambda b: ident[(acc, b)])
        print(f"{labels[acc]}\t" + "\t".join(row) + f"\t{labels[best]} {ident[(acc, best)]:.1f}%")

    print("\n## Best NICAT match for each characterised tobacco BBL")
    for t in TOBAC_BBL:
        best = max(NICAT, key=lambda c: ident[(t, c)])
        print(f"{labels[t]}\t-> {labels[best]} {ident[(t, best)]:.1f}%")

    print("\n## Neighbour-joining tree from (100 - identity)/100")
    names = [labels[a].replace(" ", "_") for a in order]
    lower = []
    for i, a in enumerate(order):
        lower.append([(100.0 - ident[(a, b)]) / 100.0 for b in order[: i + 1]])
    dm = DistanceMatrix(names=names, matrix=lower)
    tree = DistanceTreeConstructor().nj(dm)
    tree.root_at_midpoint()
    Phylo.draw_ascii(tree, file=sys.stdout, column_width=90)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
