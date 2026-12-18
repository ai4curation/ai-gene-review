# HMGB4 notes

## 2026-12-05 PTHR48112 family review

- Deep research was attempted with `falcon` and `perplexity-lite`, but neither provider is available in this runtime. I reviewed the sparse HMGB4 GOA record from UniProt, PTHR48112 PAINT, and cached primary references.
- HMGB4 has only localization and bare protein-binding rows in current GOA, plus a PAINT chromatin-remodeling IBA row. The localization rows are consistent with the UniProt synthesis that HMGB4 is nuclear/chromosomal by similarity to mouse Hmgb4.
- The PMID:21630459 HDA nucleus row was accepted because the high-throughput sperm-nucleus result agrees with the UniProt mouse-orthology synthesis that HMGB4 is nuclear and chromosomal.
- The chromatin-remodeling IBA row was accepted from the PTHR48112 PAINT PTN009229167 IBD. `just phylo human HMGB4` could not run locally because the PANTHER19 sqlite cache is absent, but the committed PAINT table shows IRD losses only on the TFAM and fission-yeast branches, not on the path to HMGB4.
