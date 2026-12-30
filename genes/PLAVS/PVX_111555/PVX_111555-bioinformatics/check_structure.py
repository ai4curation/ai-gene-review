"""Compare the 2FFC polymer with the gene's cached UniProt sequence.

Run this script from the repository Python environment and redirect output to
RESULTS.md. RCSB entry, polymer and ligand records are retrieved by accession.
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
    record = SeqIO.read(folder / f"{folder.name}-uniprot.txt", "swiss")
    target = str(record.seq)
    entry = rcsb("entry/2FFC")
    entity = rcsb("polymer_entity/2FFC/1")
    source = entity["entity_src_gen"][0]
    sequence = entity["entity_poly"]["pdbx_seq_one_letter_code_can"]
    ligand_ids = entry["rcsb_entry_container_identifiers"]["non_polymer_entity_ids"]
    ligands = [rcsb(f"nonpolymer_entity/2FFC/{key}")["pdbx_entity_nonpoly"] for key in ligand_ids]
    # The recombinant N terminus includes a tag. Omit the native initiator
    # methionine; its position relative to the tag is ambiguous.
    core = target[1:]
    # Compare the contiguous construct segment with the most matches to the
    # UniProt sequence after the initiator. Fail if that segment cannot be placed uniquely.
    scores = [sum(a == b for a, b in zip(core, sequence[i:i + len(core)]))
              for i in range(len(sequence) - len(core) + 1)]
    if not scores or scores.count(max(scores)) != 1:
        raise ValueError("Cannot place the complete target uniquely inside the PDB entity.")
    offset = scores.index(max(scores))
    segment = sequence[offset:offset + len(core)]
    differences = [f"{a}{i}{b}" for i, (a, b) in enumerate(zip(core, segment), 2) if a != b]
    print("# PDB 2FFC and the Sal-1 reference protein")
    print()
    print(f'Entity 1 is {entity["rcsb_polymer_entity"]["pdbx_description"]} from '
          f'{source["pdbx_gene_src_scientific_name"]}, expressed in '
          f'{source["pdbx_host_org_scientific_name"]} {source["pdbx_host_org_strain"]}.')
    print(f'PDB 2FFC reports {entry["exptl"][0]["method"]} at '
          f'{entry["rcsb_entry_info"]["resolution_combined"][0]} Å; '
          f'the deposited nonpolymer is {", ".join(x["name"] + " (" + x["comp_id"] + ")" for x in ligands)}.')
    print(f'Residues 2–{len(target)} of the Sal-1 '
          f'{record.id} entry match {max(scores)} of {len(core)} aligned positions in the deposited '
          f'polymer (entity positions {offset + 1}–{offset + len(core)}).')
    print("Differences in the aligned segment in target numbering, from UniProt to PDB: " + (", ".join(differences) or "none") + ".")
    print(f'The depositor cites PMID:{entry["rcsb_primary_citation"]["pdbx_database_id_PubMed"]}.')


if __name__ == "__main__":
    main()
