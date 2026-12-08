# Ntr nitrogen-regulation audit notes


## 2026-12-08 — new audit baseline and initial evidence grounding

This module audit is in progress. The existing module status is inherited from the prior promotion PR #5849 and is not a claim that this audit is complete. The baseline records all 12 representative gene reviews, seven family reviews and 88 source-file hashes at the starting main commit. No machine annotation payload, gene-review judgment, selector or module topology is changed by this first step.

Added direct primary-paper support for the E. coli GlnD/PII/NtrB interfaces from PMID:9737855, PMID:2874557 and PMID:10074086. The cited passages were read in the cached abstracts; PMID:10074086 also has full text available for the continuing audit. The statements explicitly retain the experimental organism boundary and do not establish the corresponding interaction in every lineage.

Next work: examine KT2440-specific GlnK regulation independently of the generic PII mechanism; distinguish the sampled NtrB/NtrC system from the broader distribution of PII and GlnD; assess edge-level primary evidence and family-selector coverage; and check the output boundary against ammonia assimilation and nitrogen-regulatory PTS. The DESVH RpoN exemplar exists at genes/DESVH/Q72BK7/Q72BK7-ai-review.yaml; a sigma-factor exemplar alone does not demonstrate the whole cascade in that lineage. Existing complete gene reviews will be reopened only for concrete evidence or scope issues.

Open PR #5076 touches this module as part of broad PANTHER grounding. It is an overlap to inspect, not a completed module audit. Nucleotide-excision repair is the next queued audit, without a second checkout. Keep one active audit checkout, reuse the coordinator runtime, shepherd the eventual module PR through review and merge, then archive local-only evidence and remove the workspace through Orca.
