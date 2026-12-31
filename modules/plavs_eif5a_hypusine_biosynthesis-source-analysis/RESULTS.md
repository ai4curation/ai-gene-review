# Mapping the eIF5A hypusine acceptor to Sal-1

Sal-1 eIF5A A5K0E4 has a single copy of the human acceptor window TSKTGKHGHAK at residues 45–55. Its central Lys50 corresponds to the experimentally identified human hypusine site.

Park et al. sequenced the hypusine-containing peptide of eIF5A purified from human erythrocytes. The sequence they report places hypusine between Thr-Gly and His-Gly-His-Ala-Lys. The human P63241 feature table assigns that site to Lys50. Aksu et al. independently observed Hpu50 in an export complex containing recombinant human eIF5A. [Human peptide sequencing](https://pubmed.ncbi.nlm.nih.gov/3095320/) · [Complex structure](https://pubmed.ncbi.nlm.nih.gov/27306458/)

Run from the repository root with Biopython installed.

```sh
python modules/plavs_eif5a_hypusine_biosynthesis-source-analysis/acceptor_site.py
```

```text
P63241  154 aa  45-55  TSKTGKHGHAK  Lys50
A5K0E4  161 aa  45-55  TSKTGKHGHAK  Lys50
```

The comparison reads the hypusine coordinate from the tracked human UniProt record, takes the five flanking residues on each side and locates this window in both complete sequences. The P. vivax DHS assay measured incorporation into purified eIF5A. A site-resolved measurement on native Sal-1 eIF5A would establish which residue carries the modification in the parasite. [Parasite DHS assay](https://pubmed.ncbi.nlm.nih.gov/17042947/)
