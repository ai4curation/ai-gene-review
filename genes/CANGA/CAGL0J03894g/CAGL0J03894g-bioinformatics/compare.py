"""Compare the two deposited DHFR constructs with the archived CBS 138 protein."""

from pathlib import Path

from Bio import SeqIO, SwissProt


folder = Path(__file__).resolve().parent
with (folder.parent / "CAGL0J03894g-uniprot.txt").open() as handle:
    native = SwissProt.read(handle).sequence

for pdb_id in ("3CSE", "3EEJ"):
    construct = SeqIO.read(folder / f"{pdb_id}_1.fasta", "fasta").seq
    matches = sum(a == b for a, b in zip(native, construct))
    print(f"{pdb_id} entity 1: {len(construct)} residues, {matches}/{len(native)} native residues identical")
    print(f"C-terminal extension: {len(construct) - len(native)} residues")
