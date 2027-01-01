"""Compare UniProt flat files for Q2HXR2 and A0A125YGH7 with RCSB entity 3MB8/1."""
import argparse
import json
from pathlib import Path


def read_uniprot(path):
    record = path.read_text()
    sequence = record.split("\nSQ   ", 1)[1].split("\n", 1)[1].split("//")[0]
    return "".join(sequence.split())


def best_ungapped_match(query, reference):
    scores = [
        sum(a == b for a, b in zip(query, reference[offset:]))
        for offset in range(len(reference) - len(query) + 1)
    ]
    if not scores or scores.count(max(scores)) != 1:
        raise ValueError("Expected a single best full-length placement")
    start = scores.index(max(scores))
    changes = [
        f"{a}{i}{b}" for i, (a, b) in enumerate(zip(query, reference[start:]), 1)
        if a != b
    ]
    return start + 1, start + len(query), max(scores), changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("rh", "me49", "pdb_entity"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    rh = read_uniprot(args.rh)
    me49 = read_uniprot(args.me49)
    entity = json.loads(args.pdb_entity.read_text())["entity_poly"]
    pdb = "".join(entity["pdbx_seq_one_letter_code_can"].split())
    for name, seq in [("A0A125YGH7", me49), ("3MB8 entity 1", pdb)]:
        start, end, identity, changes = best_ungapped_match(rh, seq)
        differences = ", ".join(changes) if changes else "none"
        print(f"{name} ({len(seq)} residues), positions {start}–{end}: "
              f"{identity}/{len(rh)} identities; Q2HXR2 substitutions: {differences}")


if __name__ == "__main__":
    main()
