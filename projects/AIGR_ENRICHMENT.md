---
title: "AIGR and GO Enrichment"
description: Does applying the AIGR change set to GOA improve GO enrichment of external gene sets?
maturity: IN_PROGRESS
tags: [EVALUATION, PIPELINE]
index_group: CROSS_CUTTING
species: [human]
manifest:
  artifacts:
    - href: https://claude.ai/artifact/7YbKPmXwjvK774kxnbL82L
      title: Project brief
      description: AI generated
---
# AIGR and GO Enrichment

**Bottom line:** Marking a row `MARK_AS_OVER_ANNOTATED` is the AIGR action that
changes enrichment most per row. In the 2026-12 rerun, dropping those rows from
the reviewed GOA removed 2.3× as many enrichment hits as dropping the same number
of random reviewed rows (83,636 hits lost, against 33,420–39,443 for 10 random
draws, across 17,743 external gene sets). The hits it removes are more general
than the random draws remove: mean information content 5.53 (null 5.69–5.96), and
35.7% are terms annotating more than 1,000 genes (null 29.0–33.8%). The cost is
small, now measurable, and almost entirely on terms the gene-set curators
themselves mark `confirmatory`: true, but entailed by how the set was built, such
as "response to lipopolysaccharide" for an LPS-stimulation signature. Against
1,069 curated gene-set interpretations it recovered 1,558 of 4,222 confirmatory
terms (base 1,617; random draws 1,589–1,602) and 71 of 170 `mechanistic` terms,
the non-obvious processes that make an enrichment informative (base 70; random
draws 70–73). Of the 35 expected CORE terms it lost, 33 are confirmatory. A
handful of the rows behind them are review calls worth revisiting.

`REMOVE` barely moves enrichment, because 96% of its rows are on terms annotating
more than 1,000 genes and 95% are IPI `protein binding`, which the pipeline drops
anyway. `MODIFY` and `NEW` are always applied. Dropping `KEEP_AS_NON_CORE` rows
costs far more CORE recall than random rows do, so non-core annotations are
needed for enrichment and stay in.

## Question

Does applying the AI Gene Review change set to GOA make GO enrichment of
*external* gene sets better: cancer and pathway sets, chemical-exposure
signatures, MSigDB, single-cell markers, and the Ballouz 2017 disease sets? The
gene sets are not ours, and nothing in them was used to make a review.

## Design

- **Engine and corpus.** The enrichment engine is genesets-rs; the external sets
  and their curated GO interpretations are the monarch-initiative/genesets
  `curation/` corpus, read at tag `curation-2026-12-19` (1,795 sets). The eval
  code is `evals/aigr_changeset/` and the `scripts/*aigr*` files in genesets-rs
  (commit `f54fd9c`).
- **Change set.** All 5,370 human reviews at ai-gene-review `b24df245cd`
  (307,763 reviewed rows) exported as a GOA change set and matched to the GOA
  build of 2026-05-21.
- **Background: proteins only.** The universe is UniProtKB gene products. RNAcentral
  entities and ComplexPortal complexes are excluded: a protein-coding gene list is
  never tested against ncRNA or complex annotations. Direct `GO:0005515` protein
  binding is dropped from every variant; it is uninformative and being retired as a
  direct annotation.
- **Variants.** `aigr_base` drops `REMOVE`, applies `MODIFY` (replacement term) and
  `NEW`. On top of it, a 2×2: `aigr_drop_moa` (drop `MARK_AS_OVER_ANNOTATED`),
  `aigr_drop_noncore` (drop `KEEP_AS_NON_CORE`) and `aigr_drop_both`. Each drop is
  compared with 10 nulls that drop the same number of other reviewed rows.
- **Curated arm.** Sets with a curated GO interpretation score CORE recall (expected
  core process and component terms that come back significant) and nonspecific hits
  (terms the curator labelled as noise). Each expected term also carries the gene-set
  curator's `insight`: `confirmatory` (entailed by the set's construction, such as
  its stimulus, recorded separately as a `chemical_perturbagen` context) or
  `mechanistic` (not entailed; a genuine enrichment insight). Both are scored.
- **Breadth arm.** 20,157 external sets in 15 collections, a per-set raw-p cutoff of
  0.05 / non-empty terms, tiered by review exposure (share of a set's genes that have
  a review). Lost hits are characterized by mean information content and the fraction
  of general terms (> 1,000 genes).

## Results (2026-12-23 rerun)

What grew since the first runs (2026-10 and 2026-11): reviews 3,817 → 5,370;
over-annotated rows matched in GOA 7,343 → 12,610; scoreable curated sets 128 →
1,069. The GOA build is the same.

### Breadth arm, sets with ≥ 25% review exposure (17,743 sets)

| variant vs reference | hits lost | mean IC of lost hits | general fraction |
|---|---:|---:|---:|
| `aigr_base` vs all GOA | 44,780 | 5.94 | 31.8% |
| drop over-annotated vs base | **83,636** | **5.53** | **35.7%** |
| null, same number of random rows (10) | 33,420–39,443 | 5.69–5.96 | 29.0–33.8% |
| drop non-core vs base | 314,359 | 5.77 | 31.4% |
| null, same number of random rows (10) | 140,035–148,181 | 6.08–6.20 | 27.0–29.0% |

The 10–25% exposure tier shows the same pattern for over-annotation: 2,489 hits
lost (null 861–1,152), mean IC 5.11 (null 5.47–5.99), 43% general (null 28–37%).
The November run (3,817 reviews) gave 36,356 lost (null 14.7k–17.0k), IC 5.62
(null 5.84–6.18), 35% general (null 26–34%): the signal has doubled in size with
the corpus and kept its character.

### Curated arm (1,069 sets)

| variant | CORE recovered (of 2,223) | nonspecific hits | significant hits |
|---|---:|---:|---:|
| all GOA | 1,043 | 201 | 56,185 |
| `aigr_base` | 1,033 | 199 | 55,790 |
| drop over-annotated | 1,005 | 186 | 52,107 |
| null (10), mean [range] | 1,025 [1,016–1,031] | 189 [186–191] | 54,472 [54,330–54,787] |
| drop non-core | 937 | 145 | 40,540 |
| null (10), mean [range] | 984 [979–994] | 173 [167–179] | 49,680 |

Split by the gene-set curators' `insight` (all expected terms, any category):

| variant | confirmatory recovered (of 4,222) | mechanistic recovered (of 170) |
|---|---:|---:|
| all GOA | 1,645 | 68 |
| `aigr_base` | 1,617 | 70 |
| drop over-annotated | **1,558** | **71** |
| null (10), range | 1,589–1,602 | 70–73 |
| drop non-core | 1,408 | 68 |
| null (10), range | 1,507–1,538 | 66–71 |

In November, with 128 sets, the over-annotation drop was indistinguishable from the
null on CORE recall (206 vs 204–207). With 1,069 sets it is distinguishable: it
loses CORE terms faster than random rows do, and removes nonspecific hits at the
null's lowest rate. The `insight` split locates the loss: it is on confirmatory
terms, while mechanistic recall is unchanged (71 vs 70, inside the null's 70–73;
with 170 mechanistic terms the arm cannot resolve a gain). So the curated gold says
over-annotation pruning costs design-entailed terms and nothing measurable of the
informative ones; the breadth arm is the evidence that what it removes is the
general end of the ontology.

### Where the CORE losses come from

`AIGR_ENRICHMENT/results/moa_core_loss_attribution.tsv` traces each of the 35 lost
(set, CORE term) pairs to the over-annotated rows that removed it
(`AIGR_ENRICHMENT/scripts/moa_core_loss_attribution.py`). 33 of the 35 are
`confirmatory`, one is `mechanistic` and one has no `insight`. They fall into three
groups:

1. **The set's stimulus (about 12 pairs).** Interferon and LPS signatures carry
   `response to type I interferon` and `response to lipopolysaccharide` as core,
   confirmatory terms, alongside the stimulus as a context: the gene-set curators
   already separate "the set is the response to X" from mechanism. Those come from IEA rows such as FOS, CCR7,
   EDN1 and LTA `response to lipopolysaccharide`, and from OAS2, OAS3 and OASL
   `type I interferon-mediated signaling pathway`, which reviewers marked
   over-annotated because the OAS proteins are interferon-induced effectors, not
   part of the receptor-to-ISGF3 signalling pathway. The disagreement is about the GO rows,
   not the gene-set curation: the gene-set claim is true by construction, while the
   gene-level rows that carry it are mostly expression-based IEA, which the
   reviews judge is not something the product does. For the OAS rows a
   `MODIFY` to `response to type I interferon` or a defence-response term may be a
   better review action than over-annotation, and would keep the hit honestly.
2. **Defensible calls the gold disagrees with.** CD4, CD8A and CD8B `T cell receptor
   complex` (coreceptors, not TCR complex subunits); Reactome TAS secretory-granule
   lumen rows from neutrophil degranulation proteomics; CADM1, GABBR1 and GRIN1
   `synaptic vesicle`.
3. **Calls worth a second look.** VHL `negative regulation of cell population
   proliferation` (IDA, IMP and TAS rows on a tumour suppressor), DHH `myelination`,
   TLR1 `microglial cell activation`, CENPF `mitotic spindle assembly checkpoint
   signaling`.

## Next steps

- Re-review group 3, and decide a convention for interferon-stimulated effectors
  carrying the interferon signalling-pathway term (group 1).
- Report the curated arm by `insight` in the genesets-rs scorer and null
  comparison, not only as pooled CORE recall, which mixes design-entailed terms
  with informative ones.
- Grow the `mechanistic` labels: 170 terms are too few to resolve a gain from
  over-annotation pruning, only to rule out a loss.
- Score over-annotation by term class (`response to` chemical, broad signalling and
  transcription-regulation terms, generic components) to see which classes carry the
  breadth signal.
- Upstream: over-annotated rows that are IEA (39% of them) point to the mappings that
  generate them; those are candidates for `source_defects` and mapping reviews.

## Data

`AIGR_ENRICHMENT/results/` holds the report tables from the 2026-12-23 rerun:
`curated_summary.tsv`, `breadth_summary.tsv` (per collection),
`breadth_by_exposure.tsv`, `curated_core_term_changes.tsv` and `report.json`
(including the null distributions). All are pipeline output from
genesets-rs `scripts/run_aigr_changeset_eval.py`.
