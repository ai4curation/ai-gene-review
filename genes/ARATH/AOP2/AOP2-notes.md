# AOP2 (Q945B5, At4g03060; Cvi functional allele) review notes

## Session 2026-09-30

No falcon deep-research file was present during review.

### Entry identity
- Q945B5 is the functional Cvi allele (432 aa). Columbia AOP2 (Q9ZTA2) has a 5-bp deletion
  and frameshift [source: PMID:20699011 "which is in agreement with the Col AOP2 gene product (AOP2-3) having been reported as non-functional"].

### Function
- 2-ODD converting methylsulfinylalkyl to alkenyl glucosinolates [source: PMID:11251105 "we show that AOP2 catalyzes the conversion of methylsulfinylalkyl glucosinolates to alkenyl glucosinolates"].
- E. coli-expressed AOP2: 3-MSP -> allyl, 4-MSB -> 3-butenyl, confirmed by LC-MS
  [source: PMID:11251105 "This finding shows that AOP2 is capable of catalyzing the GS-ALK reaction with both the 3-methylsulfinylalkyl and 4-methylsulfinylalkyl glucosinolates."]
- AOP2 and AOP3 are mutually exclusively expressed across accessions [source: PMID:11251105 "No ecotype coexpressed both genes."]
- In planta: 35S:AOP2 (Pi allele) in Col produces 2-propenyl and 3-butenyl GSLs
  [source: PMID:20699011 "The over-expression of a functional AOP2 allele was found to successfully convert the precursor methylsulfinyl alkyl glucosinolate into the alkenyl form."]
- Light-regulated, highest in leaf/stem [source: PMID:20699011 "Expression of the AOP2 gene was found to be most abundant in leaf and stem tissue and was also found to be light dependent"]

### Curation decisions
- All 4 GOA annotations accepted (GO:0016706 x2, GO:0019761 x2).
- No specific GO MF term exists for the reaction; proposed new term "alkenyl glucosinolate
  synthase activity" (parent GO:0016706), used as proposed_molecular_function in core
  functions.
- No localization asserted (no experimental data).


## Module-member evidence audit — 2026-10-25

Reviewed every original row (4) and core function using review/annotation-reviewer instructions, current cached primary publications and the existing research. Preserved all source annotation fields and all pre-existing proposed rows. Reused the existing genuine Falcon provider report and its artifacts. These plant targets do not require bacterial FEBA retrieval.

This accession Q945B5 represents functional Cvi AOP2, not the frameshifted Columbia endogenous allele. Core now says so explicitly. PMID11251105 directly assays conversion to alkenyl products;20699011 complements Col0 with functional AOP2. Preserve existing archived-record evidence and accession provenance. Optional side-chain editing is not an invariant step of all aliphatic glucosinolate synthesis.

Broad and substrate-specific terms were assessed consistently across evidence codes. No NEW rows were added. Previously proposed rows were evaluated for direct participation rather than filled from pathway adjacency. Experimental cohort calls whose protein-level data were not verified were left UNDECIDED; full-text availability alone was not treated as proof of a target-specific assay. Original sources and provider reports were not hand-edited.
