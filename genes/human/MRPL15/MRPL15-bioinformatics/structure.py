"""Measure model 1 heavy-atom contacts using author chain and residue identifiers."""

import argparse
import csv
from collections import defaultdict
from gzip import decompress
from hashlib import sha256
from io import StringIO
from pathlib import Path

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def coordinates(pdb, directory):
    name = pdb.lower() + ".cif.gz"
    local = directory / name if directory else None
    if local and local.exists():
        raw = local.read_bytes()
    else:
        response = requests.get(
            f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{name[1:3]}/{name}",
            timeout=90,
        )
        response.raise_for_status()
        raw = response.content
    print(pdb, "mmCIF.gz sha256", sha256(raw).hexdigest(), sep="\t")
    cif = MMCIF2Dict(StringIO(decompress(raw).decode()))
    cols = "pdbx_PDB_model_num label_alt_id label_seq_id auth_asym_id auth_seq_id label_comp_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    chains = defaultdict(list)
    for model, alt, polymer_position, chain, pos, res, atom, element, x, y, z in zip(
        *(cif["_atom_site." + col] for col in cols)
    ):
        if (
            model == "1"
            and alt in (".", "A")
            and element not in ("H", "D")
            and polymer_position not in (".", "?")
        ):
            chains[chain].append(
                ((int(pos), res, atom), (float(x), float(y), float(z)))
            )
    return chains


def contact(pdb, label, protein_chain, protein, target, chain):
    a, b = (cKDTree([xyz for _, xyz in group]) for group in (protein, target))
    distances, indices = b.query(a.data)
    i = int(np.argmin(distances))
    pairs = {
        (protein[k][0][0], target[j][0][0])
        for k, hits in enumerate(a.query_ball_tree(b, 4.0))
        for j in hits
    }

    def atom(spec):
        pos, res, name = spec
        return f"{res}{pos} {name}"

    print(
        pdb,
        label,
        protein_chain + " " + atom(protein[i][0]),
        chain + " " + atom(target[indices[i]][0]),
        f"{distances[i]:.2f} Å",
        f"{len(pairs)} residue pairs within 4 Å",
        sep="\t",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--coordinate-dir", type=Path, help="Optional directory with pdb.cif.gz files"
    )
    args = parser.parse_args()

    with Path(__file__).with_name("entities.tsv").open() as stream:
        entities = [
            row for row in csv.reader(stream, delimiter="\t") if row[0] == "molecule"
        ]
    for pdb in ("3J7Y", "6ZM5", "7QI4"):
        molecules = [row for row in entities if row[1] == pdb]
        (protein_chain,) = [r[5] for r in molecules if "Q9P015" in r[6].split(",")]
        (rna_chain,) = [
            r[5] for r in molecules if r[3] == "polyribonucleotide" and "16S" in r[4]
        ]
        chains = coordinates(pdb, args.coordinate_dir)
        protein = chains[protein_chain]
        ligands = [(rna_chain, "16S rRNA")]
        ligands.extend(
            (r[5], "modeled mRNA") for r in molecules if r[4] == "Messenger RNA"
        )
        ligands.extend(
            (r[5], "OXA1L") for r in molecules if "Q15070" in r[6].split(",")
        )
        for chain_id, name in ligands:
            contact(
                pdb,
                "uL15m / " + name,
                protein_chain,
                protein,
                chains[chain_id],
                chain_id,
            )
        for position, atom, nucleotide in [(59, "NH1", 2016), (196, "NE", 1760)]:
            site = [a for a in protein if a[0] == (position, "ARG", atom)]
            phosphate = [
                a
                for a in chains[rna_chain]
                if a[0][0] == nucleotide and a[0][2] in ("OP1", "OP2")
            ]
            if site and phosphate:
                contact(
                    pdb,
                    f"Arg{position} / 16S phosphate",
                    protein_chain,
                    site,
                    phosphate,
                    rna_chain,
                )


if __name__ == "__main__":
    main()
