"""Check the coding sequence deposited with the bovine mitoribosome survey."""

from io import StringIO

import requests
from Bio import SeqIO


def record(url, fmt):
    reply = requests.get(url, timeout=45)
    reply.raise_for_status()
    return SeqIO.read(StringIO(reply.text), fmt)


clone = record("https://www.ebi.ac.uk/ena/browser/api/embl/AB049647.1", "embl")
human = record("https://rest.uniprot.org/uniprotkb/Q9P0M9.fasta", "fasta")
(cds,) = [feature for feature in clone.features if feature.type == "CDS"]
translation = cds.qualifiers["translation"][0]
print(
    "ENA",
    clone.id,
    clone.annotations["organism"],
    clone.description,
    cds.qualifiers["protein_id"][0],
    len(translation),
    sep="\t",
)
if translation != str(human.seq):
    raise ValueError("The deposited human CDS differs from canonical Q9P0M9")
print(
    "translation",
    clone.id,
    cds.qualifiers["protein_id"][0],
    "Q9P0M9",
    f"identical over {len(translation)} residues",
    sep="\t",
)
