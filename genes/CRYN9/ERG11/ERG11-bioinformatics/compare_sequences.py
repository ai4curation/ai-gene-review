"""Compare the canonical Erg11 proteins cited in the H99 review."""

from hashlib import sha256
from urllib.request import urlopen


def canonical_sequence(accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"
    with urlopen(url, timeout=30) as response:
        header, *lines = response.read().decode("ascii").splitlines()
    if not header.startswith((">sp|", ">tr|")) or header.split("|")[1] != accession:
        raise ValueError(f"Unexpected FASTA record for {accession}")
    sequence = "".join(lines)
    if not sequence or not sequence.isalpha() or not sequence.isupper():
        raise ValueError(f"Invalid protein sequence for {accession}")
    return sequence


def main():
    h99 = canonical_sequence("J9VHT4")
    assay_source = canonical_sequence("Q09GQ2")
    for accession, sequence in [("J9VHT4", h99), ("Q09GQ2", assay_source)]:
        print(accession, len(sequence), sha256(sequence.encode("ascii")).hexdigest())
    if len(h99) != len(assay_source):
        raise SystemExit("Lengths differ. A position-by-position comparison requires equal lengths.")
    differences = [(i, a, b) for i, (a, b) in enumerate(zip(h99, assay_source), 1) if a != b]
    print(f"Identical positions: {len(h99) - len(differences)} of {len(h99)}")
    for position, h99_residue, source_residue in differences:
        print(f"Position {position}: J9VHT4 {h99_residue}, Q09GQ2 {source_residue}")


if __name__ == "__main__":
    main()
