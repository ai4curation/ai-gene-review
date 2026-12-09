# Ntr nitrogen-regulation audit notes


## 2026-12-08 — new audit baseline and initial evidence grounding

This module audit is in progress. The existing module status is inherited from the prior promotion PR #5849 and is not a claim that this audit is complete. The baseline records all 12 representative gene reviews, seven family reviews and 88 source-file hashes at the starting main commit. No machine annotation payload, gene-review judgment, selector or module topology is changed by this first step.

Added direct primary-paper support for the E. coli GlnD/PII/NtrB interfaces from PMID:9737855, PMID:2874557 and PMID:10074086. The cited passages were read in the cached abstracts; PMID:10074086 also has full text available for the continuing audit. The statements explicitly retain the experimental organism boundary and do not establish the corresponding interaction in every lineage.

Next work: examine KT2440-specific GlnK regulation independently of the generic PII mechanism; distinguish the sampled NtrB/NtrC system from the broader distribution of PII and GlnD; assess edge-level primary evidence and family-selector coverage; and check the output boundary against ammonia assimilation and nitrogen-regulatory PTS. The DESVH RpoN exemplar exists at genes/DESVH/Q72BK7/Q72BK7-ai-review.yaml; a sigma-factor exemplar alone does not demonstrate the whole cascade in that lineage. Existing complete gene reviews will be reopened only for concrete evidence or scope issues.

Open PR #5076 touches this module as part of broad PANTHER grounding. It is an overlap to inspect, not a completed module audit. Nucleotide-excision repair is the next queued audit, without a second checkout.


## 2026-12-09 — step provenance and GlnK inference boundary

The first commit passed CI and received approval, explicitly limited to that diff. Moved organism caveats into evidence notes and attached the primary papers to the demonstrated E. coli GlnD, GlnB and NtrC steps. The GlnB descriptor represents phosphatase activation; its notes explicitly retain the reciprocal kinase inhibition established by PMID:10074086. Added the GlnD reverse-reaction ontology gap already identified in the ECOLI glnD review.

PMID:19648236 demonstrates NtrC-dependent glnK transcription and describes an indirect-feedback model. Its cached abstract was checked, and the primary article introduction and abstract were read at https://pmc.ncbi.nlm.nih.gov/articles/PMC2747892/. PMID:35285712 full text explicitly states that its mutant library had no insertions in glnK. The latter therefore cannot provide GlnK-specific perturbation evidence. The Q88CE7 UniProt protein name is a submitted EMBL name (ECO:0000313), not an experimental enzyme assay. Together these sources support a PII regulator and an inferred feedback model, but do not establish the specific KT2440 phosphatase-activation mechanism. Retained the general enzyme-regulator descriptor and made the mechanistic inference explicit, without asserting that the mechanism is false. Direct NtrC transcription evidence is attached to the output function.

Bacteria remains an enclosing context; the module no longer infers complete-cascade distribution from individual PII/GlnD/RpoN exemplars. Family membership and broader taxon coverage remain to audit. The immediate GlnA output overlaps ammonia assimilation deliberately, while the GS-GOGAT cycle and GlnE control remain outside the boundary.
