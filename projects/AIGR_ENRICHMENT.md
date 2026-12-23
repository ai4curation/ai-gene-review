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

**Bottom line:** Results depend on where the benchmark gene sets come from, so
they are reported by provenance: *measured* (one study's expression, screen or
genetic data), *knowledge-derived* (pathway and literature compilations, which
share sources with GO) and *computational* (motif and module predictions).

- **Dropping `MARK_AS_OVER_ANNOTATED` rows** makes enrichment hits more specific
  than the full GOA on measured and knowledge-derived sets, where random removal
  of as many gene–term pairs makes them less specific. It costs fewer curated
  targets than random removal on knowledge-derived sets and about as many on
  measured and computational sets: on measured data its gain is specificity, not
  target recovery.
- **IBA only** keeps about a third of hits. On measured sets they are more
  specific than the full GOA's and targets keep their rank, but target p-values
  weaken by a median 1.6 orders of magnitude and recovery at a cutoff halves. On
  knowledge-derived sets IBA loses on every measure.
- **No source** recovers more targets at a cutoff than the full GOA on any
  benchmark. Dropping `KEEP_AS_NON_CORE` rows costs targets well beyond random
  removal, so non-core annotations stay.

The write-up, set out as a methods paper (benchmarks, methods, four metrics,
results by provenance), is the [project brief](https://claude.ai/artifact/7YbKPmXwjvK774kxnbL82L).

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
  `aigr_drop_noncore` (drop `KEEP_AS_NON_CORE`) and `aigr_drop_both`. For comparison,
  `iba` and `iba_iea` (IBA, and IBA plus IEA, rows only) and `iba_aigr` (IBA pairs
  that AIGR removes or marks over-annotated taken out).
- **Controls.** The eval's built-in nulls drop the same number of other reviewed
  *rows* (10 draws). Because over-annotated rows are unusually often the only
  support for their gene–term pair, that removes less than half as many pairs
  (4,528 against 9,940), so the decisive control is pair-matched: AIGR base minus
  9,940 random direct pairs of reviewed genes (`pairnull_moa_00..04`). IBA is
  compared with all-GOA pairs sampled to its 67,576 (`rand_iba_00..04`).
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

## Benchmark grid by provenance

`AIGR_ENRICHMENT/scripts/benchmark_grid.py` classes every collection by
provenance and scores every method on four metrics: (a) curated targets
recovered at Bonferroni-adjusted p < 0.05, (b) median rank of targets among all
terms tested, (c) per-set median change in −log10 p of targets against the full
GOA, and (d) on unlabelled sets, hits kept and their mean information content.
Labelled sets here are all 1,718 curated interpretations and all 6,690 target
terms (every term not labelled nonspecific or false), not only the sets where the
full GOA gives a hit, which favoured the full GOA in the earlier tables below.
Random ranges are over 5 pair-matched draws and 3 (labelled) or 5 (unlabelled)
IBA-sized draws. Output: `AIGR_ENRICHMENT/results/benchmark_grid.json`.

| provenance | labelled sets (targets) | unlabelled sets |
|---|---:|---:|
| measured | 1,348 (5,069) | 10,661 |
| knowledge-derived | 251 (1,202) | 5,072 |
| computational | 119 (419) | 4,424 |

Labelled metrics, all targets:

| method | measured: recovered / rank / Δp | knowledge: recovered / rank / Δp | computational: recovered / rank / Δp |
|---|---|---|---|
| full GOA | 947 / 138 / – | 726 / 34 / – | 62 / 166 / – |
| AIGR | 936 / 137 / 0.00 | 710 / 33 / 0.00 | 64 / 167 / 0.00 |
| over-annotated dropped | 894 / 138 / +0.03 | **697** / **31** / +0.02 | 59 / 163 / +0.03 |
| random pairs, matched | 889–911 / 138–142 / +0.02 to +0.03 | 677–691 / 33–36 / −0.04 to 0.00 | 59–61 / 163–173 / +0.02 |
| IBA + IEA | 654 / 143 / −0.63 | 537 / 51 / −3.16 | 43 / 127 / −0.62 |
| IBA | 424 / 140 / −1.56 | 389 / 52 / −5.88 | 28 / **106** / −1.15 |
| random, IBA-sized | 191–222 / 218–223 / −2.3 | 226–245 / 92–102 / −7.8 | 10–21 / 209–236 / −1.7 |

Sets whose targets weaken by more than half an order of magnitude when
over-annotated rows are dropped, against random removal of as many pairs: 132 vs
128–178 (measured), 49 vs 74–98 (knowledge-derived), 16 vs 10–14
(computational).

Unlabelled metric (d), mean information content of hits (hits kept):

| method | measured | knowledge-derived | computational |
|---|---:|---:|---:|
| full GOA | 5.182 (100%) | 6.288 (100%) | 4.728 (100%) |
| AIGR | 5.203 (99.6%) | 6.296 (98.9%) | 4.734 (99.6%) |
| over-annotated dropped | **5.212** (94.2%) | **6.318** (93.8%) | 4.720 (95.7%) |
| random pairs, matched | 5.175–5.185 | 6.250–6.262 | 4.694–4.710 |
| IBA + IEA | 5.122 (48.6%) | 6.052 (58.3%) | 4.417 (58.1%) |
| IBA | **5.337** (29.7%) | 5.915 (34.5%) | 4.392 (35.1%) |
| random, IBA-sized | 4.12–4.24 | 5.09–5.18 | 3.68–3.90 |

Pooling hid two of these effects: knowledge-derived sets contribute most hits, so
pooled, IBA's hits look less specific than the full GOA's and the over-annotation
drop looks better than random at recovering targets. Mechanistic targets are too
few to separate methods (152 measured, 95 knowledge-derived), though on measured
sets their median rank under the over-annotation drop (55.5) is better than under
the full GOA (78.5) and at the good end of random removal (64.5–90.5).

The sections below are the earlier pooled analyses, kept for the record.

## Pooled results (2026-12-23 rerun)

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
null on CORE recall (206 vs 204–207). With 1,069 sets it is distinguishable from
the row-matched null: it loses CORE terms faster than random rows do (but see the
pair-matched control below, which reverses this), and removes nonspecific hits at the
null's lowest rate. The `insight` split locates the loss: it is on confirmatory
terms, while mechanistic recall is unchanged (71 vs 70, inside the null's 70–73;
with 170 mechanistic terms the arm cannot resolve a gain). So the curated gold says
over-annotation pruning costs design-entailed terms and nothing measurable of the
informative ones; the breadth arm is the evidence that what it removes is the
general end of the ontology.

### Pair-matched control

Matched on gene–term pairs rather than rows, the over-annotation drop is better
than random removal on every measure (`results/pairnull_compare.json`,
`results/p_impact_summary.json`):

| over-annotated dropped vs AIGR base | over-annotated | random pairs (5 draws) |
|---|---:|---:|
| external sets ≥ 25% reviewed: hits lost | 83,636 | 74,067–77,793 |
| mean IC of hits lost | **5.53** | 6.17–6.24 |
| hits lost on terms > 1,000 genes | **35.7%** | 26.7–28.4% |
| mean IC of hits kept (base 5.744) | **5.757** | 5.700–5.706 |
| curated: core terms recovered (base 1,033) | **1,005** | 995–1,003 |
| curated: mechanistic recovered (of 170) | 71 | 68–71 |
| curated: confirmatory recovered (of 4,222) | 1,558 | 1,545–1,562 |
| sets whose mechanistic terms weaken (> 0.5 in −log10 p; of 122) | **7** | 19–30 |
| sets whose confirmatory terms weaken (of 1,638) | **151** | 185–232 |

The row-matched result above, that the drop costs core recall, was an artefact of
the row-matched control removing half as many annotations.

### IBA only versus AIGR filtering

| variant | external-set hits kept | sets with any hit | mean IC of kept hits | core (of 2,223) | mechanistic (of 170) | nonspecific |
|---|---:|---:|---:|---:|---:|---:|
| all GOA | 1,164,720 | 15,492 | 5.729 | 1,043 | 68 | 201 |
| over-annotated dropped | 1,096,609 | 15,466 | **5.751** | 1,005 | 71 | 186 |
| IBA + IEA | 639,757 | 14,342 | 5.571 | 767 | 54 | 115 |
| IBA only | 383,172 | 12,526 | 5.550 | 538 | 45 | 76 |
| IBA, then AIGR | 370,690 | 12,374 | 5.553 | 515 | 47 | 73 |
| random thinning to IBA size (5) | 358,034–368,715 | 12,133–12,241 | 4.62–4.72 | 281–312 | 20–25 | 67–79 |

(`results/iba_compare.json`; external sets are all 20,157.) Per curated gene set,
the median change in −log10 p of expected terms against the full GOA
(`results/p_impact_summary.json`):

| variant | mechanistic sets weaker / same / stronger (median) | confirmatory sets weaker / same / stronger (median) |
|---|---|---|
| AIGR base | 8 / 99 / 18 (0.00) | 79 / 1,492 / 68 (0.00) |
| over-annotated dropped | 15 / 90 / 20 (+0.05) | 207 / 1,363 / 69 (+0.03) |
| IBA + IEA | 71 / 39 / 12 (−1.39) | 978 / 585 / 75 (−0.83) |
| IBA only | 102 / 12 / 8 (−2.89) | 1,292 / 285 / 61 (−1.91) |
| random thinning to IBA size | 113 / 3 / 6 (−4.58) | 1,453 / 166 / 19 (−2.76) |

IBA is a much better thinning than random: at the same number of pairs it keeps
about 1.8× the core and 2× the mechanistic terms, and its kept hits stay close to
the full GOA's specificity where random thinning collapses onto general terms. But
it loses half the expected core terms, about 3,000 sets lose every hit, the typical
set's mechanistic terms weaken by 2.9 orders of magnitude, and what remains is
slightly *less* specific than the full GOA. The loss is power more than ordering:
ranked among all terms tested for a set, an expected confirmatory term moves up in
629 sets and down in 522 under IBA. Filtering IBA with AIGR changes little, because
only about 970 IBA rows are marked over-annotated.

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

- Grow the mechanistic targets, especially on measured sets, where the rank
  signal for AIGR is suggestive but rests on 152 terms.
- Report IBA's per-set hit loss and specificity gain on measured data as a
  trade-off curve, alongside the full GOA.
- Replace the row-matched nulls in genesets-rs `run_aigr_changeset_eval.py` with
  pair-matched ones, and score p-value and rank changes there (currently in this
  project's `scripts/`).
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

The IBA comparison and pair-matched controls are scored by this project's
`scripts/`: `build_comparison_variants.py` writes the extra variants into the
eval directory, `enrichment_compare.py` scores them (`iba_compare.json` against
all GOA, `pairnull_compare.json` against AIGR base), and `p_impact.py` with
`summarize_p_impact.py` produce `p_impact_summary.json`.
`benchmark_grid.py` produces the provenance grid, `benchmark_grid.json`. The per-term p-value
table behind the summary (about 100,000 rows) is regenerated by `p_impact.py`
and not committed.
