"""List protein contacts to modeled ATP in the first model of a deposited mmCIF."""
import argparse
import gzip
from pathlib import Path

from Bio.PDB import MMCIFParser, NeighborSearch
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from Bio.PDB.Polypeptide import is_aa


def report(path: Path, cutoff: float) -> None:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as handle:
        metadata = MMCIF2Dict(handle)
    with opener(path, "rt") as handle:
        model = next(MMCIFParser(QUIET=True).get_structure(path.name, handle).get_models())
    protein_atoms = [
        atom for atom in model.get_atoms()
        if atom.element not in {"H", "D"} and is_aa(atom.get_parent(), standard=True)
    ]
    search = NeighborSearch(protein_atoms)
    ligands = [residue for residue in model.get_residues() if residue.resname == "ATP"]
    print(f"{path.name}: {len(ligands)} modeled ATP molecules")
    descriptions = dict(zip(metadata["_entity.id"], metadata["_entity.pdbx_description"], strict=True))
    for entity, strands in zip(metadata["_entity_poly.entity_id"], metadata["_entity_poly.pdbx_strand_id"], strict=True):
        for chain in strands.split(","):
            print(f"auth chain {chain.strip()}: {descriptions[entity]}")
    for ligand in ligands:
        contacts = set()
        for atom in ligand:
            if atom.element not in {"H", "D"}:
                contacts.update(search.search(atom.coord, cutoff, level="R"))
        chains = sorted({residue.get_parent().id for residue in contacts})
        print(f"ATP {ligand.get_parent().id} {ligand.id[1]}: protein chains within "
              f"{cutoff:g} Å: {', '.join(chains) or 'none'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("structure", type=Path)
    parser.add_argument("--cutoff", type=float, default=4.0, help="Heavy-atom distance in Å")
    args = parser.parse_args()
    if args.cutoff <= 0:
        parser.error("--cutoff must be positive")
    report(args.structure, args.cutoff)
