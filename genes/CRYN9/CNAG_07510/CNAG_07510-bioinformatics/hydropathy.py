"""Report clusters of strongly hydrophobic 19-residue windows in the H99 sequence."""

from itertools import groupby
from pathlib import Path

from Bio.SeqUtils.ProtParamData import kd


def main():
    record = Path(__file__).resolve().parents[1] / "CNAG_07510-uniprot.txt"
    sequence_block = record.read_text().split("SQ   SEQUENCE", 1)[1].split("\n", 1)[1]
    sequence = "".join(sequence_block.split("//", 1)[0].split())
    size = 19
    means = [
        sum(kd[residue] for residue in sequence[start:start + size]) / size
        for start in range(len(sequence) - size + 1)
    ]
    for strong, starts in groupby(range(len(means)), key=lambda index: means[index] >= 2.0):
        if strong:
            run = list(starts)
            peak = max(run, key=means.__getitem__)
            print(f"Cluster {run[0] + 1}-{run[-1] + size}; "
                  f"peak {peak + 1}-{peak + size}, mean {means[peak]:.2f}")


if __name__ == "__main__":
    main()
