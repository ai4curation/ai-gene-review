"""Compare human SCGB1C2 against canonical SCGB1C1 and its annotated variant."""
from pathlib import Path
import re
from urllib.request import urlopen


def sequence(record):
    body = record.split("\nSQ   SEQUENCE", 1)[1].split("\n//", 1)[0]
    return "".join("".join(body.splitlines()[1:]).split())


target_record = (Path(__file__).resolve().parents[1] / "SCGB1C2-uniprot.txt").read_text()
with urlopen("https://rest.uniprot.org/uniprotkb/Q8TD33.txt", timeout=30) as response:
    paralog_record = response.read().decode()
target = sequence(target_record)
paralog = sequence(paralog_record)
assert len(target) == len(paralog), "An alignment is required for unequal length sequences."
differences = [(i, a, b) for i, (a, b) in enumerate(zip(paralog, target), 1) if a != b]
print(f"Canonical lengths (P0DMR2, Q8TD33): {len(target)}, {len(paralog)}.")
for i, a, b in differences:
    print(f"Canonical difference at {i}: Q8TD33 has {a}, P0DMR2 has {b}.")
pattern = r'FT   VARIANT\s+(\d+)\nFT\s+/note="([A-Z]) -> ([A-Z]) \(in dbSNP:(rs\d+)\)"'
variants = re.findall(pattern, paralog_record)
for position, original, alternate, dbsnp in variants:
    offset = int(position) - 1
    assert paralog[offset] == original
    candidate = paralog[:offset] + alternate + paralog[offset + 1:]
    if candidate == target:
        print(f"Substituting {original}{position}{alternate} ({dbsnp}) in Q8TD33 reproduces the complete P0DMR2 sequence.")
