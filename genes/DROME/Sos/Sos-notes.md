# Sos notes

## 2026-09-30 GOA annotation review

Provider deep research was unavailable for this pass: Falcon required `agentapi` on `PATH`, and the Perplexity/OpenAI fallbacks did not have API keys in the parent environment. I reviewed the seeded DROME/Sos GOA rows using the UniProt P26675 record, the GOA-seeded review file, cached PMID records, cached Reactome entries for R-DME-428523/R-DME-428532, and the cached Drosophila Egfr and Torso GO-CAM evidence that places Sos as a plasma-membrane Ras GEF.

## 2026-12-04 GTPase branch policy follow-up

This row-rework batch applies cmungall's option-C small-GTPase ruling locally to Sos by keeping the specific RTK/Robo outputs and marking family-level Ras/Rac BP rows over-annotated or unresolved when their own evidence does not name the downstream pathway. GO has not obsoleted these family-level terms yet, so this records a project-local decision rather than a merged ontology change.
