"""Compare UniProt sequence version 1 of E. coli P67080 and KT2440 Q88CT6."""

import argparse
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def sequence(path, accession):
    record = SeqIO.read(path, "swiss")
    if record.id != accession or record.annotations["sequence_version"] != 1:
        raise ValueError(f"Expected {accession} sequence version 1")
    return str(record.seq)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ecoli_record")
    parser.add_argument("kt2440_record")
    args = parser.parse_args()
    donor = sequence(args.ecoli_record, "P67080")
    target = sequence(args.kt2440_record, "Q88CT6")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(donor, target)[0]
    pairs = [(int(i), int(j)) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    matches = sum(donor[i] == target[j] for i, j in pairs)
    print(f"P67080 and Q88CT6 share {matches} identical residues in {len(pairs)} aligned residue pairs.")
    print(f"The alignment covers {len(pairs)} of {len(target)} KT2440 residues and {len(pairs)} of {len(donor)} E. coli residues.")
    i = 35
    j = dict(pairs)[i]
    print(f"E. coli {donor[i]}{i+1} aligns to KT2440 {target[j]}{j+1}.")
    print(f"The local nine-residue sequences are {donor[i-4:i+5]} in E. coli and {target[j-4:j+5]} in KT2440.")
