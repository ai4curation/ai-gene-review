"""Compare CCDC167-family hydrophobic segments in the PANTHER 19 reference sequences."""
from Bio.SeqUtils.ProtParamData import kd

from ai_gene_review.etl.panther_release import PantherRelease


def peak(sequence, first_start=0):
    """Return the strongest 19-residue window and its one-based coordinates."""
    starts = range(first_start, len(sequence) - 18)
    start = max(starts, key=lambda i: sum(kd[aa] for aa in sequence[i:i + 19]))
    segment = sequence[start:start + 19]
    score = sum(kd[aa] for aa in segment) / len(segment)
    return f"{start + 1}-{start + 19}\t{score:.2f}\t{segment}"


if __name__ == "__main__":
    sequences = PantherRelease().sequences("PTHR31759")
    print("PANTHER leaf\tlength\twhole-chain peak\tmean KD\tsequence\tC-terminal peak\tmean KD\tsequence")
    for leaf, sequence in sorted(sequences.items()):
        tail = max(0, len(sequence) - 36)
        print(f"{leaf}\t{len(sequence)}\t{peak(sequence)}\t{peak(sequence, tail)}")
