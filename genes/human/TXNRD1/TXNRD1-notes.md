# TXNRD1 manual notes

Perplexity deep research was unavailable in this environment, so this review used the seeded UniProt/GOA records, the cached abstracts/full-text papers, Reactome event caches, and the PTHR42737 PAINT slice.

## Core function

TXNRD1 is the cytosolic, selenocysteine-containing mammalian thioredoxin reductase. The original human lung adenocarcinoma purification reported a 57 kDa selenoprotein homodimer containing FAD that catalyzed NADPH-dependent DTNB reduction and thioredoxin-dependent insulin reduction [source: PMID:8577704 "The selenoprotein contains FAD as a prosthetic group and catalyzes NADPH-dependent reduction of 5,5'-dithiobis(2-nitrobenzoic acid) (DTNB), and reduction of insulin in the presence of thioredoxin (Trx)."]. The hTrxR1 Sec-to-Cys crystal structure confirmed a homodimeric FAD/NADP(+) flavoprotein and supports the FAD and homodimer rows [source: PMID:17512005 "Here we report the first crystal structure of hTrxR1 (Sec-->Cys) in complex with FAD and NADP(+)"].

UniProt records H2O2/NADPH peroxidase chemistry from mammalian TrxR mutagenesis, and the cached abstract shows H2O2 was a substrate for wild-type rat recombinant TrxR but not for selenocysteine mutants [source: PMID:10849437 "Whereas H(2)O(2) was a substrate for the wild type enzyme, all mutant enzymes lacked hydroperoxidase activity."]. Because UniProt reports a 2.5 mM K_m for H2O2, I treated this as a weak in vitro activity rather than a human TXNRD1 function.

## Isoforms and locations

The reviewed core location is cytosol, supported most directly by Reactome R-HSA-73646's cytosolic TXNRD1 thioredoxin-reduction event. Isoform-specific locations were reviewed row by row: TrxR1b colocalizes with ESR1/ESR2 in nuclei after estradiol treatment and supports a non-core nucleus call [source: PMID:15199063 "Confocal microscopy analysis showed nuclear colocalization of the TrxR1b with both estrogen receptor alpha and beta in estradiol-17beta-treated cells."], while isoform 1 and TXNRD1_v3 GFP-fusion cytoplasm rows are broad parents of the accepted cytosol site [source: PMID:18042542 "green fluorescent protein fusions with the complete TXNRD1_v3 protein or with only its Grx domain localized to distinct cellular sites in proximity to actin"].

## PAINT and secondary processes

The PTHR42737 PAINT row for GO:0004791 is sound for high-Mr thioredoxin reductases. The root cytoplasm row is broad and becomes `TOO_GENERAL` in the gene once a cytosol row is accepted. The mitochondrial IBA inherited from PTN001115370 is over-annotated for TXNRD1 because the mitochondrial paralog is TXNRD2.

Reactome supports the two methylselenol-cycle secondary reactions by TXNRD1, so the corresponding selenium-process and reductase rows are retained as non-core. Reactome expression or methylselenol events whose cached summaries did not state cytosol were accepted for cytosol only where the rows also cite the cytosolic R-HSA-73646 TXNRD1 thioredoxin-reduction event.
