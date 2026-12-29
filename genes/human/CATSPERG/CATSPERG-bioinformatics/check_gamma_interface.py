"""Map the mouse gamma-loop and count pore contacts in the deposited 7EEB monomer."""

import gzip
import sys

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def gamma_loop():
    release = PantherRelease()
    family = "PTHR14327"
    tree = release.tree(family)
    sequences = release.sequences(family)
    alignment = release.alignment(family)
    donor = next(n for n in tree.leaves_below(tree.root) if tree.leaf(n).accession == "C6KI89")
    def embedding(node):
        return embed_row(alignment[node], sequences[tree.nodes[node].long_id])
    columns = [column_of_position(embedding(donor), pos) for pos in (280, 281, 282, 283)]
    print("accession", "species", "length", "mouse_280_to_283", sep="\t")
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        sites = embedding(node)
        labels = []
        for col in columns:
            pos, certain = sites[col]
            labels.append(f"{alignment[node][col]}{pos}" + ("" if certain else "?") if pos else "gap")
        print(leaf.accession, leaf.organism, len(sequences[tree.nodes[node].long_id]), ",".join(labels), sep="\t")


def pore_contacts(path):
    with gzip.open(path, "rt") as stream:
        cif = MMCIF2Dict(stream)
    chains = np.asarray(cif["_atom_site.auth_asym_id"])
    atoms = np.asarray(cif["_atom_site.type_symbol"])
    proteins = np.asarray(cif["_atom_site.group_PDB"]) == "ATOM"
    coords = np.column_stack([cif["_atom_site.Cartn_" + axis] for axis in "xyz"]).astype(float)
    entity_ids = dict(zip(cif["_entity_poly.pdbx_strand_id"], cif["_entity_poly.entity_id"]))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    def coordinates(chain):
        return coords[(chains == chain) & proteins & (atoms != "H")]
    print("gamma_chain", "pore_chain", "pore_entity", "closest_A", "gamma_atoms_within_4.5A", sep="\t")
    for pore in "ABCD":
        distances, _ = cKDTree(coordinates(pore)).query(coordinates("F"))
        print("F", pore, names[entity_ids[pore]], f"{distances.min():.2f}", sum(distances <= 4.5), sep="\t")


if __name__ == "__main__":
    gamma_loop()
    pore_contacts(sys.argv[1])
