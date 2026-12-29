# AGBL5 review notes

Seeded for the PTHR12756 cytosolic carboxypeptidase family. The GOA file was non-empty and every GOA row was kept as a separate `existing_annotations` entry, including rows that differ only by `WITH/FROM`.

Deep research with `just deep-research-falcon human AGBL1 --fallback perplexity-lite` failed because the configured providers were unavailable in this session, so this review used the UniProt records, current GOA rows, the PANTHER 19 PAINT/phylogeny extracts, cached literature for PMID:17244817, PMID:21303978, PMID:23085998, PMID:24094747 and PMID:25103237, and the already-reviewed AGTPBP1/CCP1 file.

PTHR12756 PAINT places the broad cytoplasm, microtubule-cytoskeleton, metallocarboxypeptidase and tubulin-binding IBDs on the family root, whose sibling branches are PTN000298148 for eukaryotic CCPs and a single Rhodobacterales-like leaf. The family review requests moving those IBDs to PTN000298148; this does not weaken the five human AGBL calls. The centriole and ciliary-basal-body IBDs are single-human-seed placements too high in the tree, so the directly curated AGBL2 and AGBL4 component rows are kept, while the AGBL3 inherited centriole row is over-propagated.


## 2026-12-29 ClinGen Mendelian evidence audit

All 21 native annotation contexts and Q8NDL9-1/-2/-3 are retained. No NEW annotation is added. The strongest core remains CCP5-mediated protein side-chain deglutamylation, particularly removal of the gamma-linked branch-point glutamate from tubulin. Retinal and ciliary phenotypes explain the importance of this chemistry; they do not establish separate catalytic participation in trafficking, phototransduction, or cilium assembly.

### Primary evidence and the specificity conflict

- [PMID:24022482](https://pubmed.ncbi.nlm.nih.gov/24022482/) reports both alpha- and gamma-linked cleavage and C-terminal glutamate removal by recombinant mouse CCP5. The canonical record is abstract-only. The later conflicting result is retained without assigning a specific methodological cause.
- [PMID:28128286](https://pubmed.ncbi.nlm.nih.gov/28128286/) directly tests recombinant mouse CCP5 and reports branch-point activity without alpha-linked cleavage under its conditions. The conflicting finding is recorded as DISPUTED on PMID:24022482, with the contrary evidence attributed to its own paper. Neither paper is declared invalid. Both experiments used mouse protein, so a human-versus-mouse explanation alone does not resolve the discrepancy.
- The 2017 mouse study found activity differences among DQ867034/035/036. These are not mapped to the three human isoforms; no human isoform is labelled inactive on that basis.
- [PMID:26829768](https://pubmed.ncbi.nlm.nih.gov/26829768/) supports the non-core antiviral context: CCP5 removes monoglutamylation of cGAS, whereas CCP6 removes polyglutamylation. The human UniProt donor Q09M02 is mouse CCP5, not an ambiguous CCP5/CCP6 donor. The canonical cache is abstract-only; the primary study's mouse context was verified separately.
- [PMID:39528655](https://pubmed.ncbi.nlm.nih.gov/39528655/) and [PMID:38297980](https://pubmed.ncbi.nlm.nih.gov/38297980/) provide full-text mouse retinal and ciliary evidence. Human microscopy or clinical context is distinguished from the mouse perturbation experiments.

The proteolysis IEA comes from generic InterPro IPR000834. That source does not establish branch or C-terminal specificity. GO:0035610 is not a proteolysis descendant, and replacing this broad mapping with a precise side-chain assertion would import independent evidence into the source row. This row remains UNDECIDED, with both old specific replacement terms removed. The catalytic core retains GO:0035610 as an independently supported process; the comparator check below informs the decision not to propose a NEW annotation row. The spindle mapping can be refined because its own UniProt location note explicitly says mitotic spindle.

### Localization and inherited assertions

The canonical PMID:23085998 cache remains abstract-only. Subsequent access to the primary paper resolves the three localization contexts as described below; native experimental, mapping and transfer identities remain unchanged.

All four IBA rows are interpreted as PAINT ancestral-node assertions. The current retained PTHR12756 PAINT slice contains seven non-negated IBD rows and no IRD/IKR; this is a bounded snapshot observation. The old gene extract's paint_slice:false describes its creation inputs, not the current slice. The family review's proposed movement below the root's bacterial sibling still leaves human AGBL5 within the eukaryotic child. Human self-seeding is legitimate experimental grounding. Existing alignment metrics are derived context; the underlying alignment was not newly inspected here.

Earlier family-wide notes mentioning PMID:24094747 (AGBL1/Fuchs disease) or PMID:21303978 (AGBL2) are not direct AGBL5 enzymology and are not used as such.

### Research execution and validation scope

The genuine AGBL5 Falcon attempt failed authentication; its Perplexity-lite fallback returned insufficient quota. No provider-labelled research report was fabricated. Native publication caching ran in parallel, followed by native fetching of the four added primary papers. Manual research above supplies the evidence assessment.

ROOT is the only checkout writer. Two read-only helpers supplied annotation and reference/core candidates. The existing Orca-registered sparse checkout and retained Python runtime are reused, with no new environment or repository copy. Validation is scoped to this gene, its unchanged native source identities, exact cached quotations, strict ontology terms, history and rendering. Hosted PR checks are tracked separately from local validation.

GO-CAM index lookup at 59f51b4748bdc3125e12cb8c7a4c83401b607b21: 0 rows contain Q8NDL9. No NEW process assertion is proposed.

## PR review follow-up: primary access and GO modeling

[Author-uploaded primary paper](https://www.researchgate.net/profile/Jose-Bautista-4/publication/232532881_Functional_segregation_and_emerging_role_of_cilia-related_cytosolic_carboxypeptidases_CCPs/links/0c96051c97ac810fc2000000/Functional-segregation-and-emerging-role-of-cilia-related-cytosolic-carboxypeptidases-CCPs.pdf), methods p425, results p427 and Figure 4 caption p429, resolves human CCP5 compartment attribution. The three location rows are KEEP_AS_NON_CORE and their access requests are closed. No pixel-level reanalysis, isoform assignment or causal cell-cycle function is inferred.

AGBL5 performs the hydrolysis itself; necessity versus participation is not the obstacle. The 2026-12-29 exact-term [QuickGO comparator query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q8NDL9%2CQ09M02%2CQ96MI9%2CQ5U5Z8%2CQ5VU57%2CQ9UPW5&goId=GO%3A0035610%2CGO%3A0035611&goUsage=exact&limit=100) tested human AGBL1/Q96MI9, AGBL2/Q5U5Z8, AGBL4/Q5VU57, AGTPBP1/Q9UPW5 and AGBL5/Q8NDL9, with mouse Agbl5/Q09M02. None of the five human products carried GO:0035610 or GO:0035611; the sole hit was mouse Agbl5 GO:0035610, TAS from Reactome. The same products yielded 26 GO:0004181 annotations as a positive query control. The all-species exact GO:0035610 query returned eight annotations, all mouse (six Reactome TAS and two GO_Central ISO); this is not a universal absence.

[GO:0035610](https://www.ebi.ac.uk/QuickGO/term/GO:0035610) remains active, under protein deglutamylation and peptidyl-glutamic acid modification, outside proteolysis. [GO:0035611](https://www.ebi.ac.uk/QuickGO/term/GO:0035611) is obsolete because it represents a molecular function. No NEW process row is proposed from the human-only absence. The mouse ortholog does carry the term, and the term describes chemistry performed by CCP5 itself; GO:0035610 is therefore retained in the independently supported core process synthesis. Branch-point specificity remains explicit in the molecular-function description. No ancestor/descendant process pair is added; the existing GO-CAM lookup found no Q8NDL9 row.

The native UniProt reaction distinguishes RHEA:60152 branch-point cleavage from the C-terminal tubulin reactions RHEA:63796/63792 carrying EC 3.4.17.24. That EC number cannot identify a branch-point-specific GO molecular function. No verified narrower MF was established, so GO:0004181 is retained. The finding-level alpha-cleavage dispute remains; the review does not attribute the discrepancy to an established purification artefact.

## Core-process follow-up to PR #10793

The controlled comparator check does not negate the experimentally established reaction. AGBL5 performs branch-point hydrolysis itself, and GO:0035610 describes this protein side-chain modification. Restore that process in the core function while conservatively declining a NEW annotation row. This separates the evidence-supported biological synthesis from a proposal to extend the native annotation set. The `core_function_process_not_in_annotations` warning is expected and advisory; the native status calculation consequently remains DRAFT despite all 21 contexts being adjudicated. The native source identities, three human alternative products, localization conclusions, and finding-level alpha-cleavage dispute are unchanged.
