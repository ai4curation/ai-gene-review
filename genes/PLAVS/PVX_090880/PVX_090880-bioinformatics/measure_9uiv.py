"""Report the closest approach of the native phenylalanine ligand to each PheRS chain."""

import argparse
import hashlib
import math
from pathlib import Path
from urllib.request import urlopen


URL = "https://files.rcsb.org/download/9UIV.pdb"


def report(data: bytes) -> str:
    lines = data.decode("ascii").splitlines()
    if lines[0][:6] != "HEADER" or lines[0][62:66] != "9UIV":
        raise ValueError("Expected the deposited PDB entry 9UIV")
    if sum(line.startswith("MODEL ") for line in lines) > 1:
        raise ValueError("Expected single-model coordinates")

    accessions = {
        line[12]: line[33:41].strip()
        for line in lines
        if line.startswith("DBREF ") and line[26:32].strip() == "UNP"
    }
    if accessions.get("A") != "A5K9S0" or accessions.get("B") != "A5K464":
        raise ValueError("Cannot verify PheRS alpha and beta chain accessions in DBREF")

    ligand = []
    chains = {"A": [], "B": []}
    for line in lines:
        if line.startswith("HETATM") and line[17:27] == "PHE A 601 ":
            atoms = ligand
        elif line.startswith("ATOM  ") and line[21] in chains:
            atoms = chains[line[21]]
        else:
            continue
        atoms.append(tuple(float(line[pos : pos + 8]) for pos in (30, 38, 46)))

    if not ligand or not all(chains.values()):
        raise ValueError("Missing PHE A 601 or protein coordinates")
    distances = {
        chain: min(math.dist(phe, atom) for phe in ligand for atom in atoms)
        for chain, atoms in chains.items()
    }
    return f"""# Phenylalanine contacts in 9UIV

Taking the shortest Euclidean distance between the deposited PHE A 601 ligand atoms and protein ATOM records gives {distances['A']:.2f} Å to alpha (chain A) and {distances['B']:.2f} Å to beta (chain B).

The calculation uses all {len(ligand)} ligand HETATM coordinates and all protein ATOM coordinates in deposited chains A ({len(chains['A'])} atoms, {accessions['A']}) and B ({len(chains['B'])} atoms, {accessions['B']}). Chain identities come from the DBREF records. Distances use the deposited asymmetric unit without symmetry copies. This measures proximity to phenylalanine. ATP binding requires separate evidence. [RCSB coordinate file]({URL})

Run `python3 measure_9uiv.py > RESULTS.md` from this directory. To reproduce with a saved coordinate file, run `python3 measure_9uiv.py /path/to/9UIV.pdb`. Input SHA-256 was `{hashlib.sha256(data).hexdigest()}`."""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb", nargs="?", type=Path, help="saved 9UIV PDB file (default: fetch from RCSB)")
    args = parser.parse_args()
    if args.pdb is None:
        with urlopen(URL, timeout=45) as response:
            data = response.read()
    else:
        data = args.pdb.read_bytes()
    print(report(data))
