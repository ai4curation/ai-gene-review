# Human uS17m in the mitochondrial small ribosomal subunit

PDBe maps author chain AN to Q9Y2R5 in both human structures. The observed residues span 5–111 in 3J9M and 4–113 in 7QI4. RCSB links each deposition to its primary publication. [Chain mappings and citations](chains.tsv)

The Arg73 NH2–G769 OP2 contact measures 2.57 Å in 3J9M and 2.35 Å in 7QI4. The same models have 46 and 50 distinct protein residue–RNA nucleotide pairs within 4 Å. The models differ at Arg5. The nearest nucleotide atom to NH1 is 9.55 Å away in 3J9M and 2.59 Å away in 7QI4. These distances refer to deposited conformations. [Coordinate results and input hashes](structure.txt)

All eleven Reactome events listed in the imported inner-membrane annotations contain the Q9Y2R5 entity through the mitochondrial 28S subunit. Each output row gives the complete participant path. [Reactome results](participants.tsv)

## Reproduction

Run from the repository root using the project environment. The coordinate script reads model 1 heavy atoms in the primary conformation and uses author chain and residue numbering.

```sh
b=genes/human/MRPS17/MRPS17-bioinformatics
python "$b/chains.py" > chains.tsv
python "$b/structure.py" > structure.txt
python "$b/participants.py" > participants.tsv
```
