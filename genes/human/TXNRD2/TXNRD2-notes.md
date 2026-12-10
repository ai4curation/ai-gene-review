# TXNRD2 manual notes

Perplexity deep research was unavailable in this environment, so this review used the seeded UniProt/GOA records, the cached abstracts/full-text papers, the Reactome R-HSA-3323050 event, and the PTHR42737 PAINT slice.

## Core function

TXNRD2 is the mitochondrial mammalian thioredoxin reductase. The original human cDNA paper identified an N-terminal mitochondrial targeting extension, showed that a human TrxR2-GFP fusion localizes to mitochondria, and showed that deleting the targeting sequence prevents that mitochondrial import [PMID:10215850, "Removal of the mitochondrial targeting sequence abolishes the mitochondrial translocation."]. The TXNRD2 catalytic activity row is supported by functional expression of a newly cloned human TR sequence, which increased thioredoxin reductase activity without increasing glutathione reductase activity [PMID:9923614, "Transient transfection of human embryonal kidney cells results in a 5-fold increase in thioredoxin reductase activity but no increase in glutathione reductase activity."].

Reactome R-HSA-3323050 places TXNRD2-catalyzed TXN2 reduction in the mitochondrial matrix and is the receipt for the core function's location. PMID:24601690 ties human TXNRD2 loss to adrenal disease and shows that TXNRD2 deficiency impairs redox homeostasis in a human adrenocortical cell line [PMID:24601690, "TXNRD2 deficiency leads to impaired redox homeostasis in a human adrenocortical cell line."].

## PAINT and propagated compartments

The PTHR42737 thioredoxin reductase and mitochondrion PAINT rows are appropriate for TXNRD2. The cytoplasm row is only a too-general ancestor of mitochondrial locations, and the cytosol row inherited from the same unresolved PTN001115370 node is over-annotated for the mitochondrial paralog.

Several Ensembl Compara rows transfer rat neuronal compartments, protein-containing complex binding, or selenium/hyperoxia response terms. I treated those as over-annotations because the accessible human evidence supports the mitochondrial matrix enzyme and mitochondrial redox homeostasis, not separate axon, dendrite, neuronal-cell-body, protein-containing-complex-binding, selenium-response, or hyperoxia-response functions.
