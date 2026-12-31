"""Compare the ANKA UniProt sequence to PDB 2FDS using the deposited SIFTS span.

Run from the repository Python environment. The target is the tracked UniProt
record beside this folder. All PDB metadata come from the RCSB Data API.
"""
from pathlib import Path

import requests
from Bio import SeqIO


def rcsb(path):
    response = requests.get(f"https://data.rcsb.org/rest/v1/core/{path}", timeout=30)
    response.raise_for_status()
    return response.json()


def main():
    folder = Path(__file__).resolve().parents[1]
    target = SeqIO.read(folder / f"{folder.name}-uniprot.txt", "swiss")
    entry = rcsb("entry/2FDS")
    entity = rcsb("polymer_entity/2FDS/1")
    alignment, = [item for item in entity["rcsb_polymer_entity_align"]
                  if item["reference_database_name"] == "UniProt"]
    span, = alignment["aligned_regions"]
    first = span["entity_beg_seq_id"]
    length = span["length"]
    sequence = entity["entity_poly"]["pdbx_seq_one_letter_code_can"]
    segment = sequence[first - 1:first - 1 + length]
    start = str(target.seq).find(segment)
    if len(segment) != length or start < 0 or str(target.seq).count(segment) != 1:
        raise ValueError("The deposited reference span does not match one exact target segment.")
    source, = entity["entity_src_gen"]
    ligand_ids = entry["rcsb_entry_container_identifiers"]["non_polymer_entity_ids"]
    ligands = [rcsb(f"nonpolymer_entity/2FDS/{key}")["pdbx_entity_nonpoly"] for key in ligand_ids]

    print("# PDB 2FDS and the ANKA reference sequence\n")
    print(f'Entity 1 is {entity["rcsb_polymer_entity"]["pdbx_description"]} from '
          f'{source["pdbx_gene_src_scientific_name"]}, expressed in {source["pdbx_host_org_scientific_name"]}.')
    print(f'SIFTS maps this entity to UniProtKB:{alignment["reference_database_accession"]}. '
          f'Entity positions {first}–{first + length - 1} exactly match residues {start + 1}–{start + length} '
          f'of {target.id} ({length} of {len(target.seq)} ANKA residues).')
    print(f'The structure was determined by {entry["exptl"][0]["method"]} at '
          f'{entry["rcsb_entry_info"]["resolution_combined"][0]} Å. '
          f'The nonpolymer entity list contains {", ".join(x["name"] for x in ligands)}.')


if __name__ == "__main__":
    main()
