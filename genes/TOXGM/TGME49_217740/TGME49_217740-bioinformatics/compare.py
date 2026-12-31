"""Compare two equal-length FabG reference proteins from UniProt flat files."""
import sys
from pathlib import Path


def read_sequence(path):
    sequence = Path(path).read_text().split("\nSQ   SEQUENCE", 1)[1]
    lines = sequence.splitlines()[1:]
    return "".join("".join(line.split()) for line in lines if line.startswith(" "))


def compare(rh_path, me49_path):
    rh, me49 = map(read_sequence, (rh_path, me49_path))
    differences = [
        f"{a}{position}{b}"
        for position, (a, b) in enumerate(zip(rh, me49, strict=True), 1)
        if a != b
    ]
    print(f"RH-88 and ME49 FabG match at {len(rh) - len(differences)} of {len(rh)} positions.")
    print("RH-88 to ME49 differences: " + ", ".join(differences) + ".")


if __name__ == "__main__":
    compare(*sys.argv[1:])
