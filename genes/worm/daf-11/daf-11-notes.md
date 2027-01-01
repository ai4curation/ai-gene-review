# daf-11 notes

## Session 2026-10-08 (claude-code)

Deep research: `just deep-research-falcon worm daf-11 --fallback perplexity-lite` failed
(falcon killed at the 600 s timeout; perplexity provider not available in this environment).
No deep-research file was created. Review based on cached publications in `publications/`,
the UniProt record, and GOA.

Annotation actions: {'MARK_AS_OVER_ANNOTATED': 5, 'ACCEPT': 19, 'KEEP_AS_NON_CORE': 29, 'MODIFY': 5, 'REMOVE': 9}

Key evidence:
- DAF-11 is a receptor-type guanylyl cyclase [source: PMID:10790386 "We report that daf-11 encodes one of a large family of C. elegans transmembrane guanylyl cyclases (TM-GCs)."]
- Ciliary localization in ASI, ASJ, ASK, AWB, AWC, dependent on DAF-25 [source: PMID:21124868 "In wild-type animals, the DAF-11::GFP protein localized to the sensory cilia of the olfactory neuron pairs ASI, ASJ, ASK, AWB and AWC"]
- Required for LITE-1 phototransduction in ASJ [source: PMID:20436480 "Two independent daf-11 mutant alleles, ks67 and m47, both lacked photocurrents in ASJ"]
- Required for NO-evoked ASJ calcium responses [source: PMID:30014846 "The daf-11(m47) mutation abolished the NO-evoked calcium transients in the ASJ neurons"]
- Dauer: daf-11 Daf-c is suppressed by cilium-structure mutants [source: PMID:1732156 "Dauer-constitutive mutations in one gene, daf-11, were strongly suppressed for dauer formation by mutations in the nine cilium-structure genes."]; daf-11 mutants have normal dye filling [source: PMID:21124868 "By contrast, daf-11 and daf-21 mutants show wild-type dye filling"]. Hence the 9 IGI "cilium assembly" rows (PMID:1732156) were REMOVED as an over-reading of epistasis.
- "dauer larval development" rows MODIFIED to GO:0061067 negative regulation of dauer larval development (Daf-c loss-of-function).
- "response to temperature stimulus" marked over-annotated: temperature dependence is of the dauer decision, not DAF-11 thermosensation (AFD uses GCY-8/18/23).
- Module note: consistent with modules/c_elegans_cgmp_sensory_transduction.yaml (DAF-11 as AWC/ASJ cGMP source).

## Session 2026-12-26 (claude-code): re-check of the REMOVE and over-annotated rows

Scope: every non-`protein binding` row that this review rejected, checked against the GOA row, the
way the resource annotated the whole paper (QuickGO by reference), and the paper itself.

Changed:
- GO:0009266 response to temperature stimulus (2 rows) and GO:0009582 detection of abiotic stimulus: MARK_AS_OVER_ANNOTATED -> KEEP_AS_NON_CORE. The earlier statement that no evidence links DAF-11 to thermosensation was wrong. [source: PMID:25048458 "guanylyl cyclase (daf-11; odr-1) or phosphodiesterase (pde-1; pde-2), showed abnormalities in cold tolerance (Fig. 4a,b)"] [source: PMID:27788246 "mutations in guanylyl cyclase (DAF-11 and ODR-1) impaired the temperature response in ASJ on warming, but not on cooling (S1 Fig)"]. The neuron is ASJ, not AFD. Caveat: the evidence is from strains mutant for both cyclases.

Upheld, with corrected reasons:
- GO:0060271 cilium assembly (9 IGI rows, PMID:1732156), REMOVE. UniProt annotated both sides of each interaction on the same day, so these are deliberate rows and not slips. The term fits the cilium genes; daf-11 mutants have normal dye filling.
- GO:0071321 cellular response to cGMP, over-annotated. PMID:19489741 could not be read beyond the abstract. A full-text request is recorded on the row. The daf-7 row has the same verdict.
- GO:0001653 peptide receptor activity (IBA), over-annotated. PANTHER tree placement now quoted.

Not resolved: PMID:1732156 and PMID:19489741 are abstract-only. PMID:18477458 (AWB cilia are remodelled when sensory signalling is lost) is worth reading for a possible indirect effect of cGMP signalling on cilium shape; daf-11 is not named in its abstract.
