"""Map observed chain-A orthophosphate contacts to the PP_3818 precursor."""
from argparse import ArgumentParser
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def structure(code, directory):
    if directory:
        return MMCIF2Dict(directory / f"{code}.cif")
    with urlopen(f"https://files.rcsb.org/download/{code}.cif", timeout=60) as response:
        return MMCIF2Dict(StringIO(response.read().decode()))


def compare(code, target, aligner, directory):
    data = structure(code, directory)
    entity_index = next(i for i, ids in enumerate(data["_entity_poly.pdbx_strand_id"]) if "A" in ids.split(","))
    entity = data["_entity_poly.entity_id"][entity_index]
    construct = "".join(data["_entity_poly.pdbx_seq_one_letter_code_can"][entity_index].split())
    xyz = np.array([data["_atom_site.Cartn_" + axis] for axis in "xyz"], dtype=float).T
    chain = np.array(data["_atom_site.auth_asym_id"]) == "A"
    heavy = ~np.isin(data["_atom_site.type_symbol"], ["H", "D"])
    phosphate = chain & heavy & (np.array(data["_atom_site.label_comp_id"]) == "PO4")
    protein = chain & heavy & (np.array(data["_atom_site.label_entity_id"]) == entity)
    assert phosphate.any() and protein.any()
    positions = np.array(data["_atom_site.label_seq_id"])[protein].astype(int)
    contact = np.zeros(len(positions), dtype=bool)
    for atom in xyz[phosphate]:
        contact |= ((xyz[protein] - atom) ** 2).sum(axis=1) <= 4.0 ** 2

    alignment = aligner.align(construct, target)[0]
    pairs = {i + 1: j + 1 for i, j in alignment.indices.T if i >= 0 and j >= 0}
    print(f"{code} chain A: {alignment.counts().identities}/{len(pairs)} identical aligned residue pairs")
    identical = 0
    contacts = sorted(set(positions[contact]))
    for i in contacts:
        j = pairs.get(i)
        identical += bool(j and construct[i - 1] == target[j - 1])
        other = f"{target[j - 1]}{j}" if j else "gap"
        print(f"  {construct[i - 1]}{i} -> {other}")
    print(f"{identical}/{len(contacts)} contact positions identical")


def compare_wall_domain(target, aligner, directory):
    data = structure("3TD5", directory)
    construct = "".join(data["_entity_poly.pdbx_seq_one_letter_code_can"][0].split())
    pairs = {i + 1: j + 1 for i, j in aligner.align(construct, target)[0].indices.T if i >= 0 and j >= 0}
    residues = {author: int(seq) for chain, author, seq in zip(
        data["_atom_site.auth_asym_id"], data["_atom_site.auth_seq_id"], data["_atom_site.label_seq_id"]
    ) if chain == "A" and seq != "."}
    print("3TD5 chain A: diaminopimelate-site comparison (author numbering)")
    for position, expected in (("271", "D"), ("286", "R")):
        i = residues[position]
        assert construct[i - 1] == expected
        j = pairs.get(i)
        other = f"{target[j - 1]}{j}" if j else "gap"
        print(f"  {expected}{position} -> {other}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path, help="Directory of downloaded PDB mmCIF files")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "PP_3818-uniprot.txt"
    record = SeqIO.read(path, "swiss")
    assert record.id == "Q88GA6" and record.annotations["sequence_version"] == 1
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-10, extend_gap_score=-0.5)
    for pdb_id in ("9L8J", "4OMB", "4GD5"):
        compare(pdb_id, record.seq, aligner, args.cif_dir)
    compare_wall_domain(record.seq, aligner, args.cif_dir)
