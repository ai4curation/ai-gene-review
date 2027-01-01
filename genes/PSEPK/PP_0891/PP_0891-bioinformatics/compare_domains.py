"""Compare mature YceI-family sequences using UniProtKB sequence versions."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def sequence(accession, start, version):
    if accession == "Q88PF9":
        text = (Path(__file__).resolve().parents[1] / "PP_0891-uniprot.txt").read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=30) as source:
            text = source.read().decode()
    record = SeqIO.read(StringIO(text), "swiss")
    if record.annotations["sequence_version"] != version:
        raise ValueError(f"Sequence version changed for {accession}")
    return record.seq[start - 1:]


def main():
    # Remove annotated signal sequences. TT1927b was crystallized full length.
    proteins = {acc: sequence(acc, first, version) for acc, first, version in [
        ("Q88PF9", 22, 1), ("Q88D47", 24, 2), ("P0A8X2", 23, 1), ("P83815", 1, 1)
    ]}
    aligner = Align.PairwiseAligner(mode="global",
                                    substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    print("query\treference\tidentities\tpaired_residues\talignment_columns")
    for query in ("Q88PF9", "Q88D47"):
        for reference in ("P0A8X2", "P83815"):
            alignment = aligner.align(proteins[query], proteins[reference])[0]
            paired = int((alignment.indices >= 0).all(axis=0).sum())
            print(query, reference, alignment.counts().identities, paired, alignment.length, sep="\t")


if __name__ == "__main__":
    main()
