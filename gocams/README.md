# GO-CAM cache

This directory caches the **production** GO-CAM (Gene Ontology Causal Activity
Model) set — the ~2,000 reviewed, published causal activity models — alongside
the gene/`reactome`/`publications` caches.

## Layout

```
gocams/
  <model_id>/
    <model_id>-src.yaml      # canonical fetched model (DO NOT EDIT)
    <model_id>-review.yaml   # (optional) reviewer assessment (GoCamReview)
    <model_id>-notes.md      # (optional) reviewer notes
  index.tsv                  # gene_product -> GO-CAM activity (annoton) index
  manifest.tsv               # per-model version (date, SHA-256) and current/withdrawn status
  BEST_PRACTICE.md           # rubric for reading/reviewing GO-CAM activities
  README.md
```

`<model_id>` is the bare local model id (e.g. `568b0f9600000284`); the full
`gomodel:` id is preserved inside the file. The per-model folder leaves room for
reviewer-authored companion files, mirroring the gene-review convention.

## What `-src.yaml` is

Each model is fetched as low-level Minerva JSON from
`https://live-go-cam.geneontology.io/product/json/low-level/<id>.json` and
translated by [`gocam-py`](https://github.com/geneontology/gocam-py) into the
activity-centric representation: a list of **activities** ("annotons"), each
coupling an `enabled_by` gene product to a `molecular_function`, and optionally a
`part_of` biological process, an `occurs_in` cellular component, and
`causal_associations` to downstream activities.

This is the canonical fetched artifact and should **not** be hand-edited.

## Provenance

- Production model list: `https://go-public.s3.amazonaws.com/files/gocam-models.json`
  (GO's published production GO-CAM set; new models enter the cache from here)
- Per-model JSON: `https://live-go-cam.geneontology.io/product/json/low-level/<id>.json`
  (regenerated daily from Noctua; it decides content and live state)

GO republishes the production list much less often than the per-model JSON
(the list in use on 2026-12-19 was last modified 2026-05-28), so a model made
production after the list was published is not picked up from it until GO
republishes it; such a model can be added with `just fetch-gocam`. Once cached,
a model is refreshed whether or not it is on the list.

## Refreshing

```bash
just cache-gocams            # refresh everything, rebuild index.tsv, report stale reviews
just fetch-gocam gomodel:568b0f9600000284   # add one model (the next refresh records it)
just gocam-index             # rebuild index.tsv only
```

`just cache-gocams` is the one command for a refresh. It re-fetches every model
in the production list and every model already cached, rewrites a `-src.yaml`
only when its content changed, and writes `manifest.tsv`. It needs the network,
so it is run by hand, never in CI.

A cached model is **withdrawn** only on a live signal: upstream returns 404 for
it on two requests, or its live state is no longer `production`. Absence from
the production list is not a withdrawal. Any other failure (a 403, a timeout,
a server error) leaves that model exactly as cached, and the command exits
non-zero after listing the failures.

A withdrawn model keeps its last snapshot, marked `withdrawn` in `manifest.tsv`
with the date and reason, when anything in the repository references it: a
file in its `gocams/<id>/` folder besides the `-src.yaml` (a review, notes), or
any mention of its id outside the cache data and generated output (`pages/`,
`app/`, `reports/`): a module or gene-review `gocam_associations` pin, a quote of
the snapshot, a notes file. Otherwise its `-src.yaml` is deleted and the
manifest keeps a `removed` row with the digest of the last snapshot. If a run
would remove more than 25 models (`--max-removals`), it stops before writing
anything. Withdrawn models are left out of `index.tsv`. Review files are never
deleted.

## Stale reviews

A GO-CAM review pins the version it assessed:

```yaml
model: gomodel:568b0f9600000284
reviewed_version:
  date_modified: '2026-06-08'
  content_sha256: 95d58164...   # SHA-256 of the -src.yaml content the reviewer read
```

`just seed-gocam-review` writes the pin; `just pin-gocam-reviews` adds it to
reviews that lack one. Freshness is computed, never stored, by comparing the
pin with `manifest.tsv` (`just gocam-review-status`):

| freshness | meaning | what to do |
|-----------|---------|------------|
| `CURRENT` | the cached model is the version reviewed | nothing |
| `OUTDATED` | the model changed upstream after the review | re-review when convenient |
| `WITHDRAWN` | the model was deleted, dropped or demoted | keep the review for the record |
| `UNPINNED` | the review has no `reviewed_version` | `just pin-gocam-reviews` |

These are warnings: `just validate-gocam-review` reports them and never fails
on them, and rendered review pages show a badge. An outdated review is not
rewritten by the refresh. The version it read stays recoverable from Git by its
hash (`git log -- gocams/<id>/<id>-src.yaml`). To record a re-review, edit the
review against the current `-src.yaml`, then re-pin it with
`just pin-gocam-reviews <id> --repin` and add a `history/gocams/<id>/` record
(`just new-history --kind gocam`). The previous review stays in Git history and
its history record.

## `index.tsv`

One row per activity (annoton) across all cached models, with columns:

`gene_product`, `gene_label`, `model_id`, `model_title`, `taxon`,
`activity_id`, `molecular_function`, `mf_label`, `biological_process`,
`bp_label`, `cellular_component`, `cc_label`.

`gene_product` is the join key used to relate GO-CAM annotons back to gene
reviews (`genes/**/*-ai-review.yaml`) and to module documents (`modules/`).

## Reviewing a model

Each model folder leaves room for a reviewer assessment validated against the
`GoCamReview` schema class. Seed a stub (one entry per cached activity) and
validate it:

```bash
just seed-gocam-review 568b0f9600000284
just validate-gocam-review gocams/568b0f9600000284/568b0f9600000284-review.yaml
```

The stub pre-fills each activity's gene product / MF / BP / CC with `PENDING`
assessments. The rubric behind the schema's enums (verdicts, QC flags, and
consistency-with-gene-review categories) is the **`gocam-curation` skill**
(`.claude/skills/gocam-curation/`); `BEST_PRACTICE.md` is a short pointer to it.

## Referencing GO-CAMs from modules

Module documents (`modules/`) curate more general, often non-grounded biological
modules. A module node or annoton can be grounded in one or more production
GO-CAMs via the `gocam_associations` slot (`GoCamAssociation`: `model` +
optional `activity`). See `modules/README.md`.
