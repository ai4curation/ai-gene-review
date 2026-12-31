"""Compare the two KT2440 CDS records with the UniRule reference protein."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def read_record(path, fmt):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as stream:
        return SeqIO.read(stream, fmt)


def show_locus(genome, expected_accession):
    if genome.id != expected_accession:
        raise ValueError(f"Expected {expected_accession}, got {genome.id}")
    cds = [feature for feature in genome.features if feature.type == "CDS"]
    index, = (i for i, f in enumerate(cds) if f.qualifiers.get("gene") == ["mreD"])
    neighborhood = cds[index-2:index+1]
    for f in neighborhood:
        q = f.qualifiers
        print(genome.id, q["gene"][0], q["locus_tag"][0], q["protein_id"][0],
              int(f.location.start) + 1, int(f.location.end), f.location.strand)
    return cds[index].qualifiers["translation"][0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("original_embl", "refseq_genbank", "target_uniprot", "donor_uniprot"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    original = show_locus(read_record(args.original_embl, "embl"), "AE015451.2")
    revised = show_locus(read_record(args.refseq_genbank, "genbank"), "NC_002947.4")
    target = read_record(args.target_uniprot, "swiss")
    donor = read_record(args.donor_uniprot, "swiss")
    assert (target.id, donor.id) == ("Q88PB5", "P0ABH4")
    assert str(target.seq) == original and original[1:] == revised
    print("N termini", original[:10], revised[:10])
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target.seq, donor.seq)[0]
    counts = alignment.counts()
    print("Lengths", len(target), len(donor), "identical", counts.identities,
          "paired", counts.identities + counts.mismatches, "columns", alignment.length)


if __name__ == "__main__":
    main()
