# Comparing the Af293 protein with Aspergillus flavus DHFR

AFUA_2G08890 has 157 identical residues across 244 aligned residue pairs with the crystallized A. flavus DHFR. These are 64.3% of the paired residues. The alignment pairs 244 of the 252 Af293 residues, placing the similarity across nearly the entire protein. The crystal structure is of the A. flavus protein. [PDB 6DRS](https://www.rcsb.org/structure/6DRS)

I compared the SQ sequence of UniProtKB Q4X1T0 (sequence version 1) to the canonical polymer entity sequence of PDB 6DRS entity 1 (256 residues, including the terminal tag). I used the first optimal Biopython PairwiseAligner global alignment with BLOSUM62, a gap-open score of −10 and a gap-extension score of −0.5. It contained 157 identities, 87 substitutions and 20 gap positions. The denominator above excludes gap positions. [Deposited polymer entity](https://data.rcsb.org/rest/v1/core/polymer_entity/6DRS/1)

The A. flavus DHFR crystal contains the dinucleotide coenzyme, identified as NAP in PDB 6DRS. The entry includes one polymer entity, the fungal enzyme. The deposited ligand establishes binding in this structural homolog. [Deposited coenzyme](https://data.rcsb.org/rest/v1/core/nonpolymer_entity/6DRS/4)

## Reproduction

Run the following command from this directory in the repository environment. The script reads the adjacent UniProt flat file and the three local JSON files and prints the alignment counts, source organism, polymer entity IDs, and ligand.

```sh
uv run python compare_sequences.py
```

The polymer and ligand files are the deposited RCSB responses. The small entry extract contains the entry identifier and its complete list of polymer entity IDs. This last field establishes how many polymer entities the entry contains. The inputs can be retrieved independently with these commands.

```sh
curl -fsSL https://data.rcsb.org/rest/v1/core/polymer_entity/6DRS/1 -o 6DRS_polymer_1.json
curl -fsSL https://data.rcsb.org/rest/v1/core/nonpolymer_entity/6DRS/4 -o 6DRS_nonpolymer_4.json
curl -fsSL https://data.rcsb.org/rest/v1/core/entry/6DRS | jq -c '{rcsb_id,polymer_entity_ids:.rcsb_entry_container_identifiers.polymer_entity_ids}' > 6DRS_polymer_ids.json
```
