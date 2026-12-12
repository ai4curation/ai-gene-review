# TWIST1 notes

Manual review notes for the TWIST1/TWIST2 PTHR23349 family pass.

## Research generation

`just deep-research-falcon human TWIST1 --fallback perplexity-lite` failed because the Falcon/agentapi provider stack was unavailable in this runtime. I therefore reviewed the seeded GOA rows directly from the cached PubMed, UniProt, Reactome and PAINT records and recorded manual literature decisions in this notes file.

## Functional synthesis

TWIST1 is a nuclear bHLH transcription factor. PMID:17332325 reports in its abstract that Twist bound to E-box elements on AKT2 promoter and enhanced its transcriptional activity. PMID:27027434 reports by full-text ChIP-seq/ChIP-qRT-PCR that ChIP-seq analysis indicated that Twist1 could directly bind to the promoter region of miR-26b- 5p and the results were validated by ChIP-qRT-PCR.

The PTHR23349 PAINT root IBD for GO:0032502 developmental process is the remaining TOO_DEEP call because the developmental seeds sit under PTN000598211 below the Cryptococcus outgroup. The root IBDs for GO:0000977, GO:0000981, GO:0005634 and GO:0006357 are kept as plausible generic bHLH transcription-factor annotations.
