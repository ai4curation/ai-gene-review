"""Compare KT2440 CobW with the assayed SB1003 protein and the annotated PAO1 ortholog."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SwissProt
from Bio.Align import substitution_matrices


def main():
    target_path = Path(__file__).resolve().parents[1] / "cobW-uniprot.txt"
    with target_path.open() as stream:
        target = SwissProt.read(stream)
    assert target.accessions[0] == "Q88H57" and target.sequence_update[1] == 1
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for accession, version in [("D5AV10", 71), ("Q9HZQ2", 133)]:
        url = f"https://rest.uniprot.org/unisave/{accession}?versions={version}&format=txt"
        with urlopen(url, timeout=45) as response:
            donor = SwissProt.read(StringIO(response.read().decode()))
        for record in (target, donor):
            assert ("NCBIfam", "TIGR02475") in {r[:2] for r in record.cross_references}
        assert donor.accessions[0] == accession and donor.annotation_update[1] == version
        alignment = aligner.align(target.sequence, donor.sequence)[0]
        pairs = {int(i): int(j) for i, j in alignment.indices.T if min(i, j) >= 0}
        matches = sum(target.sequence[i] == donor.sequence[j] for i, j in pairs.items())
        print(f"Q88H57 and {accession} share {matches} identities across {len(pairs)} paired residues "
              f"({len(target.sequence)} and {len(donor.sequence)} residues, respectively).")
        for first, last in [(14, 21), (76, 79)]:
            mapped = [pairs[i] for i in range(first - 1, last)]
            assert mapped == list(range(mapped[0], mapped[0] + len(mapped)))
            print(f"Q88H57 {first}–{last} ({target.sequence[first-1:last]}) aligns to {accession} "
                  f"{mapped[0]+1}–{mapped[-1]+1} ({donor.sequence[mapped[0]:mapped[-1]+1]}).")


if __name__ == "__main__":
    main()
