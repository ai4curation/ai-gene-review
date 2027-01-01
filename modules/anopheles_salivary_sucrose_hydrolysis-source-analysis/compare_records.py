"""Print the protein record comparison for the AnGluc construct (Python 3)."""

import csv
import hashlib
import sys
from urllib.request import urlopen


def read_fasta(url):
    with urlopen(url, timeout=30) as response:
        header, *lines = response.read().decode().strip().splitlines()
    sequence = "".join(lines)
    if not header.startswith(">") or not sequence.isalpha() or not sequence.isupper():
        raise ValueError(f"Invalid FASTA from {url}")
    return sequence


def main():
    canonical = read_fasta("https://rest.uniprot.org/uniprotkb/Q7PYT9.fasta")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["record", "length", "sequence_sha256", "differences_from_Q7PYT9"])
    for record in ["Q7PYT9", "XP_320938.3", "XP_320938.4"]:
        sequence = canonical
        if record != "Q7PYT9":
            sequence = read_fasta(
                "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
                f"db=protein&id={record}&rettype=fasta&retmode=text"
            )
        if len(sequence) != len(canonical):
            raise ValueError(f"{record} has changed length and requires alignment")
        differences = [
            f"{source}{position}{target}"
            for position, (source, target) in enumerate(zip(canonical, sequence), start=1)
            if source != target
        ]
        digest = hashlib.sha256(sequence.encode()).hexdigest()
        writer.writerow([record, len(sequence), digest, ",".join(differences) or "identical"])


if __name__ == "__main__":
    main()
