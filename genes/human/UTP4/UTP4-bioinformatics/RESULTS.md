# UTP4 in the deposited human small-subunit processome

The authors deposited 7MQA with the title “Cryo-EM structure of the human SSU processome, state post-A1”. Entity 21 is “U3 small nucleolar RNA-associated protein 4 homolog”, UniProt Q969X6, author chain LN. The coordinates describe one post-A1 particle. [Structure](https://www.rcsb.org/structure/7MQA) · [Polymer entity 21](https://data.rcsb.org/rest/v1/core/polymer_entity/7MQA/21) · [Primary paper](https://pubmed.ncbi.nlm.nih.gov/34516797/)

The deposited `_entity.pdbx_description` values for entities 1, 2 and 3 are “5'ETS rRNA”, “18S rRNA” and “U3 snoRNA”. The analysis looks up each entity by its deposited description.

## Coordinate contacts

For model 1, select the non-hydrogen atoms of entity 21 and, separately, each RNA entity in the deposited mmCIF. For each RNA atom compute its nearest Euclidean distance to any selected UTP4 atom. Count RNA residues (author numbering within chain) having any atom within 4.0 Å. The contact counts describe the modeled portions of this particle. [Deposited coordinates](https://files.rcsb.org/download/7MQA.cif.gz)

The UTP4 chain contacts 12 5′ external transcribed spacer residues within 4.0 Å. The closest pair is LN ARG312 NH1 and L0 C434 OP1, separated by 2.75 Å.

No modeled 18S rRNA atom lies within 4.0 Å of UTP4. The closest pair is LN LYS193 CE and L1 C1542 OP1, separated by 53.94 Å.

No modeled U3 snoRNA atom lies within 4.0 Å of UTP4. The closest pair is LN SER177 CB and L2 G82 O6, separated by 23.87 Å.

## Reproduction

Download [7MQA.cif.gz](https://files.rcsb.org/download/7MQA.cif.gz) and run `python contacts.py 7MQA.cif.gz` in this directory with Biopython, NumPy and SciPy installed. The output gives the RNA, the number of contacting residues, the closest protein and RNA atoms, and their separation in ångströms.
