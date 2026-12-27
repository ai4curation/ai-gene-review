# Las1 catalytic residues across the family

The budding-yeast Las1 structure identifies Arg129, His130 and His134 in the symmetric HEPN active pocket. “Both the crystal and cryo-EM structures show that the conserved catalytic residues Arg129, His130, His134 with two copies from two HEPN domains form a symmetric catalytic active pocket (Figure 5B, Figure 5—figure supplement 2).” [PMID 38180340](https://pubmed.ncbi.nlm.nih.gov/38180340/)

The unique sequence surrounding the three residues in UniProt P36146 maps them to columns 117, 118 and 122 of the PANTHER 19.0 alignment. The Unikonts branch retains all three residues in 47 of 48 sequences and the Bikonts branch in 55 of 56. Q5AY08 and A0A1S4DQU4 have alignment gaps at all three sites. The current Q5AY08 sequence also lacks the RHxxxH motif. UniProt retired the tobacco accession A0A1S4DQU4 when it ceased to be part of a reference proteome. These two records do not establish a lineage-wide loss of endonuclease activity.

Run the commands below at the repository root with the project Python environment. The alignment script reads the local PANTHER 19.0 SQLite and retrieves the yeast reference sequence. The other scripts retrieve the GO mapping lines, UniProt records and Reactome compartments used in the review. Compare standard output with the neighboring files of the same name.

```bash
python interpro/panther/PTHR15002/bioinformatics/family_sites.py
python interpro/panther/PTHR15002/bioinformatics/mappings.py
python interpro/panther/PTHR15002/bioinformatics/records.py
```
