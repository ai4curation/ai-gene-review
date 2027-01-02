"""Compare KT2440 RF3 to the PANTHER leaf and the experimentally studied E. coli ortholog."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ecoli", type=Path, help="UniSave P0A7I4, entry version 156")
    parser.add_argument("pao1", type=Path, help="UniSave Q9HXB0, entry version 135")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "prfC-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    for path, accession in [(args.ecoli, "P0A7I4"), (args.pao1, "Q9HXB0")]:
        donor = SeqIO.read(path, "swiss")
        if (target.id, donor.id) != ("Q88PH8", accession):
            raise ValueError(f"Expected KT2440 Q88PH8 and {accession}")
        alignment = aligner.align(target.seq, donor.seq)[0]
        counts = alignment.counts()
        print(f"{target.id} vs {accession}: {counts.identities}/{counts.identities + counts.mismatches} paired residues identical")
        for feature in target.features:
            if feature.type != "BINDING" or feature.qualifiers.get("ligand") != "GTP":
                continue
            start, end = int(feature.location.start), int(feature.location.end)
            columns = alignment.inverse_indices[0][start:end]
            positions = alignment.indices[1][columns]
            residues = "".join(str(donor.seq[i]) if i >= 0 else "-" for i in positions)
            print(f"  target {start + 1}-{end} {target.seq[start:end]} | {accession} {residues}")


if __name__ == "__main__":
    main()
