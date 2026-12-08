# ACVR1 manual PTHR23255 review notes

Provider deep-research calls for this batch failed before producing a provider report, so this file records manual source review of cached primary papers, Reactome records, UniProt function text and the PTHR23255 PAINT table. The seeded GOA rows were reviewed one row at a time from `ACVR1-ai-review.yaml`; rows that differ only by PMID, Reactome event, GO_REF, evidence code or WITH/FROM partner were deliberately left as separate entries.

## Mechanistic boundary

PTHR23255 contains BMP, activin/nodal, AMH and TGF-beta receptor branches. The shared family-level assertion is a single-pass serine/threonine receptor kinase that acts in a ligand/type-I/type-II receptor complex at the plasma membrane. Ligand names were adjudicated at subfamily level: ACVR1/ALK2 and BMPR1B/ALK6 were treated as BMP-family receptors; ACVR1C/ALK7 as a nodal/activin type-I receptor; TGFBR1/ALK5 and TGFBR2 as the canonical type-I and type-II TGF-beta receptors.

## Source notes

- PAINT node PTN002758232 supports the broadly conserved plasma-membrane assertion across the family, while PTN000583675 supports broad signaling-receptor complex and receptor serine/threonine kinase assertions.
- The ACVR1C lineage has one PAINT IRD: PTN002758343 blocks GO:0048185 activin binding from PTN000583887 as of 2024-11-20. The current human ACVR1C seed has no GO:0048185 row, so the loss was recorded here and no exception row was needed.
- Bare GO:0005515 rows were removed under the project protein-binding policy. This is a removal of an uninformative generic term, not a rejection of every underlying interaction.
- Mouse ISS/IEA developmental transfers were left UNDECIDED where the exact donor experiment was outside the cached human primary-paper set.

## Primary papers used most heavily

- PMID:9748228 separated ACVR1/ALK2 BMP7-SMAD1/5 signaling from activin-ALK4 signaling.
- PMID:18436533 measured BMP2/4 and BMP6/7 receptor usage in primary human mesenchymal stem cells.
- PMID:15150278, PMID:15531507 and PMID:21356369 support Nodal/ALK7 signaling in human trophoblast or ovarian-cell proliferation, apoptosis and migration contexts.
- PMID:19229295 and PMID:24098149 support GDF5/BMPR1B binding and signaling specificity.
- PMID:1333888, PMID:7852346, PMID:9311995, PMID:12015308, PMID:15761148 and PMID:25893292 support TGFBR1/TGFBR2 complex assembly, ligand binding, SMAD coupling, endoglin association, tight-junction signaling and membrane-raft regulation.

## ACVR1-specific calls

- PMID:8242742 was retained for direct ActR-I activin receptor activity/complex rows, while PMID:9748228 separated the preferred wild-type ALK2 BMP7-SMAD1/5 response from ALK4 activin signaling. TGF-beta binding was left unresolved because the cached PMID:8242742 abstract assigns shared TGF-beta/activin type-I activity to TSR-I rather than ActR-I.
- PMID:18436533 supports ACVR1A as the preferred type-I receptor for BMP6/7 signaling in primary human mesenchymal stem cells, including osteoblastic differentiation outputs.
- The cached PMID:19506109 abstract verifies defective ALK2 L343P kinase/BMP reporter activity and abnormal atrioventricular canal formation, but did not by itself verify the more specific mitral-valve, endocardial-cushion, septum, or dorsal-identity rows; those were left `UNDECIDED`.

- PMID:26333933 established the FOP-specific ACVR1 R206H activin-A gain of response: wild-type ACVR1 is normally antagonized by activin A in BMP6 signaling, whereas the R206H mutant signals through SMAD1/5 in response to activin A and drives heterotopic ossification in the knock-in mouse model.

## ClinGen follow-up, 2026-12-08

This follow-up reviews all 106 existing annotation contexts from the merged PTHR23255 review (PR #7239). Native GO identifiers, evidence codes, reference identifiers, supporting entities, qualifiers and the NOT flag are preserved. No new annotation is proposed. The two overlapping core-function descriptions are consolidated around the BMP receptor kinase mechanism.

The current binding decisions supersede the earlier blanket removal of generic protein binding. Under the ClinGen project's standing instruction, supported generic interactions are non-core; ACVR1/BMPR1A heterodimerization (PMID:18436533) and EPHA6 association (PMID:31483918, constitutively active ALK2 in glioma cells) support specific replacements. Three unresolved interaction assays remain UNDECIDED. Binding to a kinase is not over-annotation merely because the term is broad.

### Ligand and signaling scope

- [PMID:32235336](https://pubmed.ncbi.nlm.nih.gov/32235336/), full text section 3.5 and Discussion: endogenous wild-type ALK2 mediates activin-dependent SMAD1/5 signaling in selected cell models. [PMID:26735394](https://pubmed.ncbi.nlm.nih.gov/26735394/) adds hepatocyte activin-B evidence. These qualify a blanket claim that activins signal through ACVR1 only in FOP mutants. [PMID:26333933](https://pubmed.ncbi.nlm.nih.gov/26333933/) still establishes the pathological R206H activin-A response driving heterotopic ossification.
- [PMID:29376829](https://pubmed.ncbi.nlm.nih.gov/29376829/), full text Results/Fig. 3 and Discussion: TGFBR1 activates ACVR1 through phosphorylation after TGF-beta stimulation. This supports pathway participation. GO:0005025's live QuickGO definition requires association with a TGF-beta/type-II-receptor complex; that exact activity, and direct TGF-beta binding, remain unresolved. The term is not a generic TGF-beta-superfamily label.
- [PMID:26598555](https://pubmed.ncbi.nlm.nih.gov/26598555/), full text Fig. 3F-H: ALK2 associates with c-Src and contributes to BMP6-dependent signaling in endothelial cells. [PMID:19736306](https://pubmed.ncbi.nlm.nih.gov/19736306/) distinguishes endoglin-dependent pro-migratory effects from SMAD-mediated inhibitory effects. These are contextual outcomes.
- [PMID:38588481](https://pubmed.ncbi.nlm.nih.gov/38588481/), full text: hepatocyte Alk2 contributes to HJV-hepcidin signaling and systemic iron balance. This does not settle the more specific intracellular iron-homeostasis annotation supported by the sparse cached record for PMID:31800957.

### Ortholog evidence and unresolved assays

Live QuickGO mouse P37172 annotations trace the cardiac transfers to [PMID:16140292](https://pmc.ncbi.nlm.nih.gov/articles/PMC1361261/). Primary full-text Results/Figs. 1-5 support cushion formation, fusion, septal and valve development, endothelial transformation and downstream transcription. The published endothelial knockout result leaves outflow septation intact, but the Discussion contrasts neural-crest deletion defects in [PMID:15226263](https://pubmed.ncbi.nlm.nih.gov/15226263/). The transferred NOT row therefore stays UNDECIDED with its flag intact and its lineage limitation explicit.

[PMID:10704880](https://pubmed.ncbi.nlm.nih.gov/10704880/) explicitly reports apical ActR-I localization in developing mouse epithelia. The inflammation donor [PMID:12151307](https://pubmed.ncbi.nlm.nih.gov/12151307/) provides expression-based evidence, leaving participation uncertain. The exact cardiac and dorsal-polarity assays in PMID:19506109 and the original binding assays in PMID:8242742/PMID:12054694 remain incompletely accessible. A title foregrounding another receptor or species is not proof of curation error.

The cached PMID:16140292 record is abstract-only; its primary full text was inspected separately online. Full-text-specific decisions use reference-only support with figure locations above, and do not claim cached quote verification. Newly added references were fetched with the native publication helper. Existing publication caches and provider outputs were not edited.

Falcon research failed authentication; its Perplexity-lite fallback failed with insufficient quota. No provider report was produced or synthesized under a provider filename. This dated section records the manual primary-source follow-up. The shared retained runtime was reused without installation; direct cache/validation helpers use project code from this registered checkout.
