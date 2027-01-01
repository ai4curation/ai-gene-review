# RON2L2 manual notes

Provider deep research was not generated for `TOXGM RON2L2` because this batch
is running without sub-workers and the Falcon/Perplexity route failed for the
paired RON2 run. These notes summarize the cached primary literature used for
the manual review.

## Core literature

- Fritz et al. profiled oocyst transcripts and identified a sporozoite-enriched
  RON2 paralog, RON2L2/SporoRON2, expressed with a sporozoite-specific AMA1
  paralog [source: PMID:22347997 "there was a specific up-regulation in d10 (and d4) oocysts of paralogous genes for both RON2"].
- The paired oocyst proteomics paper detected both SporoRON2 and SporoAMA1 at
  protein level in oocysts, while noting that their true function still needed
  work [source: PMID:22279555 "SporoAMA1 and SporoRON2, were readily detected in the oocyst proteome reported here"].
- Poukchanski et al. showed that RON2L2/sporoRON2 and sporoAMA1 form a specific
  pair: sporoRON2 D3 pulls down sporoAMA1, does not detectably bind generic
  AMA1, crystallizes with sporoAMA1, and specifically blocks sporozoite invasion
  into HFFs [source: PMID:23940612 "they interact specifically and exclusively, with no detectable interaction of sporoAMA1 with generic RON2 or sporoRON2 with generic AMA1"].
- The same study left the compartment unresolved: sporoRON2 was apical and
  partially colocalized with ROP2/3/4 rather than RON4, but the authors could
  not capture sporozoites at the moving junction [source: PMID:23940612 "we were unable to identify sporozoites that were unambiguously in the process of invasion"].

## Annotation decisions

- The two existing GOA rows are UniProt SubCell IEA projections from
  by-similarity `Secreted` and `Host cell membrane` statements. The topology is
  well inferred from the RON2-like signal peptide, transmembrane helix,
  extracellular D3 segment and PDB 3ZLD structure, but the direct sporoRON2 work
  did not show host membrane insertion or exact secretion route. Both rows are
  kept as non-core by-similarity locations pending direct sporozoite
  moving-junction localization.
- The direct function is the sporoRON2/sporoAMA1 interaction. The review adds
  `GO:0098632 cell-cell adhesion mediator activity` for the specific
  D3-mediated binding interface.
- `GO:0020007 apical complex` is added as the direct component supported by
  sporozoite immunostaining while the exact storage organelle and
  moving-junction destination remain unresolved.
- The D3 invasion-blocking assay supports a new, stage-specific
  `GO:0085017 entry into host cell by a symbiont-containing vacuole` annotation,
  with IMP evidence for the recombinant-fragment perturbation.

## Open points

- Endogenous localization of sporoRON2 in life-cycle-competent parasites is the
  major missing experiment.
- It is unknown whether RON2L2 uses the canonical RON4/5/8 host-side machinery
  or a sporozoite-specific, RON4-independent moving-junction architecture.
