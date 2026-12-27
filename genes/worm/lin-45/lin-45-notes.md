# lin-45 Notes

## 2026-09-30 PENDING annotation review

Provider deep research was not available for this pass: Falcon required
`agentapi` on `PATH`, and API-key fallbacks were unavailable. The review
therefore used the seeded GOA annotations in `lin-45-ai-review.yaml`, the
UniProtKB Q07292 record in `lin-45-uniprot.txt`, the four cached cited PMIDs,
and the local GO-CAM/Reactome cache. No LIN-45-specific GO-CAM or Reactome
record was found locally.

Reviewed all 22 seeded annotations. The main decisions were to accept the core
C. elegans RAF biology, modify broad kinase and signal-transduction terms to
specific RAF/ERK-cascade terms, keep vulval, larval, cell-fate, and
Gram-positive bacterium defense rows as non-core pathway outputs, and accept the
LET-60/Ras small-GTPase-binding IPI row as biologically correct while using Hsu
et al. 2002 as additional support because the cached PMID:9674433 abstract did
not expose the full original IPI evidence.

## 2026-12-10 small-GTPase branch follow-up

- The PMID:11861555 GO:0007265 Ras protein signal transduction row was changed from `ACCEPT` to
  `MODIFY` under the project-local go-ontology 20864 option-C cleanup. The LET-60/Ras context is
  kept through small-GTPase binding and the concrete downstream BP replacement is the already
  reviewed GO:0070371 ERK1 and ERK2 cascade.
