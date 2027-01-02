"""Compare full precursors, and map sugar contacts from the GafA structure."""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import numpy as np


def download(url):
    with urlopen(url, timeout=60) as response:
        return response.read().decode()


def sequence(accession, version):
    record = SeqIO.read(StringIO(download(f"https://rest.uniprot.org/uniprotkb/{accession}.txt")), "swiss")
    assert record.id == accession and record.annotations["sequence_version"] == version
    return record.seq


def sugar_contacts(reference, aligner):
    cif = MMCIF2Dict(StringIO(download("https://files.rcsb.org/download/5OCP.cif")))
    ids = cif["_entity_poly.entity_id"]
    construct = cif["_entity_poly.pdbx_seq_one_letter_code_can"][ids.index("1")].replace("\n", "").strip()
    alignment = aligner.align(reference, construct)[0]
    coords = {j + 1: i + 1 for i, j in alignment.indices.T if i >= 0 and j >= 0}
    # label_seq_id numbers the deposited construct, including any expression tag.
    xyz = np.array([cif["_atom_site.Cartn_" + axis] for axis in "xyz"], dtype=float).T
    elements = np.array(cif["_atom_site.type_symbol"])
    chain = np.array(cif["_atom_site.auth_asym_id"]) == "A"
    keep = chain & ~np.isin(elements, ["H", "D"])
    ligands = keep & np.isin(cif["_atom_site.label_comp_id"], ["FUB", "AHR"])
    assert ligands.any()
    protein = keep & (np.array(cif["_atom_site.label_entity_id"]) == "1")
    positions = np.array(cif["_atom_site.label_seq_id"])[protein].astype(int)
    close = np.zeros(len(positions), dtype=bool)
    for atom in xyz[ligands]:
        close |= ((xyz[protein] - atom) ** 2).sum(axis=1) <= 4.0 ** 2
    contacts = sorted(set(positions[close]))
    assert all(construct[k - 1] == reference[coords[k] - 1] for k in contacts)
    return [coords[k] for k in contacts]


def main():
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_2372-uniprot.txt", "swiss")
    assert target.id == "Q88KB8" and target.annotations["sequence_version"] == 1
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    for acc, version in [("Q4KAG7", 2), ("A0ABV4VKB0", 1), ("P02925", 1), ("P39265", 1), ("P39325", 1)]:
        reference = sequence(acc, version)
        aln = aligner.align(reference, target.seq)[0]
        print(f"{acc}.{version}: {aln.counts().identities}/{aln.length} identical")
        if acc == "A0ABV4VKB0":
            target_positions = {i + 1: j + 1 for i, j in aln.indices.T if i >= 0 and j >= 0}
            for i in sugar_contacts(reference, aligner):
                j = target_positions.get(i)
                residue = f"{target.seq[j - 1]}{j}" if j else "gap"
                print(f"  {reference[i - 1]}{i} -> {residue}")


if __name__ == "__main__":
    main()
