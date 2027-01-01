# IFITM2 notes

Manual curation for the PTHR13999 IFITM family used the cached GOA rows, UniProt records and primary PMID caches available in this worktree; no provider deep-research file was available.

IFITM2 is an interferon-induced CD225/dispanin antiviral effector that acts mainly from late endosomal and lysosomal membranes. The direct and propagated antiviral rows are kept when they describe host-mediated suppression of enveloped-virus invasion or negative regulation of viral genome replication; broad `GO:0009615` response-to-virus rows are modified to the more informative `GO:0051607` defense-response-to-virus term when the row's evidence supports that replacement.

The early family-cloning paper PMID:1906403 only establishes interferon induction of the IFITM locus from the abstract available here. IFITM2 nevertheless acts as an interferon-induced antiviral effector, so the broad immune-response TAS row is kept as non-core rather than treated as one of the core viral-entry annotations.

PAINT node `PTN000360680` propagates `GO:0060337` type I interferon-mediated signaling pathway to IFITM1/2/3. The branch-level antiviral placement is sensible, but IFITM proteins are interferon-stimulated downstream antiviral effectors, not receptor-to-STAT signal transducers, so those rows are removed as `SOURCE_BAD` PAINT propagation with GO_CENTRAL `DELETE_ROW` source defects.
