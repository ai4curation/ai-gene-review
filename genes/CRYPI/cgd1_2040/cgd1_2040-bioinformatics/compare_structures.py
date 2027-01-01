"""Summarize metal contacts and align the deposited protein sequences.

Run with the repository Python environment from any directory. mmCIF label
sequence IDs refer to the deposited polymers, not the UniProt sequence.
"""
from io import StringIO
from pathlib import Path
from urllib.request import urlopen
import gzip

from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from Bio import SeqIO


def structure(pdb_id):
    url = f"https://files.rcsb.org/download/{pdb_id.upper()}.cif.gz"
    with urlopen(url, timeout=30) as response:
        return MMCIF2Dict(StringIO(gzip.decompress(response.read()).decode()))


def metal_contacts(data, metal, chain_id):
    fields = ["conn_type_id", "ptnr1_label_asym_id", "ptnr1_label_comp_id",
              "ptnr1_label_seq_id", "ptnr2_label_comp_id"]
    columns = [data["_struct_conn." + field] for field in fields]
    return sorted({(ligand, int(seq_id)) for kind, chain, ligand, seq_id, ion in zip(*columns)
                   if kind == "metalc" and chain == chain_id and ion == metal and seq_id.isdigit()},
                  key=lambda contact: contact[1])


def polymer(data):
    return "".join(data["_entity_poly.pdbx_seq_one_letter_code_can"][0].split())


if __name__ == "__main__":
    cp = structure("6P0Y")
    lm = structure("3HQP")
    reference = Path(__file__).resolve().parents[1] / "cgd1_2040-uniprot.txt"
    iowa = str(SeqIO.read(reference, "swiss").seq)
    enzyme = polymer(cp)
    first = iowa.index(enzyme) + 1
    print(f"6P0Y matches Q5CSM7 residues {first}–{first + len(enzyme) - 1} exactly.")
    for chain in ("A", "B"):
        for ion in ("K", "MG"):
            contacts = metal_contacts(cp, ion, chain)
            print(f"6P0Y chain {chain} direct protein contacts to {ion}: {contacts}")
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    aligned = aligner.align(polymer(lm), enzyme)[0].indices
    for ligand, position in metal_contacts(lm, "MG", "A"):
        column = list(aligned[0]).index(position - 1)
        target = aligned[1][column]
        assert target >= 0
        print(f"3HQP {ligand} {position} aligns to Q5CSM7 {enzyme[target]} {target + first}.")
