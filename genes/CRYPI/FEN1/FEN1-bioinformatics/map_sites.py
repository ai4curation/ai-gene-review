# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython==1.85"]
# ///
"""Map annotated ligand-binding positions from a UniProt reference onto a homolog."""
import argparse
import csv
import sys

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", help="Reviewed reference in UniProt flat-file format")
    parser.add_argument("query", help="Query in UniProt flat-file format")
    args = parser.parse_args()
    reference = SeqIO.read(args.reference, "swiss")
    query = SeqIO.read(args.query, "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(reference.seq, query.seq)[0]
    columns = alignment.inverse_indices[0]
    query_positions = alignment.indices[1]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["ligand", "reference_accession", "reference_site", "query_accession", "query_site"])
    for feature in reference.features:
        if feature.type != "BINDING" or len(feature.location) != 1:
            continue
        position = int(feature.location.start)
        mapped = query_positions[columns[position]]
        query_site = "-" if mapped < 0 else f"{query.seq[mapped]}{mapped + 1}"
        writer.writerow([feature.qualifiers["ligand"], reference.id, f"{reference.seq[position]}{position + 1}",
                         query.id, query_site])


if __name__ == "__main__":
    main()
