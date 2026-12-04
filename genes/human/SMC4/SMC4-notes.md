# SMC4 manual review notes

Perplexity-lite deep research was unavailable in this runtime, including on a 2026-12-03 retry, so this review is based on the seeded UniProt, GOA, PAINT, Reactome and publication caches.

SMC4 is the SMC4 ATPase shared by condensin I and condensin II. UniProt records SMC4 as a central condensin subunit that heterodimerizes with SMC2, and the early human SMC study identified the hCAP-C/hCAP-E complex as the human counterpart of the XCAP-C/XCAP-E condensin complex required for mitotic chromosome condensation [PMID:9789013]. Kimura et al. purified human condensin from HeLa nuclear extracts and showed that it can reconstitute chromosome condensation in Xenopus egg extract [PMID:11136719].

The Onn et al. reconstitution paper supports SMC4 as the C-terminal kleisin-interacting SMC ATPase in both condensin I and condensin II [PMID:17268547]. Reactome rows place SMC4-containing condensin I and II in regulatory phosphorylation and centromere/chromatin-targeting events, but several Reactome event files expose only pathway-level summaries rather than a participant table showing the asserted cytosol compartment; those cytosol and nuclear-speck rows were kept undecided rather than over-read.

Ensembl-Compara mouse transfers to B-cell, cortex, V(D)J and generic cell-development terms were kept as non-core developmental consequences. They do not describe the direct chromosome-condensation activity of the human SMC4 product, but the mouse sources support condensin roles in neural stem cell divisions and Ig kappa locus structure; the GO:0071707 heavy-chain transfer was corrected to generic GO:0033152 because PMID:23531880 assayed Ig kappa light-chain V-J rearrangement.
