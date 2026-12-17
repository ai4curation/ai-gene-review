# KDM7A notes

Manual review for the PTHR23123 KDM2/KDM7 family. External deep-research output was not available for this pass, so the review was built from the seeded UniProt and GOA records, the existing `interpro/panther/PTHR23123` family review, generated `KDM7A-phylo.yaml`, Reactome cache entries, and cached primary papers.

- PMID:20023638 gives the structural basis for KIAA1718/KDM7A substrate choice: the PHD finger reads H3K4me3 and the extended linker changes access of the JmjC domain to H3K9me2 versus H3K27me2.
- PMID:20194436 reports KDM7 activity against H3K9 and H3K27 methyl marks and zebrafish brain-development defects after KDM7 ortholog inhibition.
- PMID:20622853 supports the additional nucleosome-dependent H4K20me1 activity for KIAA1718/KDM7A.
- The cached full text for PMID:20622853 did not expose the direct KDM7A H3K36 assay even though UniProt summarizes H3K36me2 activity for KDM7A; the single H3K36 row was left `UNDECIDED` rather than borrowing H3K9/H3K27 support.
- No PAINT loss applies on the KDM7A lineage, and the PANTHER root pruning against diverged Epe1/FBXL19 clades does not alter KDM7A's active demethylase rows.
