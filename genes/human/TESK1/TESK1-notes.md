# TESK1 curation notes

Deep research from the external providers was not available for this batch; this review was built from the cached GOA/UniProt records, the PANTHER PAINT placement for PTHR46485, Reactome event summaries, and primary PubMed caches fetched with `just fetch-pmid`.

TESK1 is the better-characterized member of the testis-specific kinase branch of PTHR46485. The 1995 cloning paper found human and rat TESK1 and showed serine/threonine kinase activity for TESK1 expressed in COS cells with myelin basic protein as substrate [PMID:8537404]. Subsequent work showed that TESK1, like LIM kinases, phosphorylates cofilin at Ser-3 and drives focal adhesion/stress-fiber changes [PMID:11418599, PMID:15584898]. The cofilin Ser-3 kinase activity and actin cytoskeleton organization are therefore core.

TESK1's historical "testis-specific" name overstates present functional knowledge. The original rat/mouse data placed TESK1 mRNA mainly in round spermatids [PMID:8537404], while later work noted that TESK1 is present in multiple cell types and proposed a broader actin/cell-spreading function [PMID:15584898]. Existing human spermatogenesis rows based on the 1995 expression paper should be kept as non-core rather than treated as experimentally proven human spermatogenesis function.

The Spry4 paper directly supports TESK1 cytoplasmic vesicle localization and regulation of substrate adhesion-dependent cell spreading: Spry4 bound TESK1 on vesicular cytoplasmic structures, inhibited TESK1 kinase activity, and reversed TESK1-supported spreading on laminin [PMID:15584898]. Reactome's PARVA/TESK1 event summarizes a separate PARVA inhibition mechanism but is narrower than the core cofilin-kinase activity and should be non-core.

The ciliogenesis/YAP/TAZ/ciliary-vesicle paper supports TESK1 in a centrosome/ciliary-vesicle pathway alongside LIMK2 [PMID:25849865]. The podocyte paper shows TESK1 expression in mouse and human podocytes and a role in regulating cofilin phosphorylation and podocyte motility [PMID:30115939], but GOA currently has only orthology-derived podocyte cell migration rows; these are plausible and non-core rather than direct human experimental rows.
