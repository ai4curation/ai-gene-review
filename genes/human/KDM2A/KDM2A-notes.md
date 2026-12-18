# KDM2A notes

Manual review for the PTHR23123 KDM2/KDM7 family. External deep-research output was not available for this pass, so the review was built from the seeded UniProt and GOA records, the existing `interpro/panther/PTHR23123` family review, generated `KDM2A-phylo.yaml`, Reactome cache entries, and cached primary papers.

- PMID:16362057 establishes JHDM1A/KDM2A as an Fe(II)/2-oxoglutarate-dependent H3K36 demethylase.
- PMID:20417597 shows CXXC-dependent recruitment of KDM2A to unmethylated CpG islands and KDM2A-dependent exclusion of H3K36me2 from CpG-island chromatin.
- PMID:19001877 supports nuclear, nucleoplasmic, and centromeric-chromatin localization plus KDM2A-dependent repression of satellite transcripts.
- PMID:26037310 supports a KDM2A/FBXL11-specific circadian-clock regulatory role, but the paper argues that this role does not require the demethylase activity, so the circadian process rows were kept as non-core.
- The `GO:0031146` SCF-dependent proteasomal catabolic process row is overreaching for KDM2A because an F-box and SKP1/SCF association do not by themselves identify an endogenous KDM2A substrate whose proteasomal degradation was assayed.
