"""Compare the two versioned T. gondii reference proteins across their full lengths."""

from pathlib import Path

from Bio import SeqIO

directory = Path(__file__).resolve().parent
target = SeqIO.read(directory.parent / "TGME49_318310-uniprot.txt", "swiss")
donor = SeqIO.read(directory / "A0A7J6KCZ5-uniprot-v16.txt", "swiss")
if len(target.seq) != len(donor.seq):
    raise ValueError("The reference proteins have different lengths and require an alignment.")
identical = sum(left == right for left, right in zip(target.seq, donor.seq))
print(f"ME49 {target.id} and RH-88 {donor.id} match at {identical} of {len(target.seq)} positions in a full-length ungapped comparison.")
