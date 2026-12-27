## 2026-09-30 EGF annotation review

Provider deep research was unavailable for this pass: Falcon required `agentapi` on
`PATH`, and the Perplexity/OpenAI fallbacks did not have API keys. This review
therefore relied on the seeded EGF GOA review, the UniProt EGF record, cached
PMID records, and cached Reactome records where present.


## 2026-12-10 LIGANDS_IN_SIGNALING batch 7

Applied decision 4 of the LIGANDS_IN_SIGNALING project. The three GO:0005154 epidermal growth factor receptor binding rows (IDA/IPI/IBA) are MODIFYed to GO:0048018 receptor ligand activity, because binding-only evidence supports only the parent ligand term. The eight protein-binding rows that had been retargeted to GO:0005154 now point to GO:0048018. The core molecular function changes from GO:0005154 to GO:0008083 growth factor activity. Receptor selectivity (EGFR/ERBB1) stays in the core description.
