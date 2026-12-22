"""Compare KT2440 PP_3223 with two ligand-characterized E. coli receptors."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("oppa", type=Path, help="UniProtKB P23843 flat file")
    parser.add_argument("nika", type=Path, help="UniProtKB P33590 flat file")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_3223-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(
        mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-11, extend_gap_score=-1,
    )
    print("comparator\tidentities/columns\ttarget span\tcomparator span\tscore")
    for accession, path in [("P23843", args.oppa), ("P33590", args.nika)]:
        donor = SeqIO.read(path, "swiss")
        if donor.id != accession:
            parser.error(f"Expected {accession} in {path}, found {donor.id}")
        alignment = aligner.align(target.seq, donor.seq)[0]
        spans = [
            f"{positions[0] + 1}-{positions[-1]}/{length}"
            for positions, length in zip(alignment.coordinates, [len(target), len(donor)])
        ]
        print(accession, f"{alignment.counts().identities}/{alignment.shape[1]}",
              *spans, f"{alignment.score:g}", sep="\t")


if __name__ == "__main__":
    main()
