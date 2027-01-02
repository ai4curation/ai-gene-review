"""Compare KT2440 proteins with the deposited sequences of two multidomain enzymes."""
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="Directory of UniProt flat files named by accession")
    inputs = parser.parse_args().input_dir
    target = Path(__file__).resolve().parents[1] / "PP_0729-uniprot.txt"
    records = {"Q88PW9": SeqIO.read(target, "swiss")}
    for accession in ["P22983", "Q0P8J6", "Q88PX0", "Q88L53"]:
        records[accession] = SeqIO.read(inputs / accession, "swiss")
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-11, extend_gap_score=-1)
    for accession, rec in records.items():
        assert accession == rec.id
        pfams = [x.split(":")[1] for x in rec.dbxrefs if x.startswith("Pfam:")]
        print(f"{rec.id} version {rec.annotations['sequence_version']} length {len(rec)} Pfam {', '.join(pfams)}")
    for ref, query in [("Q0P8J6", "Q88PW9"), ("Q0P8J6", "Q88PX0"), ("P22983", "Q88PW9")]:
        aln = aligner.align(records[ref].seq, records[query].seq)[0]
        left, right = aln.coordinates
        print(f"{ref} {left[0]+1}-{left[-1]} vs {query} {right[0]+1}-{right[-1]}: "
              f"{aln.counts().identities}/{aln.length} identical columns, score {aln.score:.0f}")


if __name__ == "__main__":
    main()
