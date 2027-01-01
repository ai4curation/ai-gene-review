"""Compare the Walker motifs of three DUF815 proteins in PF05673 match states."""

import argparse
import gzip
import re
from pathlib import Path

from Bio import SwissProt
from pyhmmer import easel, hmmer, plan7


def locate(row, pattern):
    sequence = "".join(char.upper() for char in row if char.isalpha())
    (match,) = re.finditer(pattern, sequence)
    columns = []
    position = 0
    state = 0
    for char in row:
        if char.isupper() or char == "-":
            state += 1
        if char.isalpha():
            position += 1
            if match.start() < position <= match.end():
                columns.append(state if char.isupper() else None)
    return match.start() + 1, match.group(), columns


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("records", type=Path, nargs="+")
    args = parser.parse_args()
    with gzip.open(args.profile, "rb") as raw, plan7.HMMFile(raw) as hf:
        model = hf.read()
    seqs = []
    for path in args.records:
        with path.open() as handle:
            record = SwissProt.read(handle)
        seqs.append(
            easel.TextSequence(
                name=record.accessions[0], sequence=record.sequence
            ).digitize(model.alphabet)
        )
    msa = hmmer.hmmalign(model, seqs, cpus=1)
    print("Model", model.accession)
    for seq, row in zip(seqs, msa.alignment, strict=True):
        print(seq.name, len(seq), "aa")
        for label, pattern in [
            ("Walker A", r"[GA]....GK[ST]"),
            ("Walker B-like", r"[ILVMFC]{4}D[DE]"),
        ]:
            start, motif, states = locate(row, pattern)
            print(
                f"  {label} {start}..{start + len(motif) - 1} {motif} profile states {states}"
            )


if __name__ == "__main__":
    main()
