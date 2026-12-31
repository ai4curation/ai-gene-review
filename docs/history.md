# History Records

AI Gene Review history records are append-only YAML files for curation,
review, and audit sessions. They keep provenance *outside* the curated
objects themselves (gene review YAML, module YAML, GO-CAM reviews, project
pages), so the curated files stay clean while every session that touched them
remains discoverable. The mechanism — schema, layout, scaffolder, and
validation — is ported from
[dismech](https://github.com/monarch-initiative/dismech) (`docs/history.md`
and `src/dismech/schema/history.yaml` there).

Store history files under `history/`, mirroring the curated layout:

```text
history/genes/<ORGANISM>/<GENE>/<TIMESTAMP>-<actor>-<shortid>.yaml
history/modules/<SLUG>/<TIMESTAMP>-<actor>-<shortid>.yaml
history/gocams/<MODEL>/<TIMESTAMP>-<actor>-<shortid>.yaml
history/projects/<SLUG>/<TIMESTAMP>-<actor>-<shortid>.yaml
history/schema/<SLUG>/<TIMESTAMP>-<actor>-<shortid>.yaml
history/other/<SLUG>/<TIMESTAMP>-<actor>-<shortid>.yaml
```

Use UTC timestamps in filenames, for example
`2026-08-28T174412Z-claude-code-a3f9c2.yaml`. The short suffix prevents
same-second collisions when multiple sessions touch the same target.

## Creating a record

Do not hand-write the path, timestamp, or session id. Scaffold a schema-valid
skeleton with the helper, then edit the emitted `details`:

```bash
just new-history --kind gene --organism human --slug CFAP300 \
  --event CREATE --outcome changed \
  --summary "Create review: CFAP300" \
  --agent-tool claude-code --model <model-id> \
  --sections existing_annotations,core_functions \
  --pr 2500 --issue 2400 \
  --details "One-paragraph summary of what was curated and how it was validated."
```

Omit `--model` under Codex (read from the session log) and under Claude Code on
the web (not allowed in committed files); see below.

`--kind` is `gene`, `module`, `gocam`, `project`, `schema`, or `other`
(`schema`/`other` require an explicit `--path`; `gene` requires `--organism`).
`--event` is one of `CREATE`/`EDIT`/`REVIEW`/`AUDIT`/`GENERAL`; `--outcome` is
`changed`/`no_change`/`needs_followup`/`blocked`. `--issue`/`--pr`/`--url`
accept bare numbers (expanded to repo URLs) or full URLs and repeat.

`--reasoning-effort` records the reasoning effort an AI agent ran with
(`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`, `ultra`, or
`unknown`), stored as `reasoning_effort` next to `model` on the actor. For an
`ai_agent` actor it is inferred from the agent's own environment, chosen by
`--agent-tool` (or `--actor-name`):

- **Codex: omit both `--model` and `--reasoning-effort`.** They are read from
  the running session's log. Codex sets `CODEX_THREAD_ID` for the commands it
  runs; that id names the log
  (`$CODEX_HOME/sessions/YYYY/MM/DD/rollout-*-<id>.jsonl`, default
  `~/.codex`), and its last `turn_context` entry holds the model and effort of
  the current turn, including any `codex -m` or `/model` override. A flag that
  disagrees with the log is an error. If the session cannot be identified, the
  flags are taken as given and the effort defaults from
  `model_reasoning_effort` (or the selected profile's value) in
  `$CODEX_HOME/config.toml`, which is only the default for new sessions.
- **Claude Code: pass `--model`.** The effort defaults from `CLAUDE_EFFORT`.
  The model is not filled in: the environment identifies the main session, not
  the subagent that may be running the command, often on a different model.
- **Claude Code on the web (`CLAUDE_CODE_REMOTE=true`): omit `--model`.** That
  environment forbids writing a model identifier into any committed file, so
  the record has `agent_tool: claude-code` and no `model`. This is expected,
  not an omission: do not flag it in review. The session link in the PR
  description (see "Pull request descriptions" in `CLAUDE.md`) is the trace
  back to the session, and the commit that adds the record carries the
  platform's `Co-Authored-By` trailer
  (`git log --format=%B -1 -- <record path>`). If the record's effort could not
  be inferred either, the effort-backfill indexer reports it as `unknown`, as
  it does for any session without a local transcript.

If no effort can be inferred the command stops and asks for the flag; use
`unknown` only when the effort genuinely cannot be determined. Human and
automation actors carry no effort. Run
`just new-history --help` for the full option list. The command prints the
path it created; validate it with `just validate-history <path>` and
`git add history/`.

Target paths are derived per kind:

| kind | target path | history directory |
|------|-------------|-------------------|
| `gene` | `genes/<org>/<GENE>/<GENE>-ai-review.yaml` | `history/genes/<org>/<GENE>/` |
| `module` | `modules/<SLUG>.yaml` | `history/modules/<SLUG>/` |
| `gocam` | `gocams/<MODEL>/<MODEL>-review.yaml` | `history/gocams/<MODEL>/` |
| `project` | `projects/<SLUG>.md` | `history/projects/<SLUG>/` |
| `schema`/`other` | explicit `--path` | `history/schema/<SLUG>/`, `history/other/<SLUG>/` |

A gene target points at the `-ai-review.yaml` as the primary artifact, but a
session on any file in the gene folder (notes, pathway, bioinformatics)
belongs to the same gene target — name the touched parts in the event's
`sections`.

Any PR that creates or edits curated content should include a matching
record.

## Format

Each file records one session for one target. The session may include
multiple events, and `actors` is always a list so human and AI participants
can be recorded together.

```yaml
history_version: 1

target:
  kind: gene
  slug: CFAP300
  organism: human
  path: genes/human/CFAP300/CFAP300-ai-review.yaml

session:
  id: 2026-08-28T174412Z-claude-code-a3f9c2
  timestamp: "2026-08-28T17:44:12Z"
  actors:
    - type: ai_agent
      name: claude-code
      agent_tool: claude-code
      model: claude-opus-5-5
      reasoning_effort: xhigh
    - type: human
      name: cjm

links:
  issues:
    - https://github.com/ai4curation/ai-gene-review/issues/2400
  prs:
    - https://github.com/ai4curation/ai-gene-review/pull/2500
  urls: []

events:
  - type: REVIEW
    outcome: no_change
    sections:
      - existing_annotations
      - core_functions
    summary: Reviewed annotation actions and found no immediate edits needed.
    details: |
      Rich free-text notes go here.

      This can include reviewer reasoning, caveats, what was checked, why no
      edit was made, future follow-up suggestions, or links in prose.
```

## Renamed or retargeted targets

History records are **append-only**: once written, a record's `target.slug`
and `target.path` describe the object as it stood during that session and are
not rewritten later. When an entry is renamed, retargeted, or merged, the
earlier records keep pointing at the pre-rename path, which no longer exists
on disk. Record the move with `target.superseded_by` instead of editing the
original fields:

```yaml
target:
  kind: module
  slug: old_module_name
  path: modules/old_module_name.yaml
  superseded_by:
    slug: new_module_name
    path: modules/new_module_name.yaml
    reason: >-
      Curation showed the old boundary duplicated new_module_name, so the
      module was merged in a later session in the same PR.
```

`slug`, `path`, and `reason` are all required inside the block — the block
turns a hard layout failure into a pass, so the justification has to be
visible in review. The record files themselves move into the successor's
directory so all sessions for one entry stay together.

**`superseded_by` may be updated in place; `target.slug`/`target.path` may
not.** `target.slug`/`target.path` record what the session did and are
frozen. `superseded_by` records *where the entry lives now*, so if the
successor is itself renamed later, repoint the existing `superseded_by` at
the new entry (and move the record files again) rather than chaining a second
block.

`tests/test_history_schema.py::test_committed_history_records_follow_layout`
enforces this: a record whose `target.path` is missing passes **only** if
`target.superseded_by.path` resolves to an existing file, so an ordinary bad
slug still fails loudly. `just new-history` also warns at authoring time when
the target path does not exist yet.

## Correcting a record's prose

`target.slug`/`target.path` are frozen (above). `summary` and `details` are
narrower: they describe what one session did, so whether to append or to correct
in place depends on whether the statement was ever true.

- **Accurate for the commits the record covers, and later work moved past it →
  append a new record.** Editing would replace a true statement about one session
  with a retrospective summary of several, and a reader of the chain would lose
  the intermediate state. Say in the *later* record that the earlier one is
  superseded, since a reader can land on either first and only the later one can
  carry the signpost.
- **Never true → correct it in place.** A miscount, a wrong identifier, a phrase
  that misnames the session: there is no earlier true state to preserve, so
  appending would leave a falsehood in the chain and add a correction the reader
  has to find. Keep the *reason* for the error in the corrected text where it is
  the kind of thing that will be "corrected" back.

A worked pair from PR #3093. A `CREATE` record listed `GO:0007266` among a gene's
proposed terms; the review later changed the proposal to `GO:0035025`. That record
was accurate when written, so an `EDIT` record was appended rather than editing it.
The same session's project record said a spot-check had "53 entries" when it always
had 52 — a counting mistake, never a state — so that was corrected in place, along
with a note that a plain `grep` returns 53 and why.


## Event Types

Use the smallest useful vocabulary:

- `GENERAL`: general, legacy, or backfilled activity that is not more
  specifically classified.
- `CREATE`: initial creation of a target.
- `EDIT`: content or metadata edit.
- `REVIEW`: review that may or may not produce edits.
- `AUDIT`: structured inspection, compliance check, or triage.

Use one of these outcomes:

- `changed`
- `no_change`
- `needs_followup`
- `blocked`

Keep `summary` short enough for listings and dashboards. Put curator
reasoning, review notes, caveats, and follow-up detail in the required
`details` field.

## Retrospective backfill from PRs

The repository predates this mechanism, so most curation sessions exist only
as merged or open PRs. `scripts/backfill_history_from_prs.py` winds that
history back into `history/`:

```bash
just backfill-history --state merged --dry-run  # see what would be written
just backfill-history --state merged            # backfill all merged PRs
just backfill-history --pr 2613 --pr 2667       # backfill specific PRs
```

Prefer `--state merged`. A target only counts once its file is on the
checkout, and an open PR's new files are not, so `--state open` skips almost
everything it enumerates.

For each curated target a PR touches, it writes one record seeded from PR
metadata (title, body, author, branch, changed files), timestamped at the
PR's merge/creation time so records sort into real chronology. Backfilled
records are marked as such in `details` — they are reconstructions, not
contemporaneous session notes — and the deterministic filename shortid makes
re-runs idempotent. The script requires an authenticated `gh` CLI.

## Validation

Validate one history record:

```bash
just validate-history history/genes/human/CFAP300/2026-08-28T174412Z-claude-code-a3f9c2.yaml
```

Validate all committed history records:

```bash
just validate-history-all
```

The schema lives at `src/ai_gene_review/schema/history.yaml`.

## Backfilling reasoning effort

Records written before `reasoning_effort` existed were backfilled from the
agents' own session logs, never by assumption. The tool is
`ai-gene-review history-effort` (`src/ai_gene_review/history_effort/`):

```bash
just history-effort-index-local mac                     # ~/.codex/sessions, ~/.claude/projects
just history-effort-index-remote user@host rosalind     # streams the stdlib-only indexer over ssh
just history-effort-backfill --month 2026-10 --agent codex            # dry run, prints coverage
just history-effort-backfill --month 2026-10 --agent codex --apply    # writes reasoning_effort
```

The indexer reads each Codex rollout (`turn_context` carries `model` and
`effort`) and Claude Code transcript (assistant messages carry `effort` in
recent versions) and records every history path the session wrote or named,
with the effort in force at that moment. It only reads the logs. A record is
matched to sessions of its own agent tool:

- `created`: the session wrote the file (the `new_history.py` banner, a Codex
  `apply_patch` `Add File`, or a Claude Code `Write` call);
- `active_mention`: otherwise, the session named the path within two hours
  after the record's timestamp (bulk scripts followed by `git status` or
  validation).

The record gets `unknown` when no log of its tool covers it (Claude Code on
the web, GitHub Actions, Antigravity), when matched sessions disagree, when
the log predates the effort field, or when the record's `model` contradicts
the log. The insertion edits one line and checks that nothing else changed.

Options:

- `--correct-models` sets a record's `model` to the model its matched log ran
  when the two differ (e.g. `gpt-6` run as `gpt-6-astra`), and takes the
  log's effort. It does so only for `created` matches whose sessions are all
  on one host and ran one model; otherwise the record keeps its model (and,
  for a contradicting model, stays `unknown`). A mention-only match never
  rewrites a model, and a release-date suffix (`-20251001`) is not a
  disagreement. Records that already have an effort are re-examined for a
  model correction, and their effort is never changed, so the flag can be
  used on a later run as well as on the first.
- `--model-report FILE` lists every record whose `model` differs from its
  matched log, with the log's models, host and the outcome.
- `--revisit-unknown` re-matches records already marked `unknown`, for
  example after indexing another host's logs, and changes only those the new
  evidence resolves. `unknown` therefore means "not determined from the logs
  indexed so far", not "unknowable".
- The coverage summary splits records by where the log was found
  (`by_log_source`, e.g. `codex/rosalind`, `codex/mac`, `codex/unmatched`)
  and reports `would_change`, the number of records an `--apply` run edits.
