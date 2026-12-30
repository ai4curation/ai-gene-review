# TADA2A manual notes

Deep-research generation was unavailable for this pass: the Falcon and Perplexity
providers were not installed in the shared runtime. The review therefore used cached
primary literature, the Swiss-Prot record, Reactome ATAC records, and the PTHR12374
PAINT slice directly.

TADA2A is ADA2-A, the ADA2 paralog specific to metazoan ATAC complexes. The decisive
family split is the Wang et al. ATAC/STAGA purification: native ATAC components
interacted with ADA2-A but not with ADA2-B or SPT3, and the conclusion explicitly
places ADA2-B in STAGA and ADA2-A in ATAC. Older PCAF-complex annotations to exact
`GO:0000124` SAGA complex were therefore marked over-annotated while `GO:0140672`
ATAC complex and the parent `GO:0070461` SAGA-type complex were kept.

The mitotic cell-division rows were kept as supported non-core ATAC biology. Orpinell
et al. report Ada2a/Ada3 RNAi phenotypes, mitotic-spindle localization of ATAC, Cyclin
A/Cdk2 acetylation, and downstream SIRT2/tubulin effects, but this branch is secondary
to the core nuclear ATAC role in chromatin-dependent Pol II transcription.

The ISS embryonic-development row was marked over-annotated. The accessible ATAC
development paper establishes that KAT14/ATAC2 is enzymatic and architectural for the
complex; it supports a role for the complex and ATAC2 in development rather than a
direct TADA2A embryonic-development function.
