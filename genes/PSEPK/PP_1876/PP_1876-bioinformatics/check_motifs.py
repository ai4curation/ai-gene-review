"""Compare candidate Walker motifs of DUF815 proteins in PF05673 match states."""

import argparse
import gzip
import re
from pathlib import Path

from Bio import SwissProt
from pyhmmer import easel, hmmer, plan7


def locate(row, pattern):
    sequence = "".join(char.upper() for char in row if char.isalpha())
    states = []
    state = 0
    for char in row:
        if char.isupper() or char == "-":
            state += 1
        if char.isalpha():
            states.append(state if char.isupper() else None)

    matches = []
    motif = re.compile(pattern)
    for start in range(len(sequence)):
        match = motif.match(sequence, start)
        if match:
            matches.append((start + 1, match.group(), states[start:match.end()]))
    return matches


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
            matches = locate(row, pattern)
            if not matches:
                print(f"  {label}: no match")
            for start, motif, states in matches:
                end = start + len(motif) - 1
                print(f"  {label} {start}..{end} {motif} profile states {states}")


if __name__ == "__main__":
    main()
