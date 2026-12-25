"""Compare mosquito Drm to the four fly Odd-skipped-family proteins."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    folder = Path(__file__).resolve().parent
    mosquito = SeqIO.read(folder.parent / "drm-uniprot.txt", "swiss").seq
    aligner = Align.PairwiseAligner(mode="local")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print("Fly protein\tLength\tMosquito span\tFly span\tIdentities/columns\tScore")
    for fly in SeqIO.parse(folder / "fly_paralogs.fasta", "fasta"):
        alignment = aligner.align(mosquito, fly.seq)[0]
        query_bounds, fly_bounds = alignment.coordinates
        print(
            f"{fly.id}\t{len(fly.seq)}\t{query_bounds[0]+1}-{query_bounds[-1]}\t"
            f"{fly_bounds[0]+1}-{fly_bounds[-1]}\t"
            f"{alignment.counts().identities}/{alignment.length}\t{alignment.score:g}"
        )
        if fly.id == "Q9VQS6":
            if len(mosquito) != len(fly.seq):
                raise ValueError("Drm protein lengths differ; inspect coordinates before comparing fingers")
            for first, last in ((1, len(mosquito)), (26, 48), (55, 75)):
                pairs = zip(mosquito[first-1:last], fly.seq[first-1:last])
                identical = sum(a == b for a, b in pairs)
                print(f"  Drm ungapped residues {first}-{last}: {identical}/{last-first+1}")


if __name__ == "__main__":
    main()
