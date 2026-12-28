# MN1 family membership and annotation sources

PANTHER release 19 places 21 sequences in SF0. One root branch contains 20 vertebrate sequences, including human MN1 and mouse Mn1. The other is the lancelet sequence A0A9J7LXY3. The current UniProt records confirm SF0 for these three proteins and zebrafish Mn1b (B8JKI7). F1RC69 appears in the release tree but has been deleted from UniProt.

From the repository root, with the PANTHER 19 release SQLite cache available, regenerate the tree rows with `python interpro/panther/PTHR15821/bioinformatics/family.py`. Run `python interpro/panther/PTHR15821/bioinformatics/sources.py` to retrieve the InterPro2GO and subcellular-location mappings and the current UniProt records. Their tab-delimited outputs are saved as `family.tsv` and `sources.tsv`.
