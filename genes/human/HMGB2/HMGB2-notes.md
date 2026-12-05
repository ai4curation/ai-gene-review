# HMGB2 notes

## 2026-12-05 PTHR48112 family review

- PANTHER PTHR48112 is a broad HMG-box family; this review treats HMGB2 as part of the canonical nuclear HMGB1/2/3/4 vertebrate branch rather than the mitochondrial TFAM subfamily. PAINT asserts nucleus at PTN008733575 across eukaryotic HMGB proteins and chromatin remodeling at PTN009229167 across an opisthokont node.
- Deep research was attempted with `falcon` and `perplexity-lite`, but the runtime exposed only the `claude_code` provider and both requested providers failed. I therefore reviewed HMGB2 from the cached UniProt record, GOA rows, PTHR48112 PAINT rows, Reactome R-HSA-266204, and the cached primary PMIDs.
- PMID:8339930, PMID:8226934, PMID:7797075, PMID:11748232, PMID:11909973, PMID:12925773, PMID:19223331, PMID:19811285, PMID:19965638, and PMID:23877675 support direct HMGB2 DNA bending/binding, transcription regulation, chromatin/SET-complex association, chromosome localization, and the extracellular chemokine and antimicrobial activities used in the review.
- The cached PMID:16818237 abstract names the SET complex but not HMGB2, so rows using it as the sole source for HMGB2 endoplasmic-reticulum localization, base-excision repair, or SET-complex function were left unresolved or over-annotated rather than treated as direct evidence.
- HPA GO_REF:0000052 rows to nucleoplasm or nucleolus were left unresolved where the local cache lacks the underlying Human Protein Atlas staining text; the UniProt nucleus statement was not used to prove those more specific locations.
