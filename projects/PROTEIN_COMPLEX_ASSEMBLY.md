---
title: "Protein-containing complex assembly: who should carry the term?"
description: "Mines GO complex assembly annotations and drafts best practice for subunits, chaperones and assembly factors."
maturity: IN_PROGRESS
tags: [PIPELINE]
index_group: CROSS_CUTTING
species: [SCHPO, yeast, human, mouse, DROME]
genes: [DROME/Atxn7, mouse/Taf10, SCHPO/tra1, SCHPO/tra2, SCHPO/tti2, SCHPO/swo1]
autolink_gene_symbols: false
---

# PROTEIN_COMPLEX_ASSEMBLY

## Goal

Help GO settle when a gene product should be annotated to `GO:0065003` protein-containing complex assembly or one of its descendants. The question came up when `GO:0036285` SAGA complex assembly was proposed for obsoletion (go-ontology 31629). Both of its experimental annotations are to SAGA subunits, and no written guideline said whether that is right.

## Bottom line so far

- **Subunits are often annotated to the assembly of their own complex.** 555 experimental rows on 397 genes across nine organisms have this form. 316 of them rest on mutant or genetic evidence.
- **That form is a flag for review, and does not by itself make a row wrong.** In a hand-read sample of 32 such mutant rows, 14 abstracts showed only that the complex needs the protein. Another 11 described a protein that acts on other parts or is an assembly factor.
- **Our own reviews have not applied the draft rule.** They kept 60 of 64 existing own-complex rows with mutant evidence, and added 35 `NEW` rows of the same form.
- **Folding a subunit is a separate case that the draft rules do not cover.** The TTT complex and Hsp90 mature Tra1 before it joins SAGA. PomBase annotated this as folding and adaptor activity, and did not use an assembly term.

The full analysis is in the [mining report](PROTEIN_COMPLEX_ASSEMBLY/REPORT.md). The draft guidance is in [recommendations](PROTEIN_COMPLEX_ASSEMBLY/RECOMMENDATIONS.md).

## Scope

| Group | Terms | Treatment |
|---|---|---|
| Complex assembly | `GO:0065003` and its descendants, outside the oligomerization branch | Main analysis |
| Oligomerization | `GO:0051259` protein complex oligomerization and its descendants | Counted separately; GO decided in 2019 that oligomeric state is out of scope |
| Related | `GO:0043254` regulation of complex assembly; `GO:0042802`, `GO:0042803` and `GO:0046982` self- and hetero-association activities | Counts only |

## Method

1. **Mine annotations.** GO links many assembly terms to the complex they build. Comparing that link with a gene's `part_of` annotations finds proteins annotated to the assembly of their own complex.
2. **Mine our reviews.** The same test is applied to every AI gene review, and the actions are tabulated.
3. **Read cases.** A fixed random sample of abstracts checks what the test means. Selected genes get full reviews.
4. **Compare with the rules.** Findings are set against the draft GO Consortium Decision Records (CDRs), mainly PC-10, PC-11 and PC-12, and the tracker discussions behind them. The CDRs are AI-drafted proposals on a demonstration site, and no curator has reviewed them.

Recommendations that need a change to the ontology or the CDRs are written as proposals in this project. Nothing is changed upstream from here.

## Genes

| Set | Genes | Why |
|---|---|---|
| SAGA assembly rows | DROME/Atxn7, mouse/Taf10 | The only two experimental annotations to `GO:0036285`; already reviewed |
| PMID:31748520 | *S. pombe* tra1, tra2, tti2 and swo1 | One paper with four roles: a peripheral subunit, a scaffold subunit, a cochaperone subunit and a general chaperone |

## Related projects

- [Protein complex functions](PROTEIN_COMPLEX_FUNCTIONS.md) covers which subunits receive a complex's molecular function.
- [Complex Portal](COMPLEXPORTAL.md) covers annotations derived from curated complexes.

# STATUS

- [x] Mine existing annotations and AI gene reviews
- [x] Draft recommendations against the CDRs
- [ ] Review the four genes from PMID:31748520
- [ ] Decide the open questions in the recommendations
- [ ] Revisit the own-complex rows in our reviews, once the rule is agreed
