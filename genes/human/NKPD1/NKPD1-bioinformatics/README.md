# NKPD1 Walker A scan

Run `just scan` in this directory. The script reads the adjacent cached human UniProtKB flat file, checks its declared length and scans all overlapping windows for `[AG]....GK[ST]`. Supply a different UniProtKB flat file to scan another protein. The optional `--window FIRST LAST` displays a subsequence with 1-based inclusive coordinates. Python 3.13.15 was used with the standard library. The search pattern follows the [RCSB Walker A sequence-motif example](https://www.rcsb.org/docs/search-and-browse/advanced-search/sequence-motif-search).

The terminal-mismatch search accepts the same Walker A prefix followed by any residue other than serine or threonine. For Walker B the family paper gives `hhhhD[D/G]hD` and also reports alanine in animals at the sixth position. The search uses `[ACFILMVWY]` for hydrophobic residues and allows D, G or A at position six. These explicit string searches neither align the sequences nor measure catalysis. [Aravind et al.](https://pubmed.ncbi.nlm.nih.gov/15128444/)

The `scan` recipe runs `just control` first. It checks that human HRAS in its tracked UniProt record gives GAGGVGKS at residues 10–17. HRAS is a Walker A positive control. It belongs to a different NTPase family.
