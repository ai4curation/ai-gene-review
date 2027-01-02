"""Compare the positions in the E. coli FliY cysteine docking model to PP_3729."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def precursor(accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.txt"
    with urlopen(url, timeout=45) as response:
        record = SeqIO.read(StringIO(response.read().decode()), "swiss")
    assert record.id == accession and record.annotations["sequence_version"] == 1
    return record.seq


if __name__ == "__main__":
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_3729-uniprot.txt", "swiss")
    assert target.id == "Q88GJ3" and target.annotations["sequence_version"] == 1
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    for accession in ("P0AEM9", "Q9HUI0"):
        seq = precursor(accession)
        aln = aligner.align(seq, target.seq)[0]
        print(f"{accession}.1: {aln.counts().identities} identities in {aln.length} alignment columns")
        if accession == "P0AEM9":
            mapping = {i + 1: j + 1 for i, j in aln.indices.T if i >= 0 and j >= 0}
            for i, residue in [(51, "Y"), (109, "T"), (114, "R"), (158, "T"), (182, "K"), (192, "D")]:
                assert seq[i - 1] == residue
                j = mapping.get(i)
                other = f"{target.seq[j - 1]}{j}" if j else "gap"
                print(f"  {residue}{i} -> {other}")
