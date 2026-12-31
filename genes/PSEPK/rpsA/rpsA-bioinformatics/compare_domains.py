"""Compare the six S1 repeats with the two experimental orthologs."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donors", nargs=2, type=Path, help="P0AG67 and Q9HZ71 UniProt text records")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsA-uniprot.txt", "swiss")
    assert target.id == "Q88M03"
    domains = [f.location for f in target.features if f.type == "DOMAIN" and "S1 motif" in f.qualifiers["note"]]
    assert len(domains) == 6
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for filename, accession in zip(args.donors, ("P0AG67", "Q9HZ71")):
        donor = SeqIO.read(filename, "swiss")
        assert donor.id == accession
        alignment = aligner.align(target.seq, donor.seq)[0]
        pairs = {i: j for i, j in alignment.indices.T if min(i, j) >= 0}
        values = []
        for domain in domains:
            positions = [i for i in range(int(domain.start), int(domain.end)) if i in pairs]
            matches = sum(target.seq[i] == donor.seq[pairs[i]] for i in positions)
            values.append(f"{matches}/{len(positions)}")
        print(f"Q88M03 versus {accession}, identities per aligned position in S1 repeats 1–6: {', '.join(values)}.")


if __name__ == "__main__":
    main()
