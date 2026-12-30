"""Map PDB copper contacts to the predicted mature KT2440 PP_4836 sequence."""

from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.Data.PDBData import protein_letters_3to1

STRUCTURES = {"2K6Z": "CU1", "6P16": "CU"}


def compare(pdb_id, metal, target, first):
    with urlopen(f"https://files.rcsb.org/download/{pdb_id}.pdb", timeout=30) as response:
        lines = response.read().decode().splitlines()
    residues = {}
    for line in lines:
        if line.startswith("ENDMDL"):
            break
        if line.startswith("ATOM  ") and line[21] == "A" and line[12:16].strip() == "CA":
            residues[int(line[22:26])] = protein_letters_3to1[line[17:20]]
    contacts = set()
    for line in lines:
        if (line.startswith("LINK  ") and line[21] == line[51] == "A"
                and line[47:50].strip() == metal and line[17:20] in {"HIS", "MET"}):
            contacts.add(int(line[22:26]))
    assert len(contacts) == (4 if pdb_id == "2K6Z" else 2)
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    sequence = "".join(residues.values())
    positions = list(residues)
    alignment = aligner.align(sequence, target)[0]
    paired = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    identical = sum(sequence[i] == target[j] for i, j in paired)
    print(f"{pdb_id} chain A: {identical}/{len(paired)} identical aligned residues.")
    mapping = dict(paired)
    for residue in sorted(contacts):
        pos = mapping.get(positions.index(residue))
        match = "gap" if pos is None else f"{target[pos]}{first + pos}"
        print(f"{pdb_id} {residues[residue]}{residue} -> PP_4836 {match}")


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "PP_4836-uniprot.txt"
    record = SeqIO.read(path, "swiss")
    signal = next(feature for feature in record.features if feature.type == "SIGNAL")
    first = int(signal.location.end) + 1
    for pdb_id, metal in STRUCTURES.items():
        compare(pdb_id, metal, str(record.seq)[first - 1:], first)
