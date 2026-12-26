"""Compare the deposited Sal-1 and 3D7 Trm5 N termini (UniProt sequence version 1)."""

import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pf_fasta", type=Path, help="UniProtKB C0H537 FASTA")
    args = parser.parse_args()
    pf = SeqIO.read(args.pf_fasta, "fasta")
    if pf.id.split("|")[1] != "C0H537" or "SV=1" not in pf.description:
        parser.error("Expected C0H537 sequence version 1")
    gene_dir = Path(__file__).resolve().parents[1]
    text = (gene_dir / "PVX_099140-uniprot.txt").read_text()
    seq = text.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//", 1)[0]
    pv = "".join(seq.split())
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-11, extend_gap_score=-1)
    alignment = aligner.align(str(pf.seq), pv)[0]
    print("# Comparison of the deposited Trm5 N termini\n")
    for name, sequence in [(pf.id.split("|")[1], str(pf.seq)), ("A5K6L0", pv)]:
        count = sum(residue in "AVILMFWY" for residue in sequence[:20])
        print(f"{name} has {count}/20 hydrophobic residues (AVILMFWY) in its N-terminal 20 residues.")
    (pf_start, _), (pv_start, _) = (blocks[0] for blocks in alignment.aligned)
    print(f"The highest-scoring local alignment starts at 3D7 residue {pf_start + 1} and Sal-1 residue {pv_start + 1} (one-based).")


if __name__ == "__main__":
    main()
