# TACC2 manual review notes

Perplexity deep research was unavailable in this workspace (`Provider 'perplexity' not available. Available: claude_code`), so this review used the cached UniProt/GOA/PANTHER records and the seeded primary literature caches.

## Nuclear receptor binding

PMID:15207008 is abstract-only in the cache, but the abstract directly states that the authors independently confirmed direct binding of human TACC2 to RXRbeta. That is sufficient for the direct IDA nuclear-receptor binding row and explains the TACC2-seeded PTN002677496 PAINT molecular-function node.

## PAINT losses

`just paint-losses human TACC2` found an IRD at PTN002677496 that blocks the ancestral PTN002303366 centrosome and spindle-pole terms on the TACC2 branch. Only GO:0005813 centrosome is present in the TACC2 GOA review. That loss does not by itself refute the separate UniProt SubCell centrosome row, because UniProt cites the human centrosome paper PMID:15304323, which is not cached in this PR; the row is kept non-core and the loss is recorded as unresolved pending that paper.

## HPA rows

The HPA GO_REF:0000052 nucleoplasm and cytosol rows were left UNDECIDED because the cached primary abstracts and UniProt record support nucleus/cytoplasm but not those exact subcompartments.
