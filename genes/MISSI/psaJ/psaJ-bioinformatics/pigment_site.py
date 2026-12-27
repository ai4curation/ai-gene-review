"""Compare the PsaJ chlorophyll ligand in 4Y28 with tobacco and Miscanthus."""
import sys
from pathlib import Path

from Bio.SeqUtils import seq1

pdb = Path(sys.argv[1]).read_text().splitlines()
tobacco = Path(sys.argv[2]).read_text().splitlines()
record = (Path(__file__).resolve().parents[1] / "psaJ-uniprot.txt").read_text()
miscanthus = "".join(record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//")[0].split())
sequences = {
    "pea 4Y28:J": "".join(seq1(res) for line in pdb
                          if line.startswith("SEQRES") and line[11] == "J"
                          for res in line[19:70].split()),
    "tobacco P12193": "".join(line for line in tobacco if not line.startswith(">")),
    "Miscanthus A0A0S2RMA4": miscanthus,
}
for line in pdb:
    if line.startswith("LINK") and "GLU J  28" in line and "MG   CLA J1302" in line:
        print(line.rstrip())
for label, sequence in sequences.items():
    print(f"{label:24} {sequence}   28={sequence[27]}")
