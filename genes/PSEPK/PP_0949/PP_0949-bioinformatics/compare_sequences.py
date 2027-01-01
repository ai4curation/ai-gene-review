"""Align the KT2440 protein to the two experimentally tested RapZ-family proteins."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ecoli", type=Path, help="P0A894 UniProt flat file")
    parser.add_argument("bacillus", type=Path, help="O06973 UniProt flat file")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_0949-uniprot.txt", "swiss")
    assert (target.id, target.annotations["sequence_version"]) == ("Q88PA1", 1)
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-11, extend_gap_score=-1)
    for path, accession in [(args.ecoli, "P0A894"), (args.bacillus, "O06973")]:
        donor = SeqIO.read(path, "swiss")
        assert (donor.id, donor.annotations["sequence_version"]) == (accession, 1)
        alignment = aligner.align(target.seq, donor.seq)[0]
        pairs = [(int(i), int(j)) for i, j in alignment.indices.T if i >= 0 and j >= 0]
        to_donor = dict(pairs)
        to_target = {j: i for i, j in pairs}
        print(f"{accession}: {alignment.counts().identities}/{alignment.length} identical columns")
        for start, stop in [(8, 15), (60, 63)]:
            positions = [to_donor[i] for i in range(start - 1, stop)]
            assert positions == list(range(positions[0], positions[-1] + 1))
            print(f"Q88PA1 {start}-{stop} {target.seq[start-1:stop]} => "
                  f"{accession} {positions[0]+1}-{positions[-1]+1} {donor.seq[positions[0]:positions[-1]+1]}")
        if accession == "P0A894":
            for site in [270, 281, 282, 283]:
                i = to_target.get(site - 1)
                match = "gap" if i is None else f"{target.seq[i]}{i + 1}"
                print(f"P0A894 {donor.seq[site-1]}{site} => Q88PA1 {match}")


if __name__ == "__main__":
    main()
