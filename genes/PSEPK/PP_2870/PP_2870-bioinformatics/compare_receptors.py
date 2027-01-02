"""Compare PP_2870 to ligand-tested bacterial solute-binding proteins."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def compare(accession, version, sites, query, aligner):
    with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=45) as stream:
        reference = SeqIO.read(StringIO(stream.read().decode()), "swiss")
    assert reference.id == accession and reference.annotations["sequence_version"] == version
    alignment = aligner.align(reference.seq, query.seq)[0]
    print(f"{accession}.{version}: {alignment.counts().identities}/{alignment.length} identical")
    positions = {i + 1: j + 1 for i, j in alignment.indices.T if i >= 0 and j >= 0}
    for residue, pos in sites:
        assert reference.seq[pos - 1] == residue
        target = positions.get(pos)
        match = f"{query.seq[target - 1]}{target}" if target else "gap"
        print(f"  {residue}{pos} -> {match}")


def main():
    query = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_2870-uniprot.txt", "swiss")
    assert query.id == "Q88IX9" and query.annotations["sequence_version"] == 2
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    hat_sites = list(zip("WFDVFRYNY", (33, 37, 86, 135, 240, 243, 265, 267, 303), strict=True))
    pot_sites = list(zip("WSEWDD", (37, 85, 185, 244, 247, 278), strict=True))
    for accession, version, sites in [("A0AA36XLZ6", 1, hat_sites), ("Q89F76", 1, []),
                                      ("Q6N0W2", 1, []), ("P31133", 3, pot_sites), ("P0AFK9", 1, [])]:
        compare(accession, version, sites, query, aligner)


if __name__ == "__main__":
    main()
