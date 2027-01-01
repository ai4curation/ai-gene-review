# Gene review checklists (pilot)

A gene review PR can carry a filled checklist for each gene review it changes. Checklists are
checked with [linkml-checklist-validator](https://github.com/linkml/linkml-checklist-validator)
(`lcv`; install the PyPI release with `uv tool install 'linkml-checklist-validator>=0.1.0,<0.2'`) against the schema `rubrics/gene_review.yaml`. Each checklist is named by the session id
of that PR's history record, mirroring the history layout but outside `history/` (whose YAML files
are all validated as history records):
`rubrics/checklists/genes/<org>/<GENE>/<session-id>.checklist.yaml`. Create it with
`lcv skeleton rubrics/gene_review.yaml genes/<org>/<GENE>/<GENE>-ai-review.yaml -o <path>`, fill
it in, and run `lcv check rubrics/gene_review.yaml <checklist> <review>`, which must pass before
the PR is opened. Annotation keys include WITH/FROM, so a `just fetch-gene` refresh can turn a
filled entry into `missing:` plus `unexpected:`; regenerate after any refetch. `lcv check` does not
verify that evidence excerpts are verbatim; `just validate-quotes` does, for every checklist, against
the current source. So a PR that changes a review or notes file must also fix the checklists that quote
the changed text: quote the current wording, or, when the review no longer proposes the term or records
the defect a check is about, set that check to `not_applicable` and say so in its `reason`. Do not
quote code under `src/`: a refactor would then break the checklist. The checklist asks for evidence on each judged annotation decision, on the
references examined, on the curated UniProt and GOA lines, on validation and on the history
record's model. The
`.claude/skills/fill-gene-review-checklist` skill describes how to fill it, and
`rubrics/examples/` holds a filled example. `lcv` is a warn-only pilot: no CI job runs it yet, and a PR
without a checklist is not rejected. The quotes of a checklist that is present are checked, and one that
does not match fails CI.
