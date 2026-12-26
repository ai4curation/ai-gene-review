# Periplasmic phosphate-scavenging audit

## 2026-12-22

Base: ce11b71bb4120c1dc89e6ac313856e46bf1ae18a. Scheduled this bounded two-gene audit before the larger Arabidopsis PAMP module while NER PR #8913 awaited review. PAMP remains queued.

The boundary is mature periplasmic PhoA and AppA hydrolysis in E. coli K-12. No obligate complex, substrate handoff or conserved two-enzyme cassette across Bacteria is asserted. Part numbering is display order. Sec export, transcriptional control and phosphate uptake are adjacent processes.

Literature searches covered phosphate-regulon reviews and primary AppA regulation/stereospecificity. PMID:31520469 supplies adjacent control context; its cached full-text flag overstates coverage because central sections are absent. PMID:2241934 provides historical context in the PhoA review. Primary support: PMID:3910843 (PhoA structure/metals), PMID:15148399 (hydrolysis, periplasm and physiological phosphite oxidation), PMID:8387749/11035187 (P2/AppA and sequential phytate hydrolysis), PMID:6282821 (induction), PMID:8071219 (promoter-specific AppY effects), and PMID:35683026 (AppA specificity). New records were fetched using repository tooling. Full text for PMID:8071219 was attempted but unavailable; its abstract supports the limited promoter claim.

The 2022 recombinant study establishes preferential 1D-6-phytase chemistry and altered specificity in engineered variants, not a native K-12 in-vivo assay. Keep GO:0052745 instead of guessing a positional GO identifier. PhoA phosphite activity has genetic growth and in-vivo hydrogen evidence; it is outside this organophosphate-hydrolysis boundary, not outside biology.

Exact gene-product selectors fit this concrete instance. Curated UniProt places PhoA P00634 in PTHR11596 and AppA P07102 in histidine-phosphatase clade 2 (IPR000560), with broad PTHR11567 membership. AppA's subfamily label does not establish its substrate specificity. No new PANTHER/PTN or cross-species transfer is introduced.

All 43 rows were read with independent annotation-review consultation: 22 PhoA and 21 AppA. Three dephosphorylation judgments now ACCEPT core chemistry. PhoA general periplasm rows consistently refine to the already supported outer membrane-bounded periplasm. Unresolved experimental claims remain UNDECIDED with requests rather than speculative citation-error claims. Original source fields, all rows, core_functions and machine sources remain unchanged.


## 2026-12-23 UTC — PR #9268 review follow-up

Moved the curation-only knowledge-gap entry here: confirmed PhoA precursor interactions with Sec-export machinery belong to export context; assay identity and context behind PMID:23937259 and PMID:8634266 remain unresolved and require reading the original experiments. This is curator work, not a biological unknown requiring a new experiment. AppA's measured GTP/ppGpp phosphoanhydride reactions are explicitly outside this phytate-scavenging branch; no claim of physiological predominance follows from the historical substrate panel. Clarified the different pH optima without implying common assay conditions.
