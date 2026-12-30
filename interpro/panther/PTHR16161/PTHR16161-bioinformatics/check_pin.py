"""Check Figure S2 catalytic positions against the PANTHER 19 SWT1 alignment."""
import argparse
import hashlib
import sqlite3
import zlib
from collections import Counter
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    args = parser.parse_args()
    with sqlite3.connect(f"{args.database.resolve().as_uri()}?mode=ro", uri=True) as db:
        family = "PTHR16161"
        compressed, proteins, tree = db.execute("SELECT msa, sequences, tree FROM family WHERE family = ?", (family,)).fetchone()
    accessions = {}
    for leaf in zlib.decompress(tree).decode().splitlines()[1:]:
        if "|UniProtKB=" in leaf:
            accessions[leaf.split(":", 1)[0]] = leaf.split("|UniProtKB=")[-1].rstrip(";")
    alignment = zlib.decompress(compressed).decode()
    print("Alignment SHA256", hashlib.sha256(alignment.encode()).hexdigest())
    sequences = {}
    for record in alignment.strip().lstrip(">").split(">"):
        name, *lines = record.splitlines()
        sequences[name] = "".join(lines)
    yeast = next(name for name, acc in accessions.items() if acc == "Q12104")
    records = zlib.decompress(proteins).decode().strip().lstrip(">").split(">")
    record = next(r for r in records if r.splitlines()[0].endswith("=Q12104"))
    native = "".join(record.splitlines()[1:])
    yeast_aligned = sequences[yeast]
    ungapped = yeast_aligned.replace("-", "")
    # PANTHER omits unaligned sequence. Locate each site by a unique native
    # flanking peptide, then translate that offset into an alignment column.
    residue_columns = [i for i, aa in enumerate(yeast_aligned) if aa != "-"]
    columns = []
    # Nine-residue windows are the visibly starred columns in Figure S2,
    # in sequence order. Some printed figure coordinates differ from Q12104.
    for window in ("AFVVDTNFI", "TVIQELDGL", "GSLKDDSIL", "LLSNDKNLC"):
        assert native.count(window) == 1, window
        flank = window[2:-2]
        assert native.count(flank) == ungapped.count(flank) == 1, flank
        columns.append(residue_columns[ungapped.index(flank) + 2])
        print("Yeast Q12104", window, native.index(window) + 5)
    assert "".join(sequences[yeast][i] for i in columns) == "DEDD"
    counts = Counter()
    for name, sequence in sorted(sequences.items()):
        motif = "".join(sequence[i] for i in columns)
        counts[motif] += 1
        if motif != "DEDD" or accessions[name] in {"Q5T5J6", "Q12104", "Q9DBQ9", "Q9P7J1"}:
            print(name, accessions[name], motif)
    print("Aligned leaves:", len(sequences))
    print("Aligned states:", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
