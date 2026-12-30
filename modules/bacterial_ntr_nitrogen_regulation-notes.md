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


## 2026-12-10 — review corrections and GlnK primary evidence

Addressed the requested revisions on fcbce01682. The GlnD reverse-reaction term is now in proposed_new_terms, not an ontology-only knowledge gap. The KT2440 GlnK review restores the curated PIRSR Tyr51 O-UMP feature, distinguishes that modification-site evidence from target-specific NtrB activity, and uses automatically derived record_section values. Its description contains biological claims rather than commentary about the review process. The 2022 paper's background assertion that GlnK activates NtrB was examined; it cites the earlier regulatory model and is not an independent biochemical assay.

The search for GlnK/NtrB primary work recovered PMID:10231487 (Atkinson and Ninfa, 1999). Its abstract explicitly reports purified E. coli GlnK stimulation of NtrB phosphatase, and distinguishes GlnK from GlnB in uridylyl-removal kinetics and other target activities. PMID:9720863 supplies complementary cellular genetics. The module therefore restores the family-level phosphatase-activation role with E. coli GlnK as an experimental exemplar; this is not a transfer of the assay to KT2440. The E. coli gene review now includes this established core activity, and PTHR30115 scope notes identify which members actually ground the claim. Original machine annotation rows are unchanged.

Literature searches used GlnK/NtrB biochemical keywords and nitrogen-regulation review queries. PMID:11931552 provides a focused NtrB review; PMID:20337720 contrasts nitrogen-regulatory strategies across Gram-positive lineages. Both cached abstracts were read and manually assessed, with primary studies retained for decisive mechanisms. All five module connections now carry source-specific evidence. The review literature supports caution about whole-cascade propagation, but does not by itself resolve the final taxonomic envelope. Bacteria is explicitly provisional; full family scope, remaining exemplars and the final taxon choice remain in progress.


## 2026-12-10 — bounded taxonomic context and complete step provenance

Concluded this concrete module's scope at Gammaproteobacteria (NCBITaxon:1236, verified via UniProt taxonomy). This is a conservative evidence envelope for E. coli and P. putida, not a claim that all class members possess the cascade or that Ntr regulation is absent in other lineages. The direct mechanisms and strain-specific inferences remain separately identified. Shared PII, sigma-54, Amt and GS family membership is insufficient to extend the entire wiring to Bacteria. Removed the DESVH sigma-factor exemplar from this module while retaining its corrected gene review and independent sigma-factor family membership.

Inspected every changed file in open PR #5076 at 97f8a6c606f51aeb2a364cf14c43850833410473. Its sole overlapping content change is that four-line DESVH addition, already present in this audit's main baseline. This audit deliberately reverses that cascade placement; it does not modify the other PR. Future integration must preserve the distinction between sigma-factor membership and Ntr-cascade evidence.

Every molecular-function descriptor and all five connections now have explicit evidence. The E. coli GlnK/AmtB structural study (PMID:17190799, cached abstract) supports direct pore blockade. KT2440 AmtB and GlnA function assignments retain their curated RuleBase basis and are not represented as purified-protein assays. RpoN's curated sigma-factor function is distinguished from its specific NtrC output. Corrected the PTHR43407 adenylylation note from GSI-alpha to GSI-beta, as recorded for E. coli GlnA in UniProt.

Original annotation payloads remain unchanged in all 12 baseline reviews. The final module has 11 distinct representatives; all retained family/member checks were established earlier. Module schema/semantics, the PTHR43407 schema, all 29 quotes across the module and that family, and both new history records pass. The only semantic advisories are the three declared two-component-template deviations and the explicitly qualified KT2440 GlnK activity-coverage gap. Scoped curation is complete pending independent final review, current-head CI/review, merge and cleanup.
