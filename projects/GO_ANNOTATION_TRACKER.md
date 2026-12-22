---
title: GO Annotation Tracker Shadowing
maturity: IN_PROGRESS
tags: [EVALUATION]
autolink_gene_symbols: false
---

# GO Annotation Tracker Shadowing

**Bottom line:** GO curators raise and resolve about 500 annotation issues a
year on the go-annotation tracker. Each one is a small, real curation problem
with a curator-made answer. We mirror the tracker into `issues/go-annotation/`,
do our own work on the issues that are annotation work, and have a separate
rater compare our answer with the curators'. Prospective issues are the real
evaluation: our work is committed before the curators resolve them. The
retrospective backfill (issues created since 2024-11-10) is mostly a
confirmation study, and that is fine.

We never notify the curators. See [No upstream notifications](#no-upstream-notifications).

## Layout

`issues/<tracker>/` holds one folder per upstream issue. The layout allows other
trackers to be shadowed later.

| File | Owner | Content |
|---|---|---|
| `tracker.yaml` | curated | upstream repo, `backfill_since`, `prospective_since`, label → kind hints |
| `sync-state.yaml` | sync | cursor (newest upstream `updated_at` stored) |
| `<N>/source.yaml` | sync | current upstream state: title, state, labels, linked repos |
| `<N>/thread.jsonl` | sync | append-only opening post, comments and events; an edit adds a new version |
| `<N>/issue.yaml` | curated | `ShadowIssue`: study, triage, shadow work, upstream resolution, prior work |
| `<N>/shadow.md` | curated | the worker's free-text log (optional) |
| `<N>/self-rating.yaml` | curated | `SelfRating`: the worker's confidence, kept apart so the rater can read the record without it |
| `<N>/rating.yaml` | curated | `ShadowRating` from an independent rater (optional) |
| `<N>/report.md` | curated | the rater's write-up of the approach and how well it did; required beside `rating.yaml` |
| `<N>/rating-<label>.yaml`, `report-<label>.md` | curated | further ratings of the same work, for comparing raters; `rating.yaml` is the primary (most independent) one |

The sync creates `issue.yaml` once, as a stub, and never rewrites curated files.
The schema is `src/ai_gene_review/schema/shadow_issue.yaml`.

## Workflow

1. **Sync.** The `shadow-issues-sync` workflow runs daily and opens or refreshes
   one PR with new stubs and thread updates. Locally: `just sync-shadow-issues`.
   It only sends GET requests.
2. **Triage.** For each `untriaged` issue, decide whether it is annotation work
   and set `triage.kind`, `in_scope` and `rationale`, reading only the
   opening post. For prospective issues the sync adds a `suggested_kind` from
   the labels, as a hint. Retrospective stubs get none, and
   `show --opening-only` prints no labels: a backfilled issue's labels were set
   while it was resolved and can give the disposition away.
3. **Shadow work.** For each issue in `needs_shadow`, do the work here as
   for any other task: gene reviews, family reviews, curated rules, proposed
   terms. Record `shadow.diagnosis` with quote-checked `supported_by`,
   `proposed_actions` (subject, term, replacement; `FLAG_FOR_CHECK` for a
   suspicion not established), `work_products`, `worker_run` and
   `saw_prior_work` in `issue.yaml`, and the worker's confidence in
   `self-rating.yaml`. Unfinished work is `IN_PROGRESS` and sits in the
   `in_progress` queue until a later run resumes it. Read the thread with
   `just show-shadow-issue N --as-of <time>` (or `--opening-only` for BLIND)
   and record that time as `thread_snapshot_at`. Before changing anything,
   record any existing review of an affected gene, family, rule or term as
   `prior_work` with `relation: COVERS_SUBJECT`.
4. **Rating.** Once upstream closes the issue, a different agent or person
   fills `resolution` and writes `rating.yaml`. The `shadow-issues-rater`
   workflow does this daily on a different model (`claude-sonnet-5`) from the
   worker (`claude-opus-5`). Each rating records `rater_model`, `rater_run` and
   `independence`. `self_rating_seen` records whether the rater saw
   `self-rating.yaml`, and when (it should be `NEVER`); the rater workflow
   removes every `self-rating.yaml` from its checkout before the rater starts.
   Many threads end in "fixed, thanks", so
   the rater should check the released artifacts (GOA, interpro2go, ARBA and
   PAINT releases, linked ontology PRs) rather than rely on the thread alone.
   Each downstream check (`GOA_DIFF`, `MAPPING_RELEASE`) records when it was
   made (`checked_at`) and the release it saw (`source_release`,
   `source_release_date`); validation fails without them. A fix made after
   every release checked cannot be visible, so if upstream has acted but the
   change is not yet released, score `downstream: PENDING_RELEASE` (a value
   only that dimension takes). Such issues wait in the `pending_release`
   queue, and after the next release the rater records the new downstream
   score as an adjudication. For PAINT issues, `ai-gene-review shadow-issues
   paint-diff OLD NEW` compares the node annotations (IBD, IRD, IKR) of two
   `<FAMILY>-paint.tsv` slices, which shows the curator's change directly
   rather than through propagated IBAs.
5. **Report.** At the end, the rater writes `report.md` beside `rating.yaml`,
   describing the approach taken and how well it did. It is the committed,
   diffable record, and validation fails without it. In an interactive
   session the rater may also publish it as a Claude artifact and record the
   link as `report_url`, an optional mirror. The procedure for steps 4 and 5
   is the `shadow-issue-rater` skill (`.claude/skills/shadow-issue-rater/`).

A disputed score is not edited. The dispute is recorded as an `adjudications`
entry on the rating (dimension, rater's value, adjudicated value, by whom,
why), and `just shadow-ratings` shows it as `rater → adjudicated*`. An
adjudication that upholds the rater's value shows as `rater*`.

`just outstanding-shadow-issues` lists the six queues (`untriaged`,
`in_progress`, `needs_shadow`, `needs_rating`, `pending_release`,
`needs_second_rating`), prospective issues and newest issues first.
`just shadow-ratings` prints the table of all ratings, generated from the
`rating.yaml` files. An issue rated once waits in `needs_second_rating`; the
rater workflow takes it when the other queues are empty and writes
`rating-second.yaml` without reading the first rating.
`ai-gene-review shadow-issues agreement` reports raw inter-rater agreement per
dimension over the issues rated more than once, on the scores as the raters
wrote them. Raw agreement overstates reliability, because most scores are
`AGREE` or `NONE`; once the sample is large enough, report Cohen's kappa (two
raters) or Fleiss' kappa (more) alongside it.

Throughput is one shadowed issue a day and one rating a day. Only issues that
have been shadowed can be rated, so the 837 closed backfilled issues are rated
as the worker reaches them, not all at once.

### Kinds of issue

| `IssueKindEnum` | Typical issue | Our work product |
|---|---|---|
| `PAINT_IBA` | an IBA from a PANTHER node is wrong for some members | family review, IBA rows in gene reviews |
| `TERM_WIDE_REVIEW` | review all annotations to a term before obsoletion | per-gene dispositions (as in [MEVALONATE_PATHWAY_OBSOLETION](MEVALONATE_PATHWAY_OBSOLETION.md)) |
| `MAPPING_RULE` | an InterPro2GO, ARBA, keyword or UniRule mapping misfires | `rules/curated` rule, rule review |
| `GENE_ANNOTATION` | specific annotations on a few gene products | gene review |
| `NEW_ANNOTATION_REQUEST` | annotate a complex or CC term | NEW rows |
| `OUT_OF_SCOPE` | pipeline, technical, guideline or process issue | triage only |

For term-wide reviews, the unit of comparison is the per-gene disposition,
with the issue as parent.

### Study and blinding

`study` is fixed at stub creation: `PROSPECTIVE` if the issue was created on or
after `prospective_since` (2026-11-10), otherwise `RETROSPECTIVE`.
`shadow.blinding` records what the worker saw: `BLIND` (opening post only),
`PARTIAL` (the thread up to `thread_snapshot_at`) or `UNBLINDED`. For
prospective work, git commit times show that our work came before the upstream
resolution.

Retrospective issues are often only partly blind: the repo's GOA files and the
ontology already reflect the fix, the model may have seen the thread in
training, and the repo may already hold work on the issue. `prior_work` records
two kinds: `NAMES_ISSUE`, a commit message names the issue (75 issues in the
backfill, found from git history; the natural first confirmation batch), and
`COVERS_SUBJECT`, an existing review of an affected gene or family made for
another reason. Only the first unblinds the thread, but both make the shadow
work less independent, and the rater should say so.

Agent worktrees can start from an older commit than the coordinator's branch.
A worker whose checkout has no `issues/go-annotation/tracker.yaml` must stop
rather than work without the mirror.

## No upstream notifications

GitHub turns an issue URL, the `org/repo#N` shorthand and an at-mention, written
in a commit message, PR title or body, issue or comment, into a cross-reference
or notification on the curators' side. Before this project, PRs made from the
go-annotation scanner prompts did exactly that (for example on go-annotation
6591, 6632 and 6414). The rules:

- Name an upstream issue as `issues/go-annotation/N` or "go-annotation N",
  never as a URL or `geneontology/<repo>#N` (any geneontology repo).
- Never at-mention anyone except cmungall.
- Text inside committed files creates no cross-reference, so mirrored threads
  keep their URLs and handles. Never paste mirrored text into a PR body.

Enforcement, all built on `src/ai_gene_review/shadow_issues/guard.py`:

- a Claude Code `PreToolUse` Bash hook (`.claude/hooks/upstream_notification_hook.py`)
  blocks `git commit`, `gh pr|issue ...` and `gh api -f/-F` commands whose text
  or body file contains a hazard;
- a `commit-msg` pre-commit hook (`pre-commit install --hook-type commit-msg`);
- the `upstream-notification-guard` workflow checks PR titles, bodies and commit
  messages on every PR event. It cannot undo a cross-reference GitHub has already
  made, but it stops the squash commit from repeating it on main. An hourly sweep
  in the same workflow checks issue comments, PR review comments and reviews from
  the last 75 minutes and fails with a link to each leak (reviews are checked on
  submission only). Mentions of `cmungall` and of our own GitHub Apps
  (`ai4c-agent`, `ai4c-reviewer`) are allowed;
- `just check-upstream-refs FILE` checks a body before you use it.

## Status

- 2026-11-10: tracker, schema, sync, guard and queues built. Backfilled 1,109
  issues (go-annotation 5516–6649, created 2024-11-10 onward): 837 closed, 272
  open, all `RETROSPECTIVE` and `UNTRIAGED`. Label hints: 397 PAINT_IBA, 311
  TERM_WIDE_REVIEW, 248 MAPPING_RULE, 27 GENE_ANNOTATION, 9
  NEW_ANNOTATION_REQUEST, 5 OUT_OF_SCOPE, 112 unlabeled.

- 2026-11-10: the `go-annotation-scanner` workflow, which read the upstream
  tracker directly and cross-referenced curators' issues from its PRs, is
  replaced by `shadow-issues-worker`. The worker reads only the mirror. Each
  run triages a batch, or shadows one issue under the blinding protocol above,
  and opens one PR. Priority: prospective untriaged, prospective needs_shadow,
  retrospective needs_shadow, then retrospective untriaged (25 per run, issues
  with `prior_work` and open issues first). It runs daily in the `medium` and
  `fast` cron profiles and weekly in `slow`.
- 2026-11-10: first experiment, go-annotation 6596 (a PAINT IBA of GDP-forming
  succinate-CoA ligase on yeast LSC1). A blind worker agreed with the curator
  and traced the error to the term's placement at the root of the
  alpha-subunit family PTHR11117, although the beta subunit sets nucleotide
  specificity; it proposed a NOT at the Fungi node and found that the
  issue's *S. pombe* precedent named the beta, not the alpha, subunit. An
  independent rater scored it CONCORDANT (actions PARTIAL, downstream
  PENDING_RELEASE, added value SOME, harm NONE). Confound: the LSC1 review
  already removed the row (COVERS_SUBJECT prior work). The run led to five
  protocol fixes: `self-rating.yaml` split out of `issue.yaml`,
  `PENDING_RELEASE`, `checked_at`, `COVERS_SUBJECT` prior work, and the
  worktree preflight. The rater's report is
  `issues/go-annotation/6596/report.md`; writing that report is now step 5 of
  the protocol.
- 2026-11-11: changes after PR review. Rating integrity: `self_rating_seen`
  (NEVER, BEFORE_SCORING, AFTER_SCORING) replaces a boolean that could
  contradict the summary; `rater_model`, `rater_run` and `independence`
  make separation from the worker a recorded fact; a rater workflow on a
  different model runs the `needs_rating` queue; and `report.md` is
  committed. 6596 is recorded honestly as `SAME_MODEL_SEPARATE_RUN`,
  self-rating seen `AFTER_SCORING`. Blinding: no label hints or labels for
  retrospective issues. Evidence: `supported_by` quotes in `issue.yaml` are
  now checked by `just validate-quotes`. Robustness: an `in_progress` queue,
  a sync that skips incomplete timeline items, a one-hour cursor overlap, CI
  validation of `issues/**`, and the notification hook extended to GitHub
  MCP tools and every `gh api` field form. The PTHR11117 verdict was made
  enforceable (a GO:0004776 term assessment with LSC1 and SPAC16E8.17c as
  member exceptions), and the SPAC16E8.17c row was set to REMOVE; both were
  later superseded at merge (see 2026-11-16). NAMES_ISSUE prior
  work is derived by `shadow-issues backfill-prior-work`, which drops bulk
  commits naming many issues.

- 2026-11-11: go-annotation 6596 re-rated on a different model
  (`claude-sonnet-5`, `DIFFERENT_MODEL`). The first rater's files and
  resolution were set aside before the run, and the new rater saw neither
  them nor the self-rating (`self_rating_seen: NEVER`). The Sonnet rating is
  now the primary `rating.yaml`; the first is kept as
  `rating-same-model.yaml`. The raters agree on triage, diagnosis, actions and
  harm, and disagree on three dimensions:

  | Dimension | Same model (Opus) | Different model (Sonnet) |
  |---|---|---|
  | Outcome | CONCORDANT | PARTIAL |
  | Downstream | PENDING_RELEASE | PARTIAL |
  | Added value | SOME | SUBSTANTIAL |

  Both raters found the same facts: the curator's fix was a primary NOT on
  P53598, and QuickGO still shows the pre-fix IBA on P53598 and on the
  *S. pombe* alpha subunit O13750. Neither checked release dates, and no
  release postdates the fix: GO 2026-08-05, PAINT 2026-08-28, fix 2026-10-02.
  So the downstream rows carry no information about the fix. The Sonnet
  rating reads the P53598 row as release lag but the identical O13750 row as
  "never fixed", and treats a Fungi-node NOT as absent where the thread is
  silent. Those inferences raised its added value and lowered its downstream
  score. Its resolution text in `issue.yaml` has been restored to what the
  evidence supports, and two adjudications on the rating record downstream
  PARTIAL → PENDING_RELEASE and added value SUBSTANTIAL → SOME, with reasons.
  Its other scores stand. A single issue cannot settle which rater is better
  calibrated, but it shows the rating depends on the rater, which argues for
  rating a sample of issues twice and reporting agreement, not one score.

- 2026-11-16: merged main into this work. Main had gained a fuller
  evolutionary review of succinyl-CoA synthetase after the 6596 shadow work
  (#6277, corrected after an audit in #6336), covering LSC1, LSC2, the human
  and *E. coli* subunits and both PANTHER families. The merge takes main's LSC1,
  PTHR11117 and SPAC16E8.17c files unchanged. Main reaches the worker's
  conclusions independently: REMOVE on the LSC1 GDP-forming IBA, NEEDS_PRUNING
  at PTN000122012, and member exceptions for LSC1 and SPAC16E8.17c. It differs
  in one call: the SPAC16E8.17c row stays MARK_AS_OVER_ANNOTATED, short of
  REMOVE, because the *S. pombe* enzyme has not been assayed. Main also refines
  the biology: the G-type beta gene was lost within fungi, not before them,
  and Gln at position 20 does not decide GTP use. The worker's and follow-up
  edits to those files are kept as `issues/go-annotation/6596/shadow-work.patch`
  and `review-followup.patch`, since a squash merge would otherwise lose them.
  In `issue.yaml` those work products carry `landed: false` and a
  `preserved_diff`, so a rater reads the patch rather than the current file.
  The history records for those edits are kept, and a later record for each
  target says the edit was superseded at the merge.

### 2026-11-17: release protocol and second ratings

- Resolution evidence gains `source_release` and `source_release_date`,
  required for downstream checks. 6596's QuickGO checks name the PAINT
  2026-08-28 snapshot their IBA rows come from; a re-check on 2026-11-17 found
  no newer PAINT snapshot or GO release and the pre-fix IBA unchanged on both
  P53598 and O13750.
- `PENDING_RELEASE` moves to its own `DownstreamAgreementEnum`, so only
  `downstream` can take it. New queues `pending_release` (using the score after
  adjudication, so 6596 is listed) and `needs_second_rating`; new commands
  `agreement` and `paint-diff`.
- The rater workflow removes the workers' `self-rating.yaml` files from its
  checkout before the rater starts (skip-worktree, so the rater's commits cannot
  delete them). The worker prompt now says to refer to curators by role.
- Validation also checks that an adjudication's `rater_value` restates the
  score and that both values belong to the dimension's enum, and that a work
  product that landed exists. A preserved diff of a pure rename or mode change
  now counts. Ratings tables link reports by URL (`--link-base` to override).
- 6596's `report.md` gains a dated note on the two adjudications, and
  `report-same-model.md`'s follow-up section is restored to its original text
  with a dated addendum, rather than corrected in place.

- 2026-12-21: the worker moves to a local Orca bot, briefed by
  [GO_ANNOTATION_TRACKER/orca-worker.md](GO_ANNOTATION_TRACKER/orca-worker.md).
  The scheduled workflow lost runs to shared quota at its fixed hour (2026-12-18
  to 12-20), and earlier to an expiring token, and could not answer review
  comments on its own PRs. Its `schedule:` trigger is removed in every cron
  profile; `workflow_dispatch` remains as a fallback, and the same prompt stays
  the canonical protocol. The bot skips mechanical cases such as pure
  redundancy (an entry mapping a term and its own `is_a` ancestor, as in
  go-annotation 6716) and sees each PR through review to the merge queue.

## Next steps

- Let the worker triage the backfill, starting with the 75 issues that have
  `prior_work` (confirmation batch) and the 272 open issues.
- Re-rate go-annotation 6596 downstream when a PAINT snapshot after
  2026-10-02 appears: bump `PAINT_SNAPSHOT`, re-fetch the PTHR11117 slice and
  run `paint-diff` against the 2026-08-28 one.
- Shadow enough issues that a sample can be rated twice. Only 6596 has been
  shadowed so far, so `agreement` has one issue to compare (two raters,
  different models; they agree on triage, diagnosis, actions and harm,
  and differ on outcome, downstream and added value).
