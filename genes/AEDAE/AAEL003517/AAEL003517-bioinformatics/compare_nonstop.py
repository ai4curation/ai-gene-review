"""Compare the mosquito protein with reviewed fly Nonstop and human USP22."""
import hashlib
from urllib.request import urlopen

from Bio.Align import PairwiseAligner, substitution_matrices


def get_sequence(accession):
    with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", timeout=30) as response:
        lines = response.read().decode("ascii").splitlines()
    return "".join(lines[1:])


def main():
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    mosquito = "A0A1S4F4V1"
    target = get_sequence(mosquito)
    print(f"{mosquito} sequence SHA256 {hashlib.sha256(target.encode()).hexdigest()}")
    for donor in ("Q9VVR1", "Q9UPT9"):
        comparator = get_sequence(donor)
        print(f"{donor} sequence SHA256 {hashlib.sha256(comparator.encode()).hexdigest()}")
        alignment = aligner.align(target, comparator)[0]
        pairs = [(a, b) for a, b in zip(alignment[0], alignment[1]) if "-" not in (a, b)]
        identical = sum(a == b for a, b in pairs)
        print(f"{mosquito} and {donor} share {identical} identical residues in {len(pairs)} aligned residue pairs.")
        positions = alignment.indices
        for position in (167, 492):
            column = next(i for i, value in enumerate(positions[0]) if value == position - 1)
            other = positions[1, column]
            if other == -1:
                raise ValueError(f"Gap at {donor} opposite {mosquito} position {position}")
            print(f"{mosquito} {target[position - 1]}{position} aligns to {donor} {comparator[other]}{other + 1}.")


if __name__ == "__main__":
    main()
