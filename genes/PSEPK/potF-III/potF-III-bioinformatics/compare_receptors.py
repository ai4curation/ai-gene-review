"""Compare KT2440 PotF-III to experimentally studied polyamine receptors."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def sequence(accession, version):
    if accession == "Q88G80":
        text = (Path(__file__).resolve().parents[1] / "potF-III-uniprot.txt").read_text()
    else:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=45) as handle:
            text = handle.read().decode()
    record = SeqIO.read(StringIO(text), "swiss")
    if record.id != accession or record.annotations["sequence_version"] != version:
        raise ValueError(f"Unexpected sequence record for {accession}")
    return record.seq


def main():
    target = sequence("Q88G80", 1)
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    for accession, version in [("P31133", 3), ("P0AFK9", 1), ("Q9KU25", 1)]:
        reference = sequence(accession, version)
        alignment = aligner.align(reference, target)[0]
        print(f"{accession}: {alignment.counts().identities}/{alignment.length} identical")
        if accession == "P31133":
            # PMID:9651355 reports these sites in E. coli precursor numbering.
            sites = {37: "W", 85: "S", 185: "E", 244: "W", 247: "D", 278: "D"}
            for position, expected in sites.items():
                if position > len(reference) or reference[position - 1] != expected:
                    raise ValueError(f"P31133 precursor should carry {expected}{position}")
            for i, j in alignment.indices.T:
                if i + 1 in sites:
                    match = f"{target[j]}{j + 1}" if j >= 0 else "gap"
                    print(f"  {reference[i]}{i + 1} -> {match}")


if __name__ == "__main__":
    main()
