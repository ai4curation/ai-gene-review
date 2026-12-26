# UTP11 in the deposited human small-subunit processome

The authors deposited 7MQA with the title “Cryo-EM structure of the human SSU processome, state post-A1”. Entity 67 is “Probable U3 small nucleolar RNA-associated protein 11”, UniProt Q9Y3A2, author chain SY. The coordinates describe one post-A1 particle. [Structure](https://www.rcsb.org/structure/7MQA) · [Polymer entity 67](https://data.rcsb.org/rest/v1/core/polymer_entity/7MQA/67) · [Primary paper](https://pubmed.ncbi.nlm.nih.gov/34516797/)

The deposited `_entity.pdbx_description` values for entities 1, 2 and 3 are “5'ETS rRNA”, “18S rRNA” and “U3 snoRNA”. The analysis looks up each entity by its deposited description.

## Coordinate contacts

For model 1, select the non-hydrogen atoms of entity 67 and, separately, each RNA entity in the deposited mmCIF. For each RNA atom compute its nearest Euclidean distance to any selected UTP11 atom. Count RNA residues (author numbering within chain) having any atom within 4.0 Å. The contact counts describe the modeled portions of this particle. [Deposited coordinates](https://files.rcsb.org/download/7MQA.cif.gz)

No modeled 5′ external transcribed spacer atom lies within 4.0 Å of UTP11. The closest pair is SY LYS246 NZ and L0 G446 O6, separated by 24.88 Å.

The UTP11 chain contacts 20 18S rRNA residues within 4.0 Å. The closest pair is SY ARG12 NH2 and L1 OMC621 O4', separated by 2.34 Å.

The UTP11 chain contacts 11 U3 snoRNA residues within 4.0 Å. The closest pair is SY LYS103 NZ and L2 C209 OP1, separated by 2.71 Å.

## Reproduction

Download [7MQA.cif.gz](https://files.rcsb.org/download/7MQA.cif.gz) and run `python contacts.py 7MQA.cif.gz` in this directory with Biopython, NumPy and SciPy installed. The output gives the RNA, the number of contacting residues, the closest protein and RNA atoms, and their separation in ångströms.
