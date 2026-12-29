# Defense-family prediction export

Anti-phage defense predictors report broad family calls — `CRISPR-Cas`, `CBASS`,
`Thoeris`, `restriction-modification`, `abortive infection` — and a family label
alone is not a safe basis for a precise GO annotation. The `defense_go` package
is the translation layer between those calls and review-ready GO suggestions;
this page covers the export step that turns resolved calls into
`PredictionReview` YAML. The project page is
[`projects/PROKARYOTIC_IMMUNITY_TERM_PREDICTION.md`](https://github.com/ai4curation/ai-gene-review/blob/main/projects/PROKARYOTIC_IMMUNITY_TERM_PREDICTION.md).

The pipeline is three separable layers:

1. a predictor emits normalized family calls, with optional confidence;
2. `ai_gene_review.defense_go.wrap_prediction(...)` resolves each call to a
   stable `DEFENSE_FAMILY:*` id, its aliases and its GO mapping policy;
3. `build_prediction_review(...)` turns the resolved calls into a document a
   curator can review, and `write_prediction_review(...)` writes it.

## What the export asserts, and what it does not

**Nothing in an exported document is a curated judgement.** Every emitted row is
`UNC` with `confidence_score: 1`: a family-level call places a protein in a
defense system, but it does not show that this gene product does the work of the
term. The document's `status` is `INITIALIZED` for the same reason. A curator
assessing a row against gene-level evidence is what turns it into `COR`, `CNN`,
`PLI` or `NPI`.

Three things are therefore deliberate:

- **No `supported_by`.** The export has no evidence to cite yet. The registry
  rationale and the family review notes go in the row `summary`, which is where
  a reader can see they are policy rather than evidence.
- **Families with no automatic mapping are named, not dropped.** `CBASS`,
  `Thoeris` and `abortive infection` resolve cleanly but map to no term, so they
  appear in the document `description` together with their review notes.
  A mapping whose `policy` is `review_only` is listed there too, rather than
  emitted as a prediction row.
- **An unregistered family is an error.** `build_prediction_review` propagates
  the `KeyError` from `registry.resolve`, so a predictor emitting a family the
  registry does not know fails loudly; expanding the registry is the fix.

## Registry mapping policy

Each GO mapping in `src/ai_gene_review/defense_go/registry.yaml` declares what an
accepted suggestion would look like:

```yaml
go_terms:
  - term:
      id: GO:0099048
      label: CRISPR-cas system
      ontology: GO
    term_type: GO_BP        # aspect of the exported PredictedAnnotation row
    relation: involved_in
    policy: automatic       # or review_only
    evidence_code: IEA      # code an accepted suggestion would carry
    rationale: >
      A family-level CRISPR-Cas call supports review of the CRISPR-cas
      system biological-process term.
```

`term_type` is required and is checked against `PredictedTermTypeEnum`;
`evidence_code` is checked against the GO evidence-code enum and is **required
for an `automatic` mapping**, because an automatic mapping has to say which code
it would be asserted under. Loading fails on a missing or unknown value rather
than guessing one.

## Running the export

```bash
uv run ai-gene-review export-defense-prediction-review Q46896 ygbT \
  --taxon-id NCBITaxon:83333 --taxon-label "Escherichia coli K-12" \
  --locus-tag b2755 \
  --family 'CRISPR-Cas=0.94' --family Thoeris \
  --source-method prokaryotic-immunity-predictor \
  --output genes/ECOLI/ygbT/ygbT-defense-family-predictions-review.yaml
```

`--family` is repeatable and takes a family id, label or alias, optionally with
the predictor's confidence after `=`. Without `--output` the YAML goes to
stdout. There is deliberately no `just` recipe: `just` does not preserve quoting
through `*ARGS`, and the NCBITaxon label almost always contains a space.

Provenance is recorded on the document: `source_documents` starts with the
registry that made the calls reviewable, followed by any `--source-document`
paths (the raw predictor output, for instance), and `--source-version` and
`--source-reference-id` land on every row. The predictor confidence is reported
in each row's `summary`, as `confidence not stated` when the call carries none.

The same thing from Python:

```python
from ai_gene_review.defense_go import (
    DefenseFamilyPrediction,
    DefensePredictionTarget,
    build_prediction_review,
)

document = build_prediction_review(
    DefensePredictionTarget(
        id="Q46896",
        gene_symbol="ygbT",
        taxon_id="NCBITaxon:83333",
        taxon_label="Escherichia coli K-12",
    ),
    [DefenseFamilyPrediction(family="CRISPR/Cas", confidence=0.94, source="plm-classifier")],
)
```

The taxon is supplied by the caller rather than looked up, because
`PredictionReview.taxon` is term-validated: the label has to be the verbatim
NCBITaxon label for the id.

## Reviewing an exported document

An exported file is a starting point for
[`review-function-prediction`](https://github.com/ai4curation/ai-gene-review/blob/main/.claude/skills/review-function-prediction/SKILL.md),
not an output. Expect to replace the `UNC` assessment with a real one, add
`supported_by` from the literature or a bioinformatics analysis, and rewrite the
`summary`, which is machine-written policy prose. Validate the result as any
other prediction review:

```bash
uv run linkml-validate -s src/ai_gene_review/schema/gene_review.yaml \
  -C PredictionReview genes/ECOLI/ygbT/ygbT-defense-family-predictions-review.yaml
```
