# MAN2C1 source records and family alignment

## Human annotation sources

Run `python records.py` from the repository environment to regenerate `records.tsv`. The table records the external2GO mappings, the ARBA conditions that match human Q9NTJ4, the human component of the Reactome catalyst, and the database cross-references for the two proteins on the smaller PANTHER root branch.

Reactome places the MAN2C1 reaction in the cytosol and represents its catalyst as a zinc complex. The human enzyme study separately reports stimulation by added cobalt. The localization assessment uses the compartment and the human-cell result. These sources do not establish which metal occupies the active site in living human cells. [Reactome reaction](https://reactome.org/content/detail/R-HSA-6799545) · [Human enzyme study](https://pubmed.ncbi.nlm.nih.gov/16848760/)

## PANTHER PTHR46017

Run `python family.py` from the repository environment with the PANTHER 19.0 release database in the checkout. The script checks the human sequence against the UniProt record, maps four feature positions into the alignment, and reports the number of release-tree leaves below each annotated PAINT node, both root branches and each subfamily's common ancestor. The family PAINT table contains all IBD records for nodes in this release tree from the 2026-08-28 PAINT archive.

Of the 61 aligned sequences, 58 have H, D, D and H at columns 185, 187, 297 and 505. Those columns correspond to human His260, Asp262, Asp372 and His577. All eight SF2 members retain this signature. A gap marks an unaligned position and cannot establish a loss of activity. The shared residues do not determine whether an enzyme normally acts on a free oligomannose glycan or participates in mannosylglycerate utilization.

The formal PAINT seeds for the root alpha-mannosidase gain all lie in the 59-leaf branch. CAZy's characterized GH38 table links the independently assayed archaeal enzyme to SSO3006, accession Q97UK5 and PMID:20696204. Its location on the two-leaf sister branch supplies direct evidence for that side of the root. [Archaeal substrate study](https://pubmed.ncbi.nlm.nih.gov/20696204/) · [CAZy characterized GH38 enzymes](https://www.cazy.org/GH38_characterized.html)
