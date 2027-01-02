"""Map the annotated human membrane helix onto PANTHER 19.0 tips and selected outgroups."""
from io import StringIO
from urllib.request import urlopen

from Bio import SeqIO
from Bio.SeqUtils.ProtParamData import kd
from Bio.Align import PairwiseAligner, substitution_matrices

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = PantherRelease().sequences("PTHR37345")
    sequences = {name.split("UniProtKB=")[1]: seq for name, seq in family.items()}
    # One bird, one reptile and one teleost from the wider UniProt family inventory.
    outgroups = ["A0A0Q3LU20", "A0A8C3SVK6", "A0AA47N174"]
    for accession in outgroups:
        with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", timeout=30) as response:
            record = SeqIO.read(StringIO(response.read().decode()), "fasta")
        sequences[accession] = str(record.seq)
    aligner = PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-11, extend_gap_score=-1)
    print("Accession\tResidues aligned to human 65–85\tPositions covered")
    for accession, seq in sorted(sequences.items()):
        alignment = aligner.align(sequences["Q8WV48"], seq)[0]
        pairs = {i: j for i, j in zip(*alignment.indices) if i >= 0 and j >= 0}
        region = "".join(seq[pairs[i]] if i in pairs else "-" for i in range(64, 85))
        print(f"{accession}\t{region}\t{21 - region.count('-')}/21")

    # A whole-sequence scan can find a hydrophobic region even if local alignment misses it.
    width = 19
    print("\nAccession\tHighest mean KD (19 residues)\tInterval (1-based)\tSequence")
    for accession in ["Q8WV48", *outgroups]:
        sequence = sequences[accession]
        scores = [
            sum(kd[residue] for residue in sequence[start:start + width]) / width
            for start in range(len(sequence) - width + 1)
        ]
        start = scores.index(max(scores))
        print(f"{accession}\t{scores[start]:.2f}\t{start + 1}–{start + width}\t{sequence[start:start + width]}")


if __name__ == "__main__":
    main()
