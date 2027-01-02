# TXNRD2 manual notes

Perplexity deep research was unavailable in this environment, so this review used the seeded UniProt/GOA records, the cached abstracts/full-text papers, the Reactome R-HSA-3323050 event, and the PTHR42737 PAINT slice.

## Core function

TXNRD2 is the mitochondrial mammalian thioredoxin reductase. The original human cDNA paper identified an N-terminal mitochondrial targeting extension, showed that a human TrxR2-GFP fusion localizes to mitochondria, and showed that deleting the targeting sequence prevents that mitochondrial import [source: PMID:10215850 "Removal of the mitochondrial targeting sequence abolishes the mitochondrial translocation."]. The TXNRD2 catalytic activity row is supported by functional expression of a newly cloned human TR sequence, which increased thioredoxin reductase activity without increasing glutathione reductase activity [source: PMID:9923614 "Transient transfection of human embryonal kidney cells results in a 5-fold increase in thioredoxin reductase activity but no increase in glutathione reductase activity."].

Reactome R-HSA-3323050 places TXNRD2-catalyzed TXN2 reduction in the mitochondrial matrix and is the receipt for the core function's location. PMID:24601690 ties human TXNRD2 loss to adrenal disease and shows that TXNRD2 deficiency impairs redox homeostasis in a human adrenocortical cell line [source: PMID:24601690 "TXNRD2 deficiency leads to impaired redox homeostasis in a human adrenocortical cell line."].

## PAINT and propagated compartments

The PTHR42737 thioredoxin reductase and mitochondrion PAINT rows are appropriate for TXNRD2. The cytoplasm row is only a too-general ancestor of mitochondrial locations, and the cytosol row inherited from the same unresolved PTN001115370 node is over-annotated for the mitochondrial paralog.

Six GO_REF:0000107 Ensembl Compara rows transfer rat Txnrd2/Q9Z0J5 source annotations to axon, dendrite, neuronal cell body, protein-containing complex binding, response to selenium ion, and response to hyperoxia. QuickGO traces those rat RGD rows to PMID:20620191 for the three neuronal compartments, PMID:15792362 for the selenium response, and PMID:20493230 for the hyperoxia response; this review did not identify a rat primary paper supporting a specific transferable complex-binding function for the GO:0044877 row. The three neuronal compartments are over-annotated because mitochondrial TXNRD2 can occur in neuronal mitochondria but a rat CNS immunolocalization assay site should not propagate as a specific human functional location; the selenium and hyperoxia rows likewise transfer rat stimulus-response contexts rather than the conserved mitochondrial thioredoxin-reductase activity, and the protein-containing-complex-binding row is too generic to represent a TXNRD2 molecular function.
