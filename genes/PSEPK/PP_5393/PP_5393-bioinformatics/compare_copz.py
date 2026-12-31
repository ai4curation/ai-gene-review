"""Map the tested Bacillus CopZ cysteines to two KT2440 HMA proteins."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def archived_sequence(accession, version):
    url = f"https://rest.uniprot.org/unisave/{accession}?format=txt&versions={version}"
    with urlopen(url, timeout=30) as response:
        return str(SeqIO.read(StringIO(response.read().decode()), "swiss").seq)


def comparison(reference, target, locus):
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    alignment = aligner.align(reference, target)[0]
    paired = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    identities = sum(reference[i] == target[j] for i, j in paired)
    print(f"{locus}: {len(target)} residues, {identities}/{len(paired)} aligned pairs identical.")
    mapping = dict(paired)
    for position in (13, 16):
        assert reference[position - 1] == "C"
        j = mapping.get(position - 1)
        match = "gap" if j is None else f"{target[j]}{j + 1}"
        print(f"B. subtilis CopZ C{position} -> {locus} {match}")


if __name__ == "__main__":
    reference = archived_sequence("O32221", 153)
    path = Path(__file__).resolve().parents[1] / "PP_5393-uniprot.txt"
    comparison(reference, str(SeqIO.read(path, "swiss").seq), "PP_5393")
    comparison(reference, archived_sequence("Q88QA6", 112), "PP_0588")
