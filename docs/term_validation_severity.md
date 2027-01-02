# Term-validation severity

Ontology term ids and labels in reviews are checked by
[linkml-term-validator](https://github.com/linkml/linkml-term-validator) (LTV).
This page records which of its findings block validation and which are only
shown, and why. The policy is **declared** in `conf/oak_config.yaml` and
**applied** in one place, `src/ai_gene_review/validation/term_severity.py`, which
every gating caller uses. A finding therefore gets the same verdict whichever
recipe reaches it, and no path is more permissive than another (#8825).

## The policy

| LTV reports | Example | Verdict |
|---|---|---|
| `ERROR` (any) | id not in the ontology; term outside its dynamic enum (wrong GO branch); cache miss on an `--offline` run | **blocks** |
| label mismatch (`binding_label_mismatch`) | a GO label that is not GO's name for the id; `taxon: {id: NCBITaxon:3055, label: CHLRE}` | **blocks** |
| label mismatch on a GO id whose label is known to be current | the review writes GO's new name, the committed label cache still holds the old one | advisory: **release lag** |
| label field that is not a string (`binding_label_invalid`) | `label: 42` | **blocks** |
| any other `WARN` | none today | advisory (LTV's own severity) |
| nothing it can account for | nonzero exit with no finding, a `Traceback`, or a header announcing more findings than were recognised | **blocks** (fail closed) |

The declaration, in LTV's own keys so that later LTV releases enforce it
themselves:

```yaml
severity_overrides:
  binding_label_mismatch: ERROR
  binding_label_invalid: ERROR
label_lag_prefixes:
  - GO
```

A label is **known to be current** when `term_label_aliases` in the same file
lists it for that id (reviewed labels newer than the ontology build), or when it is
the label the **newest** GOA fetch carries for that id among the corpus's
`genes/**/*-goa.tsv` files. GOA files are fetched at different times, so after GO
renames a term the corpus holds both names; only the newest counts, so a rename is
excused forwards and never backwards, and a stale name blocks. A file is dated by
its newest row, since GOA re-dates its electronic rows every release. A label GOA
marks `obsolete` does not count. Labels are compared the way LTV compares them
(case and punctuation ignored).

An ontology-service outage is not a finding. `scripts/term_validate.sh` turns it
into exit 97 (skipped, a warning) or, on the weekly and manual full pass where
`TERM_VALIDATION_STRICT` is set, exit 96 (blocks); see
[issue #5731](https://github.com/ai4curation/ai-gene-review/issues/5731).

## Why

**A wrong label blocks, on every path.** Before #8825, `validate-families` blocked
on any label mismatch while the gene path treated a GO label mismatch as advisory,
so a wrong GO label in `core_functions` passed. Now both block on it.

**Release lag does not.** LTV compares a label with the committed label cache
(`cache/go/terms.csv`) before it consults the `sqlite:obo:go` build, so when GO
renames a term the cache keeps the old name until someone refreshes it. When GO
renamed `GO:0042162` from "telomeric DNA binding" to "telomeric repeat DNA
binding", reviews that used the current name started failing in family reviews,
and curators wrote the retired name to get past the check. A label that GOA
already carries, or that a curator has reviewed into `term_label_aliases`, is
not wrong; the cache is stale. It warns, and the warning says so.

**Write GO's current primary label.** If a label you took from QuickGO warns as
release lag, nothing needs editing in the review: refresh the cache row
(`just refresh-ontology-cache`). If it blocks and you are sure it is GO's current
name, GOA has not caught up either: add it to `term_label_aliases` with the date
you checked it. A synonym is not the primary label and blocks.

**Why the lag test reads GOA files.** LTV 0.4.5 compares only against the one
label it resolves. Each corpus GOA file is a separate fetch of GO's published
labels, so together they say which name GO currently uses for an id. The scan
reads all of them (about 17,000 files): about 7 s with a warm disk cache and over a
minute cold on the machine it was measured on. It runs only when a GO label
mismatches and is memoised per process, but each parallel worker that meets one
pays it once. A file fetched recently but holding no recent rows looks older than
it is; that can only drop a current label (the mismatch then blocks until a
`term_label_aliases` entry excuses it), never excuse a stale one. Until LTV can
tell a stale label from a wrong one itself
([linkml/linkml-term-validator#90](https://github.com/linkml/linkml-term-validator/issues/90)),
this is the project's approximation.

## Where it applies

| Caller | Uses this policy |
|---|---|
| `ai-gene-review validate --terms` (`just validate`, `just validate-changed`) | yes; it calls `scripts/term_validate.sh` directly and judges the output once |
| `just validate-all` | yes |
| `just validate-prediction-terms` (`validate-predictions`, `validate-predictions-all`) | yes |
| `just validate-families` | yes |
| `just test-examples` | the valid half (`tests/data/valid/`): yes, it is a gate like the others. The invalid half (`tests/data/invalid/`): no, it asks whether LTV *detects* each defect, so any finding counts |
| `just validate-terms`, `just validate-terms-all` | no: deliberately strict, any warning fails (`scripts/run_term_validator.sh`) |
| the `*2go` mapping recipes in `justfile` | no: manual QA, not run by CI |

`tests/test_term_severity.py` fails if a recipe calls `scripts/term_validate.sh`
without judging the output through `term_severity`. It also runs real LTV on a
gene and a family fixture and checks that the two paths block the same wrong
label and excuse the same release lag.

From bash, give the module the wrapper's output and exit status:

```bash
out="$(scripts/term_validate.sh validate-data FILES... 2>&1)"; rc=$?
printf '%s\n' "$out"
printf '%s\n' "$out" | uv run python -m ai_gene_review.validation.term_severity \
    --returncode "$rc" --what "family term validation" || rc=1
```

## Upstream, and what replaces this

The module reads LTV's console output because LTV 0.4.5, the latest release,
offers nothing else: it prints each finding's own severity (`❌ ERROR:` or
`⚠️  WARN:`) but exits 1 for warnings and errors alike. LTV's `main` branch
already has what #8825 asked for
([linkml/linkml-term-validator#87](https://github.com/linkml/linkml-term-validator/pull/87)):
findings as JSON (`validate-data --report-file`), `--fail-on error`, a distinct
`--outage-exit-code`, and `severity_overrides` / `severity_overrides_by_prefix`
read from `oak_config.yaml`. It also makes label mismatches errors by default
(#68). None of it is released yet
([#91](https://github.com/linkml/linkml-term-validator/issues/91)).

Once a release carries it: pin it, read findings from `--report-file` instead of
the console, pass `--outage-exit-code` so `scripts/term_validate.sh` no longer
matches banner text, and let LTV apply `severity_overrides` itself. The lag rule
stays here until
[#90](https://github.com/linkml/linkml-term-validator/issues/90) lets LTV report
a known-current label as its own check.
