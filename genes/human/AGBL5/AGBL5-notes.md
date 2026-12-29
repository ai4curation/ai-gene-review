# AGBL5 review notes

Seeded for the PTHR12756 cytosolic carboxypeptidase family. The GOA file was non-empty and every GOA row was kept as a separate `existing_annotations` entry, including rows that differ only by `WITH/FROM`.

Deep research with `just deep-research-falcon human AGBL1 --fallback perplexity-lite` failed because the configured providers were unavailable in this session, so this review used the UniProt records, current GOA rows, the PANTHER 19 PAINT/phylogeny extracts, cached literature for PMID:17244817, PMID:21303978, PMID:23085998, PMID:24094747 and PMID:25103237, and the already-reviewed AGTPBP1/CCP1 file.

PTHR12756 PAINT places the broad cytoplasm, microtubule-cytoskeleton, metallocarboxypeptidase and tubulin-binding IBDs on the family root, whose sibling branches are PTN000298148 for eukaryotic CCPs and a single Rhodobacterales-like leaf. The family review requests moving those IBDs to PTN000298148; this does not weaken the five human AGBL calls. The centriole and ciliary-basal-body IBDs are single-human-seed placements too high in the tree, so the directly curated AGBL2 and AGBL4 component rows are kept, while the AGBL3 inherited centriole row is over-propagated.


## 2026-12-29 ClinGen Mendelian evidence audit

All 21 native annotation contexts and Q8NDL9-1/-2/-3 are retained. No NEW annotation is added. The strongest core remains CCP5-mediated protein side-chain deglutamylation, particularly removal of the gamma-linked branch-point glutamate from tubulin. Retinal and ciliary phenotypes explain the importance of this chemistry; they do not establish separate catalytic participation in trafficking, phototransduction, or cilium assembly.

### Primary evidence and the specificity conflict

- [PMID:24022482](https://pubmed.ncbi.nlm.nih.gov/24022482/) reports both alpha- and gamma-linked cleavage and C-terminal glutamate removal by recombinant mouse CCP5. The canonical record is abstract-only; primary methods inspected online describe an active affinity-enriched Sf9 preparation and loss of activity after further purification.
- [PMID:28128286](https://pubmed.ncbi.nlm.nih.gov/28128286/) directly tests recombinant mouse CCP5 and reports branch-point activity without alpha-linked cleavage under its conditions. The conflicting finding is recorded as DISPUTED on PMID:24022482, with the contrary evidence attributed to its own paper. Neither paper is declared invalid. Both experiments used mouse protein, so a human-versus-mouse explanation alone does not resolve the discrepancy.
- The 2017 mouse study found activity differences among DQ867034/035/036. These are not mapped to the three human isoforms; no human isoform is labelled inactive on that basis.
- [PMID:26829768](https://pubmed.ncbi.nlm.nih.gov/26829768/) supports the non-core antiviral context: CCP5 removes monoglutamylation of cGAS, whereas CCP6 removes polyglutamylation. The human UniProt donor Q09M02 is mouse CCP5, not an ambiguous CCP5/CCP6 donor. The canonical cache is abstract-only; the primary study's mouse context was verified separately.
- [PMID:39528655](https://pubmed.ncbi.nlm.nih.gov/39528655/) and [PMID:38297980](https://pubmed.ncbi.nlm.nih.gov/38297980/) provide full-text mouse retinal and ciliary evidence. Human microscopy or clinical context is distinguished from the mouse perturbation experiments.

The proteolysis IEA comes from generic InterPro IPR000834. That source does not establish branch or C-terminal specificity. GO:0035610 is not a proteolysis descendant, and replacing this broad mapping with a precise side-chain assertion would import independent evidence into the source row. This row remains UNDECIDED, with both old specific replacement terms removed. GO:0035610 remains in the independently supported core. The spindle mapping can be refined because its own UniProt location note explicitly says mitotic spindle.

### Localization and inherited assertions

PMID:23085998 remains abstract-only. Its abstract reports CCP localization collectively but does not resolve the exact human AGBL5 constructs and figures for nucleus, midbody or mitotic spindle. Those three IDA contexts remain UNDECIDED with explicit full-text requests. This is an access limitation, not a claim that the curators annotated the wrong paralog. Independent mapping/transfer contexts retain their stated scope.

All four IBA rows are interpreted as PAINT ancestral-node assertions. The current retained PTHR12756 PAINT slice contains seven non-negated IBD rows and no IRD/IKR; this is a bounded snapshot observation. The old gene extract's paint_slice:false describes its creation inputs, not the current slice. The family review's proposed movement below the root's bacterial sibling still leaves human AGBL5 within the eukaryotic child. Human self-seeding is legitimate experimental grounding. Existing alignment metrics are derived context; the underlying alignment was not newly inspected here.

Earlier family-wide notes mentioning PMID:24094747 (AGBL1/Fuchs disease) or PMID:21303978 (AGBL2) are not direct AGBL5 enzymology and are not used as such.

### Research execution and validation scope

The genuine AGBL5 Falcon attempt failed authentication; its Perplexity-lite fallback returned insufficient quota. No provider-labelled research report was fabricated. Native publication caching ran in parallel, followed by native fetching of the four added primary papers. Manual research above supplies the evidence assessment.

ROOT is the only checkout writer. Two read-only helpers supplied annotation and reference/core candidates. The existing Orca-registered sparse checkout and retained Python runtime are reused, with no new environment or repository copy. Validation is scoped to this gene, its unchanged native source identities, exact cached quotations, strict ontology terms, history and rendering. Hosted PR checks are tracked separately from local validation.

GO-CAM index lookup at 59f51b4748bdc3125e12cb8c7a4c83401b607b21: 0 rows contain Q8NDL9. No NEW process assertion is proposed.
