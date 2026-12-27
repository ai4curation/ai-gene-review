"""Find overlapping Walker A and KAP Walker B sequence-pattern matches in a single UniProtKB flat file."""

import argparse
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--window", nargs=2, type=int, metavar=("FIRST", "LAST"))
    args = parser.parse_args()
    record = args.record.read_text()
    accession = re.search(r"^AC   (\w+);", record, re.MULTILINE)
    sequence_block = re.search(
        r"^SQ   SEQUENCE\s+(\d+) AA;[^\n]*\n([ A-Z\n]+)^//$", record, re.MULTILINE
    )
    if accession is None or sequence_block is None or record.count("\nSQ   ") != 1:
        parser.error("expected one UniProtKB protein record with a sequence")
    sequence = "".join(sequence_block[2].split())
    if len(sequence) != int(sequence_block[1]):
        parser.error("sequence length disagrees with the SQ header")
    print(f"{accession[1]}: {len(sequence)} residues")
    if args.window:
        first, last = args.window
        if not 1 <= first <= last <= len(sequence):
            parser.error("window coordinates must be within the sequence (1-based, inclusive)")
        print(f"Window {first}-{last}: {sequence[first - 1:last]}")
    hydrophobic = "[ACFILMVWY]"
    patterns = {
        "Canonical Walker A": r"[AG].{4}GK[ST]",
        "Walker A prefix with noncanonical last residue": r"[AG].{4}GK[^ST]",
        "KAP Walker B (animal A/G or bacterial D at position 6)":
            rf"{hydrophobic}{{4}}D[DGA]{hydrophobic}D",
    }
    for label, pattern in patterns.items():
        hits = list(re.finditer(rf"(?=({pattern}))", sequence))
        print(f"{label} pattern matches: {len(hits)}")
        for hit in hits:
            print(f"{hit.start(1) + 1}-{hit.end(1)}: {hit[1]}")


if __name__ == "__main__":
    main()
