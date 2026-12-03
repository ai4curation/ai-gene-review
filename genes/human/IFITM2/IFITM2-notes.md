# IFITM2 notes

Manual curation for the PTHR13999 IFITM family used the cached GOA rows, UniProt records and primary PMID caches available in this worktree; no provider deep-research file was available.

IFITM2 is an interferon-induced CD225/dispanin antiviral effector that acts mainly from late endosomal and lysosomal membranes. The direct and propagated antiviral rows are kept when they describe host-mediated suppression of enveloped-virus invasion or negative regulation of viral genome replication; broad `GO:0009615` response-to-virus rows are marked too general beside those more informative terms.

The early family-cloning paper PMID:1906403 only establishes interferon induction of the IFITM locus from the abstract available here. It does not by itself make IFITM2 a participant in a broad immune response, so the immune-response TAS row is marked over-annotated and supported by the exact abstract sentence distinguishing 9-27/IFITM1, 1-8U/IFITM3 and 1-8D/IFITM2 induction.

PAINT node `PTN000360680` propagates `GO:0060337` type I interferon-mediated signaling pathway to IFITM1/2/3. The branch-level antiviral placement is sensible, but IFITM proteins are interferon-stimulated downstream antiviral effectors, not receptor-to-STAT signal transducers, so those rows are marked over-annotated with per-gene phylo receipts.
