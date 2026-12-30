"""Compare each single-record FASTA sequence to the first, by accession order."""

import argparse
import hashlib
from itertools import takewhile
from pathlib import Path
from urllib.request import urlopen


def read_fasta(source):
    if source.startswith("https://"):
        with urlopen(source, timeout=30) as response:
            text = response.read().decode()
    else:
        text = Path(source).read_text()
    header, *lines = text.strip().splitlines()
    if not header.startswith(">") or any(line.startswith(">") for line in lines):
        raise ValueError(f"Expected one FASTA record in {source}")
    sequence = "".join("".join(lines).split()).upper()
    if not sequence or not sequence.isalpha():
        raise ValueError(f"Invalid protein sequence in {source}")
    return header[1:].split()[0], sequence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", nargs="+", help="Single-record FASTA files or HTTPS URLs")
    args = parser.parse_args()
    first = None
    print("record\tlength\tidentical_prefix_to_first\tsha256")
    for source in args.sources:
        accession, sequence = read_fasta(source)
        if first is None:
            first = sequence
        prefix = sum(1 for _ in takewhile(lambda pair: pair[0] == pair[1], zip(first, sequence)))
        digest = hashlib.sha256(sequence.encode("ascii")).hexdigest()
        print(accession, len(sequence), prefix, digest, sep="\t")


if __name__ == "__main__":
    main()
