# Spec choices

The class is `BenchmarkSpec` in `packages/aigr-benchmark/src/aigr_benchmark/schema/benchmark.yaml`.

- **Taxon**: set `taxon.id`, `label` and `gaf_code`, the GO release species code
  (HUMAN, MOUSE, YEAST, ...).
- **Releases**: list them with
  `curl -sL https://release.geneontology.org/ | grep -o '20[0-9-]*' | sort -u`.
  `baseline_release` must be on or before `cutoff_date`. Use the newest release
  as `current_release` unless told otherwise.
- **`min_reference_date`**: a GO time split only shows that the GO record is new;
  a model may still have read the paper. Set this floor on or after the training
  cutoff of the models to be evaluated. A target passes only if all its
  supporting papers do. In the example window, 182 human proteins have such
  papers from 2025-06 or later and only 6 from 2026-06 or later,
  so report the counts before you settle on a date. A feature quota may set its
  own `min_reference_date`. When it does, say so in the spec description.
- **Aspects, `go_branches`, `evidence_codes`**: the evidence default is CAFA's EXP,
  IDA, IPI, IMP, IGI, IEP, TAS and IC.
- **`include_negated`**: set this to true whenever pseudoenzymes are requested,
  because "NOT catalytic activity" is the interesting target.
- **`positive_controls`**: for NOT targets on pseudoenzymes, add an active family
  member with the same catalytic term (`protein`, `term`, `paired_with`,
  `description`). The description names the pair and any substitution, since it
  is the only rationale that survives in the built benchmark. Prefer the
  paper's own control when it has a baseline direct-assay row. The builder
  takes its evidence from the strongest baseline experimental row and fails if
  there is none.
- **`max_proteins_per_reference`**: a reference that adds annotations to more
  proteins than this is treated as high-throughput, and its rows are dropped.
- **Features**: use a `PSEUDOENZYME` quota with a UniProt query (see the
  example). Its hits are candidates, not literature-checked labels.
- **Conditions**: blind (with `shuffle_control`), organism, full and
  agent-review: what a predictor may see, with no tool or model.
- **Predictors** (optional): each predictor planned for the benchmark, with its
  `model` and, only when known, its `model_training_cutoff`, so that
  `reference_recency` can say which predictors the benchmark is fair for.
- **Other fields**: `decoys_per_item` (3), `seed`, `size`, `dev_fraction`,
  `near_duplicate_threshold` (0.8, also the SIMILAR and near-duplicate cut in
  the measures and difficulty rules).
- **`homolog_taxa`** (optional): leave it out to read the default reference
  species. List taxa (with `gaf_code` for a species not in
  `sources.HOMOLOG_SOURCES`) only when the request fixes them. Report
  `n_species_checked` from any target's homolog measure.
- **`target_filters`** (optional): turn a request for a kind of target into
  conditions on measure paths, all of which must hold. For "no experimental
  annotation, no IBA, no close homolog, all papers after the cutoff":

  ```yaml
  target_filters:
  - {measure: item.prior_knowledge.n_experimental_terms, operator: EQUALS, value: '0'}
  - {measure: target.prior_knowledge.predicted.iba.relation, operator: EQUALS, value: NONE}
  - {measure: target.prior_knowledge.homolog.level, operator: NOT_IN, values: [SUBFAMILY]}
  - {measure: item.prior_knowledge.literature.cutoffs.n_papers_before_cutoff, operator: EQUALS, value: '0', predictor: <name>}
  - {measure: item.prior_knowledge.literature.n_papers_undated, operator: EQUALS, value: '0'}
  ```

  Keep the undated condition beside any "no paper before the cutoff"
  condition: an undated paper is not counted before the cutoff. Measure paths
  are checked against the schema, so a misspelt path stops the build.

  A filter on a per-predictor measure must name the `predictor`, and that
  predictor needs a `model_training_cutoff`. Filters can empty a draw: report
  how many items were drawn against the requested size, and do not relax a
  filter without asking.
- **`strata`** (optional): the same conditions, named, to report on a subset
  without restricting the draw. Copy the two strata in the example spec. In a
  stratum, a per-predictor condition without `predictor` reads the scored
  predictor, so it appears only in score reports.
- **`stratify_by`** (optional): leave it out for the defaults
  (`knowledge.DEFAULT_STRATIFY_BY`). Set it only to add or drop measure paths.
