"""Compare KT2440 SmpB with its two reference proteins from UniSave."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, help="directory with P0A832.txt and Q9HV40.txt")
    args = parser.parse_args()
    query = SeqIO.read(Path(__file__).resolve().parents[1] / "smpB-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print("query\tdonor\tquery_length\tdonor_length\tpaired\tidentical")
    for accession in ("P0A832", "Q9HV40"):
        donor = SeqIO.read(args.records / f"{accession}.txt", "swiss")
        if donor.id != accession or query.id != "Q88DT6":
            raise ValueError(f"Unexpected accession for {query.id} or {donor.id}")
        alignment = aligner.align(query.seq, donor.seq)[0]
        counts = alignment.counts()
        print(query.id, donor.id, len(query), len(donor), counts.identities + counts.mismatches,
              counts.identities, sep="\t")


if __name__ == "__main__":
    main()
