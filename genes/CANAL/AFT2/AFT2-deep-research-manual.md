# Manual deep research: CANAL AFT2

## Scope

`just fetch-gene CANAL AFT2` created the UniProt, GOA and PMID seed for
Q59Z29 on 2026-12-07. Automated `perplexity` deep research was attempted, but
the wrapper exited before writing an artifact because
`templates/gene_research_go_focused.md` was not available in this checkout.
This manual file records the local sources used for the first Candida albicans
AFT2 review.

## Primary AFT2 papers

Liang et al. 2010 is abstract-only in the local cache. The abstract reports
that CaAFT2 complements an S. cerevisiae aft1 deletion growth defect, that
disrupting C. albicans AFT2 lowers cell-surface ferric reductase activity
without preventing growth in iron-limited medium, and that AFT2 deletion
produces smooth colonies without peripheral hyphae and attenuates mouse
virulence. The full text was not available locally, so the starvation- and
biotic-stimulus details on CGD's morphogenesis rows were accepted as CGD
full-text curation rather than re-derived from the abstract alone.

Xu et al. 2013 is full text in the local cache and extends the same AFT2
alleles. It reports that AFT2 deletion reduces cellular iron accumulation under
BPS iron limitation, decreases the FRP1-lacZ reporter and de-represses the
SIT1-lacZ reporter in alkaline or BPS-containing M199 medium, reduces
expression of several iron-uptake genes, and de-represses SIT1, MRS4, SMF3 and
HAP43. The same paper showed that aft2/aft2 cells are hypersensitive to high
hydrogen peroxide, accumulate more ROS, invade solid Spider and M199 media
poorly, show increased flocculation and abiotic polystyrene adhesion, and make
longer liquid hyphae under serum and Spider conditions.

## Sequence and propagation

The reviewed AFT2 UniProt record has the fungal AFT InterPro signature
IPR014842, which drives IEA rows for DNA-binding transcription factor activity,
cellular response to iron ion starvation and positive regulation of
transcription by RNA polymerase II. The same record does not list a PANTHER
family, and the fetched GOA seed therefore has no PAINT/IBA rows to review.
Neither cached AFT2 paper identifies a direct DNA-binding assay or ChIP
experiment for C. albicans Aft2, so the molecular-function review keeps the
CGD ND row as an experimental gap.

UniProt's Q59Z29 FUNCTION comment includes a publication-backed statement that
Aft2 functions as a negative regulator of MRS4 expression through the CACCC
AFT-type sequence. The cached Xu et al. full text does contain that claim in
the Discussion, but the sentence defers to citation 49 and the paper itself
does not report Aft2 ChIP, EMSA or CACCC-site mutagenesis.
