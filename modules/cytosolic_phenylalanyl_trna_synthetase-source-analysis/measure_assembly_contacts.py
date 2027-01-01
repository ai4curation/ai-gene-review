"""Measure free-ligand distances to UniProt chains in an expanded PDB assembly."""

import argparse
import csv
import gzip
import math
import sys
from collections import defaultdict
from pathlib import Path


def measure(entry_file, assembly_file, ligand):
    records = entry_file.read_text().splitlines()
    entry = next(line[62:66] for line in records if line.startswith("HEADER"))
    chains = {line[12]: line[33:41].strip() for line in records
              if line.startswith("DBREF ") and line[26:32].strip() == "UNP"}
    modified = {line[16] + line[18:23] for line in records if line.startswith("MODRES")}
    protein = defaultdict(list)
    ligands = defaultdict(list)
    model = 1
    with gzip.open(assembly_file, "rt") as assembly:
        for line in assembly:
            if line.startswith("MODEL "):
                # In the PDB biological assembly export, MODEL enumerates symmetry copies.
                model = int(line[10:14])
            if not line.startswith(("ATOM  ", "HETATM")):
                continue
            if float(line[54:60]) <= 0 or line[76:78].strip() in {"H", "D"}:
                continue
            chain = line[21]
            site = line[21:27]
            point = tuple(float(line[i:i + 8]) for i in (30, 38, 46))
            if line.startswith("HETATM") and line[17:20].strip() == ligand and site not in modified:
                ligands[model, site].append(point)
            elif (line.startswith("ATOM  ") or site in modified) and chain in chains:
                protein[chains[chain]].append(point)
    if not ligands or set(protein) != set(chains.values()):
        raise ValueError(f"Missing ligand or mapped protein coordinates in {entry}")
    for (copy, site), points in sorted(ligands.items()):
        for accession, atoms in sorted(protein.items()):
            distance = min(math.dist(p, atom) for p in points for atom in atoms)
            yield (entry, copy, site[:1], site[1:].strip(), accession, f"{distance:.2f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ligand", help="PDB chemical component ID")
    parser.add_argument("directory", type=Path, help="Directory containing ENTRY.pdb and ENTRY.pdb1.gz")
    parser.add_argument("entries", nargs="+")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("entry", "assembly_copy", "ligand_chain", "ligand_number", "protein_UniProt", "min_angstrom"))
    for entry in args.entries:
        writer.writerows(measure(args.directory / f"{entry}.pdb", args.directory / f"{entry}.pdb1.gz", args.ligand))


if __name__ == "__main__":
    main()
