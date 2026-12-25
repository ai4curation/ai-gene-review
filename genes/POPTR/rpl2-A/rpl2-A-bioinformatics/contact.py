"""Measure a protein–RNA residue pair in the spinach chloroplast 70S cryo-EM model."""

import argparse
import gzip
from itertools import product
from pathlib import Path
from urllib.request import urlopen

from Bio.PDB import FastMMCIFParser

URL = "https://files.rcsb.org/download/5X8P.cif.gz"


def measure(cif):
    """Read author chain/residue IDs and minimize over the modeled heavy atoms."""
    if cif.readline().strip().upper() != "DATA_5X8P":
        raise ValueError("Expected the PDB 5X8P coordinate file")
    structure = FastMMCIFParser(QUIET=True).get_structure("5X8P", cif)
    model = next(m for m in structure if m.serial_num == 1)
    protein = model["C"][59]
    rna = model["A"][1602]
    if (protein.resname, rna.resname) != ("ARG", "G"):
        raise ValueError(f"Unexpected residues: {protein.resname}, {rna.resname}")
    return min(
        (float(p - r), p.name, r.name)
        for p, r in product(protein.get_atoms(), rna.get_atoms())
        if p.element not in {"H", "D"} and r.element not in {"H", "D"}
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path, help="local 5X8P.cif.gz (default: fetch from RCSB)")
    args = parser.parse_args()
    with args.archive.open("rb") if args.archive else urlopen(URL, timeout=60) as archive:
        with gzip.open(archive, "rt") as cif:
            distance, protein_atom, rna_atom = measure(cif)
    print(
        f"In spinach chloroplast 70S model 1 (PDB 5X8P), the closest heavy atoms of "
        f"uL2 Arg59 (chain C) and 23S rRNA G1602 (chain A) are "
        f"{protein_atom} and {rna_atom}, separated by {distance:.2f} Å."
    )
