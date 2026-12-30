"""Project the four UniProt Q6PK18 ligand positions onto the PANTHER 19 MSA."""
import argparse
import hashlib
import sqlite3
import zlib
from collections import Counter
from pathlib import Path


def fasta(data):
    records = {}
    for record in data.strip().removeprefix(">").split(">"):
        name, *lines = record.splitlines()
        records[name] = "".join(lines)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    args = parser.parse_args()
    with sqlite3.connect(f"{args.database.resolve().as_uri()}?mode=ro", uri=True) as db:
        row = db.execute(
            "SELECT msa, sequences, tree FROM family WHERE family = ?", ("PTHR14650",)
        ).fetchone()
    msa, proteins, tree = (zlib.decompress(field).decode() for field in row)
    names = dict(line.rstrip(";").split(":", 1) for line in tree.splitlines()[1:] if "|UniProtKB=" in line)
    human = next(leaf for leaf, label in names.items() if label.endswith("=Q6PK18"))
    aligned = fasta(msa)
    native = fasta(proteins)[names[human]]
    ungapped = aligned[human].replace("-", "")
    offsets = [i for i, aa in enumerate(aligned[human]) if aa != "-"]
    columns = []
    for position, expected in [(230, "H"), (232, "D"), (288, "H"), (298, "R")]:
        # The release omits some unaligned residues. Anchor each site using a
        # unique five-residue peptide from the full-length reference sequence.
        window = native[position - 3:position + 2]
        assert native.count(window) == ungapped.count(window) == 1 and window[2] == expected, window
        columns.append(offsets[ungapped.index(window) + 2])
    print("MSA SHA256", hashlib.sha256(msa.encode()).hexdigest())
    print("One-based alignment columns", *(i + 1 for i in columns))
    counts = Counter()
    assert set(aligned) == set(names)
    for leaf, label in sorted(names.items(), key=lambda item: int(item[0][2:])):
        pattern = "".join(aligned[leaf][col] for col in columns)
        counts[pattern] += 1
        print(leaf, label, pattern)
    print("Counts", dict(counts))


if __name__ == "__main__":
    main()
