# KDM2B notes

Manual review for the PTHR23123 KDM2/KDM7 family. External deep-research output was not available for this pass, so the review was built from the seeded UniProt and GOA records, the existing `interpro/panther/PTHR23123` family review, generated `KDM2B-phylo.yaml`, Reactome cache entries, and cached primary papers.

- PMID:17994099 identifies KDM2B/JHDM1B/FBXL10 as a nucleolar JmjC-family repressor of ribosomal RNA genes.
- PMID:26237645 supports the H3K36me2-demethylase activity of KDM2B in the DNA-damage setting through fumarate-sensitive KDM2B inhibition.
- PMID:29276034 provides the CXXC-domain DNA-binding basis for the unmethylated-CpG rows.
- PMID:16943429, PMID:22325352, and PMID:27568929 ground the PRC1.1/BCOR/PCGF1 complex rows. KDM2B is the DNA-binding subunit that links CpG islands to noncanonical PRC1.1.
- KDM2B also binds SKP1 through its F-box and can be coupled to an SCF ubiquitin ligase, but the generic SCF-dependent proteasomal catabolic-process row was marked over-annotated because the seeded evidence does not identify a native substrate whose degradation is carried out by a normal KDM2B SCF complex.
- Row-specific Kdm2b mouse evidence in PMID:21220025 supports neural-tube closure, neural progenitor apoptosis/proliferation, and retinal coloboma as non-core phenotype-level outputs of KDM2B chromatin regulation. The cached abstract does not name the ventricle, forebrain/midbrain/hindbrain, midbrain-hindbrain boundary, or spermatogenesis transfers, so those rows were left unresolved.
