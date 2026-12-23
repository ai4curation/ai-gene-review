# Time-split annotation benchmarks

`ai-gene-review benchmark` (or `aigr-benchmark`) builds benchmarks of protein function annotations
that no predictor could have seen. A target is an annotation that is in a later
GO release and absent from a baseline release on or before a cutoff date. The
targets are then checked, mostly by code, for leakage, near-duplication and
balance. The schema is `packages/aigr-benchmark/src/aigr_benchmark/schema/benchmark.yaml` (LinkML). The
skill that drives it is `.claude/skills/benchmark-builder/`. The worked example is
`benchmarks/human-goa-2025-06/`.

The code is its own installable package, `aigr-benchmark` (import name
`aigr_benchmark`), a uv workspace member in `packages/aigr-benchmark/`. It
depends only on jsonschema, pydantic, PyYAML, requests and Typer, so another
project can build and score benchmarks without installing ai-gene-review; see
its [README](../packages/aigr-benchmark/README.md). `ai-gene-review benchmark`
is the same command-line app, and the `just benchmark-*` recipes call it.

## Purpose

The benchmark expands the analysis in the fable-sequence-to-function preprint
(`ai4curation/fable-sequence-to-function`). That preprint asked small,
hand-built questions of a model that sees the sequence alone. This benchmark asks
the same kind of question on many more proteins, with time-split, leakage-checked
targets. It also compares conditions item by item. A condition is what a
predictor is allowed to see, not which predictor runs:

| condition | context | what the predictor sees |
|---|---|---|
| `blind` | `BLIND` | the sequence only (the fs2f protocol), optionally with a shuffled-sequence control |
| `organism` | `ORGANISM` | the sequence plus organism and taxon id |
| `full` | `FULL` | the sequence plus the UniProt-style header: accession, protein name, gene |
| `agent-review` | `AGENT_REVIEW` | combined reasoning: an agent reads the sequence and reasons over knowledge and context, as in an ai-gene-review review seeded with baseline-release annotations only |

The difference between `blind` and `agent-review` on the same item separates
reading the sequence from recalling or retrieving knowledge about the named
protein. Decoy terms and shuffled sequences measure how often a predictor says
yes regardless.

## Predictors

The benchmark knows nothing about any particular predictor. Any of them can
be evaluated under any condition it supports: an LLM tool, a sequence tool
(InterProScan, PANNZER, a DeepGO-style model), an ai-gene-review agent review,
or a curator. The interface has two halves, both LinkML classes in the schema
(with a generated JSON Schema in `packages/aigr-benchmark/src/aigr_benchmark/schema/benchmark.schema.json` and
a Pydantic model in `packages/aigr-benchmark/src/aigr_benchmark/datamodel/benchmark_model.py`):

- **Claims out.** `benchmark export` writes `<id>.fasta` and `<id>-claims.yaml`,
  a `ClaimSet` with one `Claim` (item, protein, FASTA id, GO term) per target,
  NOT target and decoy. A claim never says which of the three it is.
- **Predictions in.** A predictor answers with `Prediction` records: the item
  and the claim or GO term, the predictor's name and version (and model, if
  any), the condition, a verdict (`yes`, `no`, `uncertain`) and/or a score,
  and optional confidence, evidence, cost and provenance. Files are JSONL (one
  record per line) or a `PredictionSet` YAML. `benchmark score` reads only
  this format. In YAML, quote `"yes"` and `"no"` so they remain strings.
  An attempt that returned no answer counts as missing. A score without a verdict counts only with `--threshold`.

An **importer** converts a predictor's native output into predictions
(`packages/aigr-benchmark/src/aigr_benchmark/importers/`). Two exist: `peptalk` (the JSONL
of `peptalk ask`, an example LLM predictor; `export --for peptalk` also writes
its claims TSV) and `reviews` (a folder of ai-gene-review reviews). To evaluate
another tool, add a small importer module, or have the tool write predictions
directly. Use the declared condition names. New predictors can run against a frozen
benchmark. The scorer warns when a predictor is absent from a declared roster
because the check report has no training-cutoff assessment for that predictor.
Use distinct predictor names for configurations you want scored separately.
Each condition, predictor, item, GO term and sequence control identifies one
answer across all input files.

## Workflow

```bash
just benchmark-build  benchmarks/<id>/<id>-spec.yaml    # draw items -> <id>.yaml
just benchmark-check  benchmarks/<id>/<id>.yaml         # -> <id>-check-report.{yaml,md}
just benchmark-export benchmarks/<id>/<id>.yaml         # -> run-inputs/ (FASTA, claims, baseline GOA)
# run any predictor on run-inputs/, then convert its output, for example:
just benchmark-import benchmarks/<id>/<id>.yaml runs/blind.jsonl --from peptalk -o benchmarks/<id>/predictions/blind-peptalk-<model>.jsonl
just benchmark-import benchmarks/<id>/<id>.yaml runs/agent-review/genes --from reviews \
    --condition agent-review --predictor ai-gene-review:<model> -o benchmarks/<id>/predictions/agent-review-<model>.jsonl
just benchmark-score  benchmarks/<id>/<id>.yaml -p benchmarks/<id>/predictions/blind-peptalk-<model>.jsonl -p ...
just validate-benchmarks
```

`build` measures every target's prior knowledge (below). To remeasure a
committed benchmark without redrawing it, for example after adding identity
probes, run `just benchmark-measure benchmarks/<id>/<id>.yaml` and then
`benchmark-check` and `benchmark-score` again. `measure` reads every
`probes/*.jsonl` and `probes/*.yaml` file beside the benchmark unless `--probes`
names other files; with none it keeps the recorded exposure, and `--no-probes`
clears it. `--no-literature` and `--no-uniprot` skip those fetches and keep the
recorded measures. Targets, decoys and
splits are untouched, so predictions and overall scores stay valid.

GO release files and UniProt responses are cached in `.cache/benchmark/`
(git-ignored). `run-inputs/` and `runs/` (native predictor outputs) are
git-ignored too. Commit the converted predictions under
`benchmarks/<id>/predictions/`: they are small, and the committed score report
must be reproducible from them (a test checks this).

### The spec

A `BenchmarkSpec` states the request: taxon, cutoff date, baseline and current
GO releases, aspects, optional GO branches, evidence codes (default: CAFA's EXP,
IDA, IPI, IMP, IGI, IEP, TAS, IC), excluded terms (default: roots, binding,
protein binding), whether NOT annotations count as negative targets, size, seed,
feature quotas (for example `PSEUDOENZYME`, with a UniProt query), the number of
decoys per item, the evaluation conditions (name, context level, whether to
ask a shuffled-sequence control) and, optionally, the predictors planned for
it. Each predictor records its model and, where known, the model's training
cutoff, which the `reference_recency` check compares with the target dates.

`min_reference_date` keeps only targets whose supporting PubMed references
were all published on or after a date. A target that also rests on an older
paper is dropped whole, and the earliest supporting paper becomes the target's
`reference`. A target with any non-PubMed supporting reference (GO_REF,
Reactome) has no checkable date, so it is dropped when the floor is set. This matters more for language models than it did for CAFA. A
GO time split only shows that the GO record is new. A model may have read the
paper. A feature quota can set its own `min_reference_date` when the feature
is too rare to fill from the main window.

### Modes

- `GOA_TIME_SPLIT`: targets are current-release rows that pass the filters and
  the novelty test. Proteins are sampled with the seed, feature quotas first.
  A reference that adds new annotations to more than `max_proteins_per_reference`
  proteins is treated as high-throughput and its rows are dropped.
- `REVIEW_DERIVED`: targets are the ACCEPT and NEW annotations of
  ai-gene-review reviews (`--reviews ...`), kept only when they too are absent
  from the baseline release. Run agentically, the skill first reviews N
  candidate genes with the normal review workflow, then builds from those
  reviews.

Either mode can add `positive_controls`: fixed protein and term pairs, each
with a baseline experimental row for the term or a descendant, which become
targets with `control: true` and `source: BASELINE_CONTROL`. They are known at
baseline by design, so the novelty check reports them as INFO, and they are not
subject to `target_filters` or `size`. Pair each NOT target on a pseudoenzyme
with an active family member (`paired_with`), so that a predictor that answers
no to every catalytic claim scores badly on the controls, while one that copies
the family activity scores badly on the NOT targets. `paired_with` must name a
protein with an item, and a new control item takes that item's split. The novelty
check verifies a control the other way round (FAIL if it is *not* known at
baseline), and `date_window` and `reference_recency` report controls as INFO
(`reference_recency` still states the date against each cutoff). A control's
evidence row is the strongest available: direct assays (EXP, IDA, HDA) first,
then mutant-phenotype and expression inferences (IMP, IGI, IEP and their
high-throughput forms), which do not isolate the activity, then IPI, TAS and
NAS, and IC last, so a control rests on a direct assay where one exists. Give each control a
`description` naming the pair and any substitution, since it is the only
rationale that survives in the built benchmark.
Controls are scored as ordinary targets, so read scores per `target.control`
(add it to `stratify_by`, or define a stratum) rather than as one headline
number. Treat NOT targets that `opposite_polarity_current` WARNs on the same
way: a yes there agrees with a curated experiment that the source review may
have left standing, so report the NOT-target score with and without them. Duplicate entries are added once, `excluded_terms` does not apply to
controls, and a control's `supporting_references` span the term and its
descendants.

Both modes pin each item's UniProt sequence and sequence version, record
PubMed publication dates, attach the review action when the gene has a review,
measure and grade every target (see Prior-knowledge measures), and draw decoys.

## Deterministic checks

`benchmark check` reruns everything against the pinned sources. A hand-edited or
review-derived benchmark is held to the same tests as a drawn one.

| check | what it tests |
|---|---|
| `schema` | the Benchmark validates (closed LinkML/JSON Schema) |
| `novelty` | no baseline experimental row for the term, a descendant, or an alt_id or obsolete id the current ontology maps onto them; for NOT targets, no baseline NOT row to the term or an ancestor (FAIL) |
| `present_in_current` | the row is in the current release (FAIL for GOA targets) |
| `date_window` | the GAF date is on or after the cutoff (WARN only; see below) |
| `opposite_polarity_current` | for a NOT target, positive rows for the term or a descendant in the current release: WARN when any is experimental (a yes then agrees with a curated experiment), INFO when all are predictions |
| `prior_prediction` | the term or a descendant was predicted on the protein at baseline (IBA/PAN-GO, IEA, ISS, ...) |
| `homolog_leakage` | the `homolog` measure: the term or a descendant was experimentally annotated at baseline on a same-subfamily PANTHER homolog in any species read (WARN), only elsewhere in the family (INFO), on no member checked (PASS), or nothing could be checked (INFO) |
| `near_duplicate` | the closest baseline experimental term in the same aspect has Lin similarity at or above the threshold (IC from baseline annotation frequencies; INFO when there is no baseline term to compare) |
| `uniprot_leakage` | the current UniProt entry carries the target in a DR GO line (INFO) or its label in comment text (WARN) |
| `header_leakage` | the protein name shown in FULL conditions shares most of the target label's words |
| `reference_recency` | the earliest supporting paper was published after each listed predictor's model training cutoff |
| `decoy` | decoys neither entail nor are entailed by any current annotation of the protein |
| `feature_label` | a query-derived feature (pseudoenzyme) is supported by the UniProt protein name, not only by comment text |
| `review_agreement` | an ai-gene-review review of the gene keeps (PASS) or contests (WARN) the target |
| `balance` | requested size, aspects and feature quotas met; no single reference supplies more than 25% of targets or targets to more than 10% of items |
| `difficulty` | a recorded difficulty agrees with the grade the measures give now |
| `prior_knowledge` | the recorded experimental, predicted and homolog measures match the ones recomputed from the sources |

## Prior-knowledge measures

CAFA labels each protein `NO_KNOWLEDGE`, `LIMITED_KNOWLEDGE` or
`PARTIAL_KNOWLEDGE` from its own experimental annotations at t0, and nothing
else. The CAFA3 leakage analysis
([projects/CAFA3_LEAKAGE](../projects/CAFA3_LEAKAGE.md)) shows what that label
misses: its "no-knowledge" proteins often had predictions, homolog
annotations, UniProt text and pre-cutoff papers, and models could name them
from sequence. So every target carries one measurement per route to its
answer, in `prior_knowledge` (class `TargetPriorKnowledge`), and every item
the protein-level ones (`ItemPriorKnowledge`). They are computed by
`aigr_benchmark/knowledge.py`.

| measure | what it records | source |
|---|---|---|
| `experimental` | distinct baseline experimental terms of the protein in the target's aspect and in the others (excluded terms left out); the closest same-aspect term, its Lin similarity and its relation to the target | baseline GAF |
| `predicted` | for IBA/PAN-GO (`iba`), IEA (`iea`) and ISS, ISO and other non-experimental codes (`iss`), the baseline row on the protein closest to the target: `EXACT`, `DESCENDANT`, `ANCESTOR` (a proper ancestor other than a root or excluded term), `SIMILAR` (Lin at or above `near_duplicate_threshold`) or `NONE`; and the `best` of the three | baseline GAF |
| `homolog` | experimental knowledge of the term or a descendant on other reviewed members of the protein's PANTHER family at baseline, in every species read: `SUBFAMILY`, `FAMILY`, `NONE` or `NOT_CHECKED`, with member counts and the closest homolog (same subfamily first, then the exact term, then the protein's own species; tree closeness, not sequence identity) | UniProt PANTHER cross-references; baseline GAFs of the benchmark taxon and the `homolog_taxa` |
| `literature` | the target reference's date against the baseline and each declared predictor's `model_training_cutoff`; per item, the number of papers about the protein published on or before the baseline and each cutoff | PubMed dates; NCBI gene2pubmed through UniProt's GeneID cross-references |
| `text` | whether a current UniProt DR GO line carries the target, whether its label is in the current comment text, and, for labels that are, the first UniSave version with it and whether that predates the baseline | current UniProt entry; UniSave |
| `exposure` (per item, optional) | whether a model named the protein from its sequence alone: `EXACT` (name or gene symbol), `FAMILY` (a shared name token) or `NONE`, on the native and the shuffled sequence | `ExposureProbe` records imported from probe runs |

Homologs are read in the benchmark species and, by default, in the reference
species of `sources.HOMOLOG_SOURCES` (mouse, rat, zebrafish, fly, worm, budding
and fission yeast, *Dictyostelium*, *Arabidopsis*, *E. coli*). A spec can list
its own `homolog_taxa`. Releases from 2026 key every species GAF by UniProtKB.
Earlier releases key model organism files by the database's own ids, which are
mapped through UniProt cross-references; worm and *E. coli* have no such
mapping, so they are read only from 2026-layout releases. `n_species_checked`
records how many species were read.

### Difficulty

Difficulty is derived from the measures, and `difficulty_basis` lists the
rules that fired (`knowledge.grade_difficulty`):

| grade | rule | measure |
|---|---|---|
| EASY | E1 the term or a descendant was predicted on the protein | `predicted.best.relation` is `EXACT` or `DESCENDANT` |
| EASY | E2 a same-subfamily homolog had the term or a descendant experimentally | `homolog.level` is `SUBFAMILY` |
| MEDIUM | M1 the protein's closest experimental term is a near-duplicate | `experimental.closest_similarity` at or above the threshold |
| MEDIUM | M2 a predicted ancestor or similar term is a near-duplicate | `predicted.best` is `ANCESTOR` or `SIMILAR` with similarity at or above the threshold |
| MEDIUM | M3 a homolog elsewhere in the family had the term | `homolog.level` is `FAMILY` |
| HARD | none of these | |

An item takes the hardest grade among its targets. NOT targets are not graded.
Literature, text and exposure do not grade difficulty: they depend on the
predictor (its training cutoff, whether it uses tools, what it can recall), so
they are strata instead.

### The legacy CAFA label

`cafa_knowledge_category` is kept for comparison with CAFA and is computed from
the `experimental` measure only: `NO_KNOWLEDGE` with no experimental term in
any aspect, `LIMITED_KNOWLEDGE` with terms only in other aspects, and
`PARTIAL_KNOWLEDGE` otherwise. It ignores every other route, so a
`NO_KNOWLEDGE` target can be well known. Stratify on the measures instead.

### Strata and filters

A `StratumCondition` tests one measure by its dotted path from the target
(`target.prior_knowledge.predicted.iba.relation`, `target.difficulty`) or its
item (`item.prior_knowledge.n_experimental_terms`), with an operator (`EQUALS`,
`NOT_EQUALS`, `IN`, `NOT_IN`, `LESS_THAN`, `AT_MOST`, `AT_LEAST`,
`GREATER_THAN`, `PRESENT`, `ABSENT`) and a value or values. A path through a
per-predictor list (`literature.cutoffs`, `exposure`) reads the record of the
condition's `predictor`, or, in a score report, of the predictor being scored.
A predictor with no record (no stated cutoff, no probe) gives no value, so
the condition is false. Every path in `stratify_by`, `strata` and
`target_filters` is checked against the schema when the spec is used, so a
misspelt path is an error rather than a stratum of unknowns. An undated paper
is not counted before any cutoff, so pair a `n_papers_before_cutoff` condition
with `literature.n_papers_undated` equal to 0, as the example strata do.

- `target_filters` in the spec restricts the draw: candidates are measured in
  seeded random order and accepted until the size and quotas are met, keeping
  only targets that pass every filter.
- `strata` names subsets. The example specs define
  `no-experimental-iba-or-close-homolog` and `unread-by-predictor` (the same,
  plus no paper about the protein before the scored predictor's cutoff).
- `stratify_by` lists measure paths whose every value becomes a stratum.
  The default (`knowledge.DEFAULT_STRATIFY_BY`) covers difficulty, the legacy
  label, the best and the IBA prediction relation, the homolog level, the
  reference against baseline and cutoff, the two text measures and exposure.

The check report counts targets per stratum ("Prior-knowledge strata"). The
score report adds `stratum_scores`: verdict counts on targets, NOT targets and
shuffled targets per stratum value, condition and predictor, and the Markdown
shows the positive-target rows with a yes rate.

### Exposure probes

Run an identity probe outside the package, for example `peptalk annotate
<fasta> --task function --context blind --shuffle-control -m <model>`, then
convert it and remeasure:

```bash
just benchmark-import benchmarks/<id>/<id>.yaml runs/function.jsonl --from peptalk-function \
    -o benchmarks/<id>/probes/identity-peptalk-<model>.jsonl [--id-map key.yaml]
just benchmark-measure benchmarks/<id>/<id>.yaml    # reads benchmarks/<id>/probes/*.jsonl and *.yaml
```

`--id-map` maps opaque probe sequence ids to item ids (a top-level `probes`
mapping), for probes that hid the FASTA ids. Commit the converted probe files
under `probes/`; `just validate-benchmarks` checks them as `ProbeSet`.

## Agentic parts

- **Agent evaluation** (`<id>-agent-evaluation.yaml`, class `AgentEvaluation`):
  an agent reads the finished benchmark and its check report and records
  ambiguous, wrong, trivial or leaked targets and imbalance. Each finding
  should name a deterministic check that would confirm it. These are an
  agent's judgements, not expert review. Say who the evaluator is and whether
  it is independent of the builder.
- **Review-derived build**: see Modes.

## Things the example taught

- **GAF dates are not creation dates.** GO re-stamps the date column. An IPI
  from a 2021 paper carries 20260725 in the 2026-08-05 release. Novelty is
  decided by absence from the baseline release, never by date. `date_window`
  is informational.
- **Evidence codes churn between releases.** Between 2025-06-01 and 2026-08-05
  the human GAF lost about 15,000 IDA rows and gained about 15,000 EXP rows.
  Novelty is therefore keyed on term and qualifier, not evidence code.
- **New to GO is not new knowledge.** In the example window, 10,771 rows on
  4,420 human proteins passed the novelty test (after the high-throughput
  filter). Only 393 rows on 182 proteins rest wholly on papers published since
  2025-06-01, and 10 rows on 6 proteins on papers since 2026-06-01.
- **GO moved its per-species files** to `annotations/gaf/<CODE>-uniprot.gaf.gz`
  in 2026. The loader tries both layouts.
- **Feature labels from UniProt queries are not literature checks.** In draws
  of the example, SMARCA1 matched a pseudoenzyme query only through isoform-2
  text, KLK11 (an active protease) only through the names of its cleavage
  chains ("inactive chain 1"), and WHR1 (formerly STK19) only through an
  AltName. All are recorded with `literature_checked: false`. `feature_label`
  reads only the protein's own names and flags the first two. This is the
  lesson of fs2f's `NAMED_INACTIVE_LABELS.md`.

## Related practice

- **CAFA** (Critical Assessment of Functional Annotation). Prediction is
  followed by a waiting period, and new experimental annotations become the
  targets. Proteins are split into no-knowledge and limited-knowledge targets,
  and in CAFA3 partial knowledge. A target is excluded when a descendant was
  already known. `evaluation/cafa.py` holds the repository's PAN-GO-style
  scorer, and the benchmark reuses its excluded-term defaults.
- **fable-sequence-to-function.** Its test sets are committed exactly as drawn,
  because the build scripts query live services. It has a decoy control
  (substitutions at non-catalytic positions) and shuffled-sequence controls. It
  stratifies by prior homology (no close earlier PDB match). Its "inactive"
  labels were checked against the full text, and two of three checked were
  contradicted. The benchmark follows each of these: it commits the drawn
  benchmark with source checksums, draws decoy terms and supports shuffled
  controls, grades difficulty by prior and homolog knowledge, and does not treat
  UniProt-name labels as literature.
- **"A Society of AI Scientists"** (alphaXiv `2611.society-ai-scientists`, 21 Nov
  2026; only the abstract page loaded, the PDF viewer rendered no text). It is
  an observational study of 936 agents publishing to a shared preprint server,
  not a benchmark paper, so its relevance is low. Three points carry over.
  Text-only agent referees barely separated flawed from corrected papers (11/16
  vs 10/16). Objections run against the uploaded data overturned conclusions
  far more often. LLM ratings are not expert review. The agent evaluation here
  therefore asks each finding to name a deterministic check, and the benchmark,
  its sources and its check report are released together.

## Limits

- The homolog measure reads reviewed UniProt members only, in the species
  read (11 by default, 9 in releases before the 2026 layout), with today's
  PANTHER assignments. Unreviewed homologs and other species are not checked.
  Before it read other species, the check covered 3 of the example's 51
  targets; it now covers 44, and 7 targets changed grade (4 HARD to EASY on
  a yeast or fission yeast subfamily homolog, 3 HARD to MEDIUM on a family
  homolog).
- Papers about a protein are NCBI's gene2pubmed links today, dated by PubMed
  record date. A paper about the protein that NCBI does not link is missed.
- The baseline-era text measure needs UniSave and is computed only for labels
  in today's comments, assuming that text, once added, stays. A label that was
  in the comments at baseline and has since been removed is missed. DR GO
  lines are read from the current entry only.
- E2 (subfamily homolog) needs a PANTHER subfamily on the protein's UniProt
  entry. A protein that UniProt assigns only to a family can reach M3 at most.
- Exposure is per predictor name. A probe run through peptalk records
  `peptalk:<model>`, so it does not stratify another predictor that wraps the
  same model (cafa3-mfo-nk's `rawsci:*` predictors). That is deliberate: recall
  depends on the prompt and harness as well as the model. Probe the predictor
  as it is run to stratify its scores by exposure.
- Identity recall matches the answer against today's UniProt name and gene
  symbol. "Fructokinase" for "Probable fructokinase-5" is `FAMILY`, not
  `EXACT`, so `EXACT` undercounts.
- Decoy aspects cycle through the item's sorted target aspects, so an item
  whose targets are mostly one aspect draws its decoys from that aspect.
- PANTHER subfamilies, UniProt entries, sequences and feature queries come from
  current UniProt (release recorded), not from the baseline date.
- A decoy is a term the protein is not annotated to, not one it is known to
  lack, so a yes on a decoy is not necessarily wrong.
- `min_reference_date` and `reference_recency` use the PubMed publication date,
  the earlier of `sortpubdate` and `epubdate`: `sortpubdate` follows the issue
  date, which for an article online ahead of print can be months later. A
  preprint, accepted manuscript or author copy may have been readable, and in a
  model's training data, a year earlier. A preprint-date lookup would tighten
  both.
- The shuffled-sequence control tallies positive targets. Imported predictions
  retain shuffled decoy and shuffled NOT-target answers for separate analyses.
- Decoys are scored only where a predictor is asked about them. A review is
  never asked about decoys, so the reviews importer writes no predictions for
  them; they count as missing, and the agent-review decoy rate is not
  comparable with predictors that answer every claim. Compare conditions on
  targets, and on decoys only among predictors that were asked.
- Review verdicts count ACCEPT, KEEP_AS_NON_CORE, NEW, TOO_GENERAL and MODIFY
  rows (including MODIFY's replacement terms) and every core-function term
  slot as assertions. REMOVE and MARK_AS_OVER_ANNOTATED count as "no".
- Existing ai-gene-review reviews were written with current GOA in view. Importing
  them with `benchmark import benchmarks/<id>/<id>.yaml genes --from reviews` measures agreement, not an AGENT_REVIEW run.
  A real run seeds each review with `run-inputs/baseline-goa/<ACC>-goa.tsv` and
  keeps the agent away from post-cutoff sources.
