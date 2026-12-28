# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Check the FASTAs against the ENA CDS and the repository's UniProt flat file."""

import argparse

from Bio import SeqIO


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ena_embl", help="ENA flat file for the versioned nucleotide record")
    parser.add_argument("ncbi_fasta")
    parser.add_argument("uniprot_flatfile")
    parser.add_argument("uniprot_fasta")
    args = parser.parse_args()

    ena = SeqIO.read(args.ena_embl, "embl")
    ncbi = SeqIO.read(args.ncbi_fasta, "fasta")
    cds, = [f for f in ena.features if f.qualifiers.get("protein_id") == [ncbi.id]]
    offset = int(cds.qualifiers["codon_start"][0]) - 1
    table = int(cds.qualifiers.get("transl_table", ["1"])[0])
    translation = str(cds.extract(ena.seq)[offset:].translate(table)).removesuffix("*")
    if translation != cds.qualifiers["translation"][0] or translation != str(ncbi.seq):
        raise ValueError(f"The CDS, feature translation and {ncbi.id} FASTA disagree")
    source, = [f for f in ena.features if f.type == "source"]
    print(f"{ena.id} ({source.qualifiers['strain'][0]}): CDS and annotated "
          f"translation match {ncbi.id}, {len(ncbi)} aa.")

    flat = SeqIO.read(args.uniprot_flatfile, "swiss")
    fasta = SeqIO.read(args.uniprot_fasta, "fasta")
    if flat.id != fasta.id.split("|")[1] or flat.seq != fasta.seq:
        raise ValueError("UniProt flat file and FASTA disagree")
    print(f"{flat.id}: flat file matches UniProt FASTA, {len(flat)} aa.")


if __name__ == "__main__":
    main()
