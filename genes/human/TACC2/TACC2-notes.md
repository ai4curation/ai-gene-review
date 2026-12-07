# TACC2 manual review notes

Perplexity deep research was unavailable in this workspace (`Provider 'perplexity' not available. Available: claude_code`), so this review used the cached UniProt/GOA/PANTHER records and the seeded primary literature caches.

## Nuclear receptor binding

PMID:15207008 is abstract-only in the cache, but the abstract directly states that the authors independently confirmed direct binding of human TACC2 to RXRbeta. That is sufficient for the direct IDA nuclear-receptor binding row and explains the TACC2-seeded PTN002677496 PAINT molecular-function node.

## PAINT losses

Inspection of `interpro/panther/PTHR13924/PTHR13924-paint.tsv` found an IRD at PTN002677496 that blocks the ancestral PTN002303366 centrosome and spindle-pole terms on the TACC2 branch. Only GO:0005813 centrosome is present in the TACC2 GOA review. That loss does not by itself refute the separate UniProt SubCell centrosome row, because human centrosome localization is reported both by PMID:11121038 and by PMID:15304323, whose abstract says that "both TTK and TACC2 are located to the centrosome" and that kinase-dead TTK eliminates TACC2 centrosomal localization without eliminating gamma-tubulin or NuMA.

## HPA rows

Manual lookup of the Human Protein Atlas JSON for ENSG00000138162 on 2026-12-06 reported Subcellular location values Nucleoplasm, Plasma membrane, and Cytosol. That resolves the exact HPA GO_REF:0000052 nucleoplasm and cytosol rows independently of the older founding paper's broad cytoplasmic-pool statement; the plasma-membrane signal had no GOA row in this review and was not proposed as a new non-core location.
