"""Compare the submitted KT2440 CDS and the RefSeq annotation of the same locus."""

import argparse
import gzip
from pathlib import Path

from Bio import SeqIO


def read_cds(path, fmt, locus):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as stream:
        for record in SeqIO.parse(stream, fmt):
            for feature in record.features:
                if feature.type == "CDS" and locus in feature.qualifiers.get("locus_tag", []):
                    accession = feature.qualifiers["protein_id"][0]
                    sequence = feature.qualifiers["translation"][0]
                    location = feature.location
                    assert location.strand == -1
                    print(f"{record.id} {locus} complement({int(location.start) + 1}..{location.end}) {accession} {len(sequence)} aa")
                    return sequence
    raise ValueError(f"No CDS for {locus} in {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submitted_embl", type=Path)
    parser.add_argument("refseq_genbank", type=Path)
    args = parser.parse_args()
    original = read_cds(args.submitted_embl, "embl", "PP_3316")
    revised = read_cds(args.refseq_genbank, "genbank", "PP_RS17290")
    if not original.endswith(revised):
        raise ValueError("The two models differ in their overlapping translations")
    print(f"The entire {len(revised)}-residue RefSeq translation matches the last {len(revised)} residues of the submitted translation.")
