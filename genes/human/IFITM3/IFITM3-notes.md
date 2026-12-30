# IFITM3 notes

Manual curation for the PTHR13999 IFITM family used the cached GOA rows, UniProt records and primary PMID caches available in this worktree; no provider deep-research file was available.

IFITM3 is the endolysosomal IFITM antiviral effector. Its best-supported core function is inhibition of viral envelope fusion from late endosome and lysosome membranes, with plasma-membrane and early-endosome localization kept as real but non-core pools.

The early family-cloning paper PMID:1906403 only establishes interferon induction of the IFITM locus from the abstract available here. IFITM3 nevertheless acts as an interferon-induced antiviral effector, so the broad immune-response TAS row is kept as non-core rather than treated as one of the core viral-entry annotations.

PAINT node `PTN000360680` propagates `GO:0060337` type I interferon-mediated signaling pathway to IFITM1/2/3. The branch-level antiviral placement is sensible, but IFITM proteins are interferon-stimulated downstream antiviral effectors, not receptor-to-STAT signal transducers, so those rows are removed as `SOURCE_BAD` PAINT propagation with GO_CENTRAL `DELETE_ROW` source defects.
