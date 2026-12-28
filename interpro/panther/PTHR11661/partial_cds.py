"""Translate the MRPL11 partial human CDS and map it onto the canonical protein."""

from io import StringIO

import requests
from Bio import SeqIO


def fetch(url):
    response = requests.get(url, timeout=40)
    response.raise_for_status()
    return response.text


dna = SeqIO.read(
    StringIO(fetch("https://www.ebi.ac.uk/ena/browser/api/embl/AB051338.1")), "embl"
)
protein = SeqIO.read(
    StringIO(fetch("https://rest.uniprot.org/uniprotkb/Q9Y3B7.fasta")), "fasta"
)
(cds,) = [feature for feature in dna.features if feature.type == "CDS"]
start = int(cds.qualifiers["codon_start"][0]) - 1
peptide = cds.extract(dna.seq)[start:].translate()
assert str(peptide) == cds.qualifiers["translation"][0]
assert protein.seq.count(peptide) == 1
first = protein.seq.index(peptide) + 1
print(
    "ENA",
    dna.id,
    cds.qualifiers["protein_id"][0],
    dna.annotations["organism"],
    cds.qualifiers["product"][0],
    cds.location,
    peptide,
    "Q9Y3B7",
    f"{first}-{first + len(peptide) - 1}",
    sep="\t",
)
