"""Locate 3H75 glycerol relative to the sugar site in 5OCP. Pass both RCSB mmCIF paths."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

from Bio.PDB import CEAligner, MMCIFParser
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from compare_receptors import sequence
import numpy as np
from scipy.spatial.distance import cdist


def chain_a_model(path):
    model = MMCIFParser(QUIET=True).get_structure(path, path)[0]
    for chain in list(model):
        if chain.id != "A":
            model.detach_child(chain.id)
    return model


def heavy(residue):
    return [atom for atom in residue.get_unpacked_list() if atom.element not in {"H", "D"}]


def distances(left, right):
    return cdist([atom.coord for atom in left], [atom.coord for atom in right])


def contacts(chain, ligand):
    near = []
    for residue in chain:
        if residue.id[0] != " " and residue.resname != "MSE":
            continue
        atoms = heavy(residue)
        dist = distances(atoms, ligand)
        if dist.min() <= 4:
            near.append(residue)
            i, j = np.unravel_index(dist.argmin(), dist.shape)
            print(f"{residue.resname}{residue.id[1]} {atoms[i].name} to "
                  f"{ligand[j].parent.resname}:{ligand[j].name} {dist[i, j]:.2f} Å")

    return near


def aligned_positions(aligner, source, target):
    alignment = aligner.align(source, target)[0]
    return {i + 1: j + 1 for i, j in alignment.indices.T if i >= 0 and j >= 0}


def map_pf5_contacts(cif, contacts):
    # Use deposited construct labels: author numbers differ from the current precursor.
    construct = cif["_entity_poly.pdbx_seq_one_letter_code_can"][0].replace("\n", "").strip()
    scheme = "_pdbx_poly_seq_scheme."
    to_label = {int(auth): int(label) for chain, auth, label in zip(
        cif[scheme + "asym_id"], cif[scheme + "pdb_seq_num"], cif[scheme + "seq_id"]
    ) if chain == "A"}
    pf5 = sequence("Q4KAG7", 2)
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_2372-uniprot.txt", "swiss")
    assert target.id == "Q88KB8" and target.annotations["sequence_version"] == 1
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    to_pf5 = aligned_positions(aligner, construct, pf5)
    to_target = aligned_positions(aligner, pf5, target.seq)
    for residue in contacts:
        auth = residue.id[1]
        label = to_label[auth]
        p = to_pf5[label]
        assert construct[label - 1] == pf5[p - 1]
        q = to_target.get(p)
        mapped = f"{target.seq[q - 1]}{q}" if q else "gap"
        print(f"3H75 {residue.resname}{auth} -> Q4KAG7.2 {pf5[p - 1]}{p} -> Q88KB8.1 {mapped}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pf5", help="3H75.cif")
    parser.add_argument("gafa", help="5OCP.cif")
    args = parser.parse_args()
    pf5, gafa = chain_a_model(args.pf5), chain_a_model(args.gafa)
    cif = MMCIF2Dict(args.pf5)
    conditions = cif["_exptl_crystal_grow.pdbx_details"][0]
    print("3H75 crystal growth:", conditions)
    glycerol = heavy(pf5["A"][("H_GOL", 402, " ")])
    sugar = [a for r in gafa["A"] if r.resname in {"FUB", "AHR"} for a in heavy(r)]
    print("3H75 glycerol contacts (author numbering)")
    map_pf5_contacts(cif, contacts(pf5["A"], glycerol))
    print("5OCP sugar contacts (author numbering)")
    contacts(gafa["A"], sugar)
    alignment = CEAligner()
    alignment.set_reference(gafa)
    alignment.align(pf5)
    print(f"Chain A CE superposition RMSD {alignment.rms:.2f} Å; "
          f"minimum glycerol to arabinofuranose distance {distances(glycerol, sugar).min():.2f} Å")


if __name__ == "__main__":
    main()
