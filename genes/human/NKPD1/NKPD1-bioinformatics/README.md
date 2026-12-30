# NKPD1 Walker motif scan

Run `just scan` in this directory. The script reads the adjacent cached human UniProtKB flat file, checks its declared length and scans all overlapping windows for `[AG]....GK[ST]`. Supply a different UniProtKB flat file to scan another protein. The optional `--window FIRST LAST` displays a subsequence with 1-based inclusive coordinates. Python 3.13.15 was used with the standard library. The search pattern follows the [RCSB Walker A sequence-motif example](https://www.rcsb.org/docs/search-and-browse/advanced-search/sequence-motif-search).

The terminal-mismatch search accepts the same Walker A prefix followed by any residue other than serine or threonine. For Walker B the family paper gives `hhhhD[D/G]hD` and also reports alanine in animals at the sixth position. The search uses `[ACFILMVWY]` for hydrophobic residues and allows D, G or A at position six. These explicit string searches neither align the sequences nor measure catalysis. [Aravind et al.](https://pubmed.ncbi.nlm.nih.gov/15128444/)

The `scan` recipe runs `just control` first. It checks that human HRAS in its tracked UniProt record gives GAGGVGKS at residues 10–17. HRAS is a Walker A positive control. It belongs to a different NTPase family.

The control recipe also fetches the archived human KIDINS220 entry Q9ULH0 (version 183) and requires VVIIDGLD at 770–777 from the Walker B scan. The hydrophobic class excludes glycine, threonine, proline and serine in the five hydrophobic positions. The sixth position separately allows glycine. A single positive member demonstrates detection of this instance and leaves sensitivity to divergent motifs unmeasured.
