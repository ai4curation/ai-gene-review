"""Report one-based inclusive codon and exact peptide coordinates."""
import argparse
import csv
from pathlib import Path

from Bio import Align, SeqIO


def map_codon(coding_fasta, reference_fasta, cds_start, codon):
    coding = SeqIO.read(coding_fasta, "fasta")
    reference = SeqIO.read(reference_fasta, "fasta")
    start = cds_start - 1 + 3 * (codon - 1)
    aligner = Align.PairwiseAligner(
        mode="local", match_score=2, mismatch_score=-3,
        open_gap_score=-8, extend_gap_score=-1,
    )
    alignment = aligner.align(coding.seq, reference.seq)[0]
    for (left, right), (ref_left, ref_right) in zip(*alignment.aligned):
        print(f"block\t{coding.id}\t{left + 1}-{right}\t{reference.id}\t{ref_left + 1}-{ref_right}")
        if left <= start and start + 3 <= right:
            ref_start = ref_left + start - left
            print(f"codon {codon}\t{coding.id}\t{start + 1}-{start + 3}\t{coding.seq[start:start + 3]}")
            print(f"codon {codon}\t{reference.id}\t{ref_start + 1}-{ref_start + 3}\t{reference.seq[ref_start:ref_start + 3]}")


def map_peptides(psm_path, protein_paths):
    proteins = [SeqIO.read(path, "swiss") for path in protein_paths]
    with psm_path.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            peptide = row["sequence"]
            for protein in proteins:
                matches = [f"{i + 1}-{i + len(peptide)}" for i in range(len(protein))
                           if protein.seq.startswith(peptide, i)]
                print(f"scan {row['scan']}\t{peptide}\t{protein.id}\t{','.join(matches) or 'no match'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coding", type=Path, required=True)
    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--cds-start", type=int, required=True)
    parser.add_argument("--codon", type=int, required=True)
    parser.add_argument("--psms", type=Path, required=True)
    parser.add_argument("--proteins", nargs="+", type=Path, required=True)
    args = parser.parse_args()
    map_codon(args.coding, args.reference, args.cds_start, args.codon)
    map_peptides(args.psms, args.proteins)
