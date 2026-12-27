# EVL manual review notes

Provider deep research failed in this worktree because the OpenAI gene-research template was unavailable and the fallback provider was not installed, so this pass used cached UniProt, PAINT/phylo outputs, Reactome summaries and primary literature caches.

- EVL is an Ena/VASP-family actin polymerization factor with the same EVH2 Block A/B/C architecture as VASP and ENAH. PMID:23153535 supports a human EVL/profilin-2 route that polymerizes long actin filaments into contractile bundles and suppresses protrusive migration.
- The SEMA6A paper PMID:10993894 directly supports EVL binding to SEMA6A, but its broad NAS process rows for cell-surface receptor signaling, nervous-system development and organ morphogenesis are over-annotations from a suggested retrograde-signaling model rather than EVL-specific process assays.
- The rat RNB6/EVL cDNA paper PMID:9268706 supports the neuronal EVL homolog as an Ena/VASP-family member implicated in actin filament assembly, but the human review relies on the human EVL/profilin-2 paper and PAINT rows for the core actin-polymerization verdicts.
- Reactome ContentService data/query/R-HSA-428534 included the compartment record `"displayName":"cytosol","accession":"0005829"` for the recruitment of profilin by Ena/VASP proteins.
- Reactome ContentService data/query/R-HSA-5665982 included the compartment record `"displayName":"cytosol","accession":"0005829"` for the DIAPH1/EVL actin-elongation event.
