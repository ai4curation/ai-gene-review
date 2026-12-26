"""Compare the Sal-1 eS1 record with the deposited 3D7 eS1 polymer sequence."""

import argparse
import json
from pathlib import Path

from Bio import SeqIO


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entity_json", type=Path, help="RCSB core/polymer_entity/3J7A/2 JSON")
    args = parser.parse_args()
    entity = json.loads(args.entity_json.read_text())
    ids = entity["rcsb_polymer_entity_container_identifiers"]
    if (ids["entry_id"], ids["entity_id"]) != ("3J7A", "2"):
        parser.error("Supply PDB 3J7A polymer entity 2.")
    gene_dir = Path(__file__).resolve().parents[1]
    target = SeqIO.read(gene_dir / "PVX_095080-uniprot.txt", "swiss")
    deposited = entity["entity_poly"]["pdbx_seq_one_letter_code_can"].replace("\n", "")
    # These two full-length records have equal lengths and share both termini.
    if len(target.seq) != len(deposited):
        parser.error("Sequence lengths changed. Reassess the ungapped comparison.")
    matches = sum(a == b for a, b in zip(str(target.seq), deposited))
    accessions = [x["database_accession"] for x in ids["reference_sequence_identifiers"]
                  if x["database_name"] == "UniProt"]
    print("# Sal-1 comparison with the deposited 3D7 eS1 chain\n")
    print(f'{ids["entry_id"]} entity {ids["entity_id"]}, author chain {", ".join(ids["auth_asym_ids"])}, '
          f'is {entity["rcsb_polymer_entity"]["pdbx_description"]} from '
          f'{entity["rcsb_entity_source_organism"][0]["ncbi_scientific_name"]} ({", ".join(accessions)}).')
    print(f'{target.id} and the deposited polymer sequence match at {matches} of '
          f'{len(deposited)} positions in a full-length, ungapped comparison.')


if __name__ == "__main__":
    main()
