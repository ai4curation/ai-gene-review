"""Compare the native KT2440 sequence to the reference E. coli bS21 sequence."""
from pathlib import Path
from urllib.request import urlopen


def sequence(record):
    start = record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1]
    return "".join(start.split("//", 1)[0].split())


target_path = Path(__file__).resolve().parents[1] / "rpsU-uniprot.txt"
target = sequence(target_path.read_text())
with urlopen("https://rest.uniprot.org/unisave/P68679?format=txt&versions=178", timeout=30) as response:
    donor = sequence(response.read().decode())
matches = sum(a == b for a, b in zip(target, donor, strict=True))
print(f"KT2440 bS21 (P0A165) and E. coli K-12 bS21 (P68679) match at {matches} "
      f"of {len(target)} positions over their complete, ungapped sequences.")
print(f"KT2440  {target}\nK-12    {donor}")
