"""Compare full precursor sequences for KT2440 PotF homologs and tested receptors."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

TARGET = "Q88PH7"
KT2440 = (TARGET, "Q88I54", "Q88G80", "Q88C42")
REFERENCES = ("P31133", "P0AFK9", "Q9KU25")


def read_sequence(accession):
    if accession == TARGET:
        text = (Path(__file__).resolve().parents[1] / "potF-I-uniprot.txt").read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=45) as handle:
            text = handle.read().decode()
    protein = SeqIO.read(StringIO(text), "swiss")
    expected_version = 3 if accession == "P31133" else 1
    if protein.annotations["sequence_version"] != expected_version:
        raise ValueError(f"Sequence version changed for {accession}")
    return protein.seq


def main():
    proteins = {acc: read_sequence(acc) for acc in KT2440 + REFERENCES}
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    print("KT2440\treference\tidentical\talignment_columns")
    for acc in KT2440:
        for ref in REFERENCES:
            aln = aligner.align(proteins[ref], proteins[acc])[0]
            print(acc, ref, aln.counts().identities, aln.length, sep="\t")
            if acc == TARGET and ref == "P31133":
                # Precursor numbering of the six binding sites in PMID:9651355.
                sites = {37, 85, 185, 244, 247, 278}
                pairs = [(i, j) for i, j in aln.indices.T if i + 1 in sites]
                contacts = [f"{proteins[ref][i]}{i+1}/{proteins[acc][j]}{j+1}" if j >= 0
                            else f"{proteins[ref][i]}{i+1}/gap" for i, j in pairs]
    print("PotF/PotF-I contacts:", ", ".join(contacts))


if __name__ == "__main__":
    main()
