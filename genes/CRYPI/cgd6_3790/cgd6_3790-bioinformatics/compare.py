"""Compare deposited CpGAPDH polymers to the adjacent Iowa II UniProt record."""
import json
from pathlib import Path
from urllib.request import urlopen

folder = Path(__file__).resolve().parent
record = (folder.parent / "cgd6_3790-uniprot.txt").read_text()
sequence = record.split("SQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//", 1)[0]
reference = "".join(sequence.split())

for entry, first in [("1VSU", 1), ("1VSV", 1), ("3CIF", 1), ("3CPS", 4)]:
    url = f"https://data.rcsb.org/rest/v1/core/polymer_entity/{entry}/1"
    with urlopen(url, timeout=30) as response:
        entity = json.load(response)
    polymer = "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
    target = reference[first - 1:]
    placements = []
    for start in range(len(polymer) - len(target) + 1):
        differences = [
            f"{expected}{i}{actual}"
            for i, (expected, actual) in enumerate(zip(target, polymer[start:]), first)
            if expected != actual
        ]
        placements.append((len(differences), start, differences))
    placements.sort()
    count, start, differences = placements[0]
    if len(placements) > 1 and placements[1][0] == count:
        raise ValueError(f"Ambiguous alignment for {entry}")
    print(f"{entry} entity 1: Q5CWT6 {first}–{len(reference)}, polymer "
          f"{start + 1}–{start + len(target)}, {len(target) - count}/{len(target)} identical; "
          f"differences: {', '.join(differences) or 'none'}")
