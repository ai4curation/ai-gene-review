"""Map 1SBP sulfate contacts onto the two KT2440 receptor precursors."""
import argparse
from hashlib import sha256
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdb", type=Path, help="use a local copy of RCSB 1SBP")
    args = parser.parse_args()
    if args.pdb:
        data = args.pdb.read_bytes()
    else:
        with urlopen("https://files.rcsb.org/download/1SBP.pdb", timeout=30) as response:
            data = response.read()
    if sha256(data).hexdigest() != "0d7f5951cf0f7ca602e8efbc8539df7217978bcd89c68a8f20fe2438405150e9":
        raise ValueError("1SBP file differs from the version used for this analysis")
    chain = PDBParser(QUIET=True).get_structure("1SBP", StringIO(data.decode()))[0]["A"]
    oxygens = [atom for atom in chain["H_SO4", 311, " "] if atom.element == "O"]
    residues = [r for r in chain if r.id[0] == " "]
    contacts = [i for i, residue in enumerate(residues)
                if any(a - o <= 3.5 for a in residue if a.element in {"N", "O"} for o in oxygens)]
    reference = "".join(seq1(r.resname) for r in residues)
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    for gene in ("sbp-I", "sbp-II"):
        source = Path(__file__).resolve().parents[2] / gene / f"{gene}-uniprot.txt"
        target = SeqIO.read(source, "swiss").seq
        indices = aligner.align(reference, target)[0].indices
        mapping = {int(i): int(j) for i, j in indices.T if i >= 0 and j >= 0}
        print(f"| {gene} | " + " | ".join(
            f"{reference[i]}{residues[i].id[1]} → {target[mapping[i]]}{mapping[i] + 1}"
            if i in mapping else f"{reference[i]}{residues[i].id[1]} → gap"
            for i in contacts) + " |")


if __name__ == "__main__":
    main()
