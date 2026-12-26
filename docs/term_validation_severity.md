# Term-validation severity

Ontology term ids and labels in reviews are checked by
[linkml-term-validator](https://github.com/linkml/linkml-term-validator) (LTV).
This page records which of its findings block validation and which are only
shown, and why. The policy is implemented once, in
`src/ai_gene_review/validation/term_severity.py`, and every gating caller uses it,
so a finding gets the same verdict whichever recipe reaches it.

## The policy

| LTV reports | Example | Verdict |
|---|---|---|
| `ERROR` (any) | id not in the ontology; term outside its dynamic enum (wrong GO branch); cache miss on an `--offline` run | **blocks** |
| `WARN` label mismatch on an `NCBITaxon:` id | `taxon: {id: NCBITaxon:3055, label: CHLRE}` | **blocks** |
| `WARN` label mismatch on any other prefix | a GO label that differs from the ontology build LTV reads | advisory |
| any other `WARN` | a label field that is not a string; the ontology-service-skipped notice | advisory |
| nothing it can account for | nonzero exit with no finding, a `Traceback`, or a header announcing more findings than were recognised | **blocks** (fail closed) |

An ontology-service outage is not a finding. `scripts/term_validate.sh` turns it
into exit 97 (skipped, a `::warning::`) or, on the weekly and manual full pass
where `TERM_VALIDATION_STRICT` is set, exit 96 (blocks); see
[issue #5731](https://github.com/ai4curation/ai-gene-review/issues/5731).

## Why

**GO label drift is advisory.** A GO label legitimately differs between the
release a curator read (QuickGO, OLS), the `sqlite:obo:go` build and committed
label cache LTV checks against (`conf/oak_config.yaml`, `cache/go/terms.csv`),
and the label GOA carries. The lag runs both ways. When GO renamed
`GO:0042162` from "telomeric DNA binding" to "telomeric repeat DNA binding",
reviews that used the current name started warning, and they were right.
Write the **current** GO label; a drift warning against an older build is
expected and does not need a workaround.

**NCBITaxon label mismatches block.** Taxon names have no comparable lag, and
the common mistake (a UniProt species code such as `CHLRE` written as the label)
is a data error.

**The cost of this choice.** LTV cannot yet tell "the label differs from the
ontology build" from "the label is wrong", so a genuinely wrong GO label is also
only a warning. For gene reviews, the labels of `existing_annotations` are
checked against GOA by the best-practices rules; author-written GO labels
elsewhere (`core_functions`, family-review `asserted_term` and `assessed_term`)
rely on someone reading the warning.

## Where it applies

| Caller | Uses this policy |
|---|---|
| `ai-gene-review validate --terms` (`just validate`, `just validate-changed`) | yes |
| `just validate-all` | yes |
| `just validate-prediction-terms` (`validate-predictions`, `validate-predictions-all`) | yes |
| `just validate-families` | yes; until #8825 it blocked on any nonzero LTV exit, which made GO label drift fatal for family reviews only |
| `just validate-terms`, `just validate-terms-all` | no: deliberately strict, any warning fails (`scripts/run_term_validator.sh`) |
| `just test-examples` | the valid half (`tests/data/valid/`): yes, it is a gate like the others, and until #8825 it blocked on any nonzero LTV exit. The invalid half (`tests/data/invalid/`): no, it asks whether LTV *detects* each defect, so any finding counts |
| the `*2go` mapping recipes in `justfile` | no: manual QA, not run by CI |

`tests/test_term_severity.py` fails if a recipe calls `scripts/term_validate.sh`
without judging the output through `term_severity`, other than the exemptions
above, and runs real LTV on a gene and a family fixture to check that the two
paths reach the same verdict on the same GO label drift.

From bash, give the module the wrapper's output and exit status:

```bash
out="$(scripts/term_validate.sh validate-data FILES... 2>&1)"; rc=$?
printf '%s\n' "$out"
printf '%s\n' "$out" | uv run python -m ai_gene_review.validation.term_severity \
    --returncode "$rc" --what "family term validation" || rc=1
```

## What should replace this

The module reads LTV's console output because LTV 0.4.x offers nothing else: it
prints each finding's own severity (`❌ ERROR:` or `⚠️  WARN:`) but exits 1 for
warnings and errors alike. Issue #8825 lists what LTV would need for this module
to go away: findings as data with a severity field, an exit status that is
nonzero only for errors, severity configurable per check (so the GO/NCBITaxon
split can be declared in `conf/`), and a service-outage status that does not
collide with the usage-error exit code 2. When those land, read the severities
from LTV and delete the line parsing here and in `scripts/term_validate.sh`.
