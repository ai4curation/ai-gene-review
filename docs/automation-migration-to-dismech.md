# ai-gene-review automation: the dismech migration (as built)

This records how `ai-gene-review`'s GitHub Actions automation was brought up to
the state of `monarch-initiative/dismech`. The two repos share a common ancestor
(the agentic workflows were copied around 2026-07-03); dismech then had a
security-hardening and centralization pass that this repo has now received too.

The **security half** — getting off the exposed `PAT_FOR_PR` / `dragon-ai-agent`
machine account and onto short-lived GitHub App tokens — is the same remediation
dismech completed for the
[dragon-ai-agent PAT exposure incident](https://github.com/ai4curation/ai-security-private/blob/main/docs/incidents/2026-07-dragon-ai-agent-pat-exposure.md).
The *why*, and the sharp edges found along the way, live in the security repo:

> **[ai-security-private → docs/history/2026-07-25-dismech-pat-to-app-migration.md](https://github.com/ai4curation/ai-security-private/blob/main/docs/history/2026-07-25-dismech-pat-to-app-migration.md)**

This document is the ai-gene-review-specific *what*, and — for anyone doing the
same migration in a third repo — the things that were different here.

---

## The end state

| Area | Before | Now |
|---|---|---|
| **Write auth** | `PAT_FOR_PR` in 8 workflows | short-lived `ai4c-agent` App token; **no workflow references `PAT_FOR_PR`** |
| **`.git/config` exposure** | `persist-credentials: false` only in `main.yaml` | **every** checkout in the repo is non-persisting; pushers use `gh auth setup-git` |
| **Reviewer identity** | `claude-code-review` used the same `AI4C_AGENT` app as the writers | separate `ai4c-reviewer` App |
| **Model config** | 28 model IDs pinned across workflows, several stale | `.github/agent-config.yaml` + `resolve-agent-config`; Opus 5 / Sonnet 5; a test forbids re-pinning |
| **Cron cadence** | hand-edited `schedule:` per workflow | `.github/cron-profiles.yaml` + `just cron-profile <name>`, with an `off` kill switch |
| **Fork-PR injection** | nothing | `close-fork-prs.yml` closes fork PRs at the door |
| **Untrusted comments** | nothing | `untrusted-comment-guard.yml` + a deterministic trust gate |
| **Mention dispatch** | `ai.yml` and `dragon-ai.yml`, byte-identical, both firing | one `ai.yml`, keyword `@ai4c-agent please` (legacy alias kept) |
| **Run reports** | `echo "${{ ... }}"` — an injection sink | `env:` + `printf`, tilde-fenced |

The push path is verified end to end, not just statically: `generate-pages` ran
47 minutes on the migrated workflow and opened
[#2277](https://github.com/ai4curation/ai-gene-review/pull/2277) with
`git push --force-with-lease` authenticated by `gh auth setup-git`, committed as
`ai4c-agent[bot] <242316268+ai4c-agent[bot]@users.noreply.github.com>` with
nothing in `.git/config`.

Verification, all of which should stay empty/green:

```bash
# Repo-wide, not just .github/ — the justfile recipes that re-installed this
# secret were the real footgun. --exclude-dir=docs because this file quotes it.
grep -rn "secrets.PAT_FOR_PR" . --exclude-dir=docs --exclude-dir=.git   # -> empty

# Model pins, action-manifest expressions, per-CHECKOUT credential persistence
# (a per-file grep passes a file with two checkouts where only one is flagged,
# and misses composite actions entirely), and cron-profile drift.
uv run pytest tests/test_agent_config.py tests/test_agent_run_summary.py \
  tests/test_apply_cron_profile.py
just test-js                                  # trust gate
```

---

## What we changed, in the order it merged

| PR | What |
|---|---|
| [#2259](https://github.com/ai4curation/ai-gene-review/pull/2259) | prerequisite: three tests were already failing on `main` (see "a green main is not a green suite" below) |
| [#2246](https://github.com/ai4curation/ai-gene-review/pull/2246) | `pr-shepherd` → App token; `.github/agent-config.yaml` + `resolve-agent-config`; model-pin guard test |
| [#2276](https://github.com/ai4curation/ai-gene-review/pull/2276) | reviewer split: `claude-code-review` runs as `ai4c-reviewer` (review history on the superseded [#2247](https://github.com/ai4curation/ai-gene-review/pull/2247)) |
| [#2249](https://github.com/ai4curation/ai-gene-review/pull/2249) | `close-fork-prs`, `untrusted-comment-guard` + trust gate, `@claude` author gating |
| [#2253](https://github.com/ai4curation/ai-gene-review/pull/2253) | the four scanners → App token; run summaries read `execution_file` |
| [#2255](https://github.com/ai4curation/ai-gene-review/pull/2255) | retire the duplicated dragon-ai mention workflows |
| [#2260](https://github.com/ai4curation/ai-gene-review/pull/2260) | pages / warm-cache / weekly-compliance → App token; last `persist-credentials` gaps |
| [#2261](https://github.com/ai4curation/ai-gene-review/pull/2261) | cron profiles |

Landing a stack this deep has one trap worth naming: **do not merge with
`--delete-branch` while a downstream PR still points at the branch.** GitHub
auto-closes that PR, and refuses to reopen it if its head has been force-pushed
since — which it will have been, if you rebase between review rounds. #2247 was
lost that way. The order that works is merge → retarget the next PR to `main`
→ *then* delete the branch.

## Why this order

Asked six times in review, so it belongs in the record. The sequencing was not
arbitrary:

1. **Reviewer split as early as the stack allows — which was not first, and
   that cost something.** The intent was to land it before anything else, so
   every later PR would be reviewed by an identity distinct from the one writing
   it. It did not work out: the reviewer-split PR was *stacked on* the
   pr-shepherd PR, so pr-shepherd had to merge first. #2259 (02:31Z) and #2246
   (04:35Z) therefore merged before the split (04:52Z), and both were
   self-reviewed — `gh pr view 2246 --json reviews` returns three reviews, all by
   `ai4c-agent`, the authoring App. Everything after was independently reviewed,
   and that reviewer went on to find a 🔴 and several 🟡s the author's own tests
   did not. **The lesson is to make the reviewer split the base of the stack,
   not the second entry** — otherwise you silently choose which PRs get
   self-reviewed, and they will be the foundational ones.
2. **Injection controls before the scanners.** `close-fork-prs` and the
   untrusted-comment guard reduce what can reach an agent's context; they should
   be in place before more agents get write-capable tokens, not after.
3. **Auth per workflow group, smallest blast radius first.** `pr-shepherd` alone,
   then the four scanners, then the mention responder, then the page/cache jobs.
   Each group is independently revertible, and a mistake in one does not strand
   the others.
4. **Teardown last, and it means more than the secret.** The `PAT_FOR_PR` secret
   is the obvious item, but the `just` recipes that *re-install* it are the ones
   that matter: while those existed, a single `just gh-add-secrets` could undo
   the whole migration. Remove the ability to recreate the credential before
   congratulating yourself on removing the credential.

Cron profiles came last because they are cadence, not security, and applying
them is behaviour-preserving.

## The token pattern

Every write-capable workflow now looks like this:

```yaml
permissions:
  contents: read        # scopes the DEFAULT token; the App token does the work

steps:
  - name: Generate ai4c-agent token
    id: ai4c-token
    uses: actions/create-github-app-token@bcd2ba49218906704ab6c1aa796996da409d3eb1 # v3.2.0
    with:
      app-id: ${{ secrets.AI4C_AGENT_APP_ID }}
      private-key: ${{ secrets.AI4C_AGENT_PRIVATE_KEY }}

  - name: Checkout repository
    uses: actions/checkout@v7
    with:
      token: ${{ steps.ai4c-token.outputs.token }}
      persist-credentials: false        # <-- closes the incident exposure vector

  - name: Configure git identity and credential helper
    env:
      GH_TOKEN: ${{ steps.ai4c-token.outputs.token }}
      APP_SLUG: ${{ steps.ai4c-token.outputs.app-slug }}
    run: |
      APP_USER_ID="$(gh api "/users/${APP_SLUG}[bot]" --jq .id)"
      git config --global user.name "${APP_SLUG}[bot]"
      git config --global user.email "${APP_USER_ID}+${APP_SLUG}[bot]@users.noreply.github.com"
      gh auth setup-git

  - name: Run agent
    uses: anthropics/claude-code-action@be7b93b1907a4abad570368f3c74b6fe3807510b # v1
    env:
      GH_TOKEN: ${{ steps.ai4c-token.outputs.token }}
      GITHUB_TOKEN: ${{ steps.ai4c-token.outputs.token }}
    with:
      github_token: ${{ steps.ai4c-token.outputs.token }}
```

`timeout-minutes: 55` goes with it: an App installation token expires 60 minutes
after minting and does not refresh, so a longer job can finish its analysis and
then 401 on every push.

A job that needs longer, such as `shadow-issues-worker`, has the agent commit
locally only, then mints a second token in a later step to push and open the PR.
One trap there: `claude-code-action` rewrites `origin`'s URL to embed the token it
was given, and a token in the URL takes precedence over the credential helper. A
later push therefore still uses the agent step's token, expired or not, whatever
`GH_TOKEN` holds. Reset the URL first
(`git remote set-url origin "${GITHUB_SERVER_URL}/${GITHUB_REPOSITORY}.git"`) so
the push goes through `gh auth setup-git`'s helper, which reads the step's fresh
`GH_TOKEN`. A run on 2026-12-17 lost an hour's work to this before #8806.

---

## A green `main` is not a green suite

Worth knowing before you start, because it will look like your fault: `main.yaml`
only runs `just test` when the `src` paths-filter matches (`src/**`, `tests/**`,
`pyproject.toml`, `uv.lock`). A long run of gene-review-only commits never
executes the suite, so breakage accumulates behind a green `main` and lands
whole on the next PR that happens to touch `tests/`. Three failures were waiting
this way (two stale derived artifacts, one off-vocabulary project tag) and had to
be cleared in #2259 before any of this could go green. Reproduce on a pristine
`origin/main` checkout before assuming a red `test (3.12)` is yours.

## Things that were specific to this repo

Anyone porting this to a third repo should look for these shapes, not just copy
the token block.

**`ai.yml` and `dragon-ai.yml` were byte-identical.** `diff` returned nothing.
Both matched `@dragon-ai-agent please`, so every qualifying event ran the agent
**twice** — visible as paired runs with identical timestamps. They are now one
workflow keyed on `@ai4c-agent please`, with the old keyword as an alias.

**The credential was already dead, and nobody knew.** `pr-shepherd` failed
**121 scheduled runs in a row over 9 days** — 2026-07-16T15:18Z until the
migration ended it on 2026-07-26T01:09Z — before
this migration — every one at `Checkout repository`, the step that used
`token: ${{ secrets.PAT_FOR_PR }}`. The first run on the App token passed every
step. The same applied to every other workflow holding the PAT. Nothing alerted,
because a scheduled workflow's failures land in the Actions tab and nowhere else.
If an agentic workflow has quietly stopped producing output, check whether it is
failing at checkout before you look at the agent.

**Two workflows could not have worked.** `arba-issue-monitor` was still calling
`claude-code-action` with the v0 inputs `mode:`, `direct_prompt:` and
`allowed_tools:`, none of which exist in v1 — the prompt was never delivered.
`ai.yml` set `ANTHROPIC_API_KEY` from a secret this repo does not have, so its
agent had no credential at all. Neither failed loudly. If you inherit workflows
across a major action version, check the input names against the action's
`action.yml` at the SHA you pin.

**`weekly-compliance` had no `github_token`** — the same false-green that cost
dismech ~11 days of no-op runs. An agent workflow that can "succeed" without
producing its artifact needs both a real token and captured output.

**A grep is not a guard.** The obvious check —
`grep -rnE "\-\-model .*claude-(opus|sonnet|haiku)-"` — matched 3 of the 28
pinned model IDs in this repo. The other 25 were `workflow_dispatch` `default:`
values, `strategy.matrix` entries, an `env:` indirection
(`ISSUE_HANDOFF_MODEL`), and the bare alias `--model opus`.
`tests/test_agent_config.py` checks all four shapes instead, and treats a stale
allowlist entry as a failure so the list can only shrink.

**A manifest is not just YAML.** `agent-run-summary` shipped broken and took
the summary step down in seven workflows, because a manifest-level field — in
this case `description:`, but the same holds for `name:` and any input/output
`description`/`default` — contained an illustrative GitHub expression — the prose explaining the bug was
the bug. GitHub template-evaluates `description:` when an action manifest loads,
`steps` is not a valid manifest context, and the action failed to load outright.
CI's YAML parse passed the whole time: the file *is* valid YAML, and the
rejection happens in the expression layer above it. Note the shape of the
regression — before, that step succeeded while writing an empty report; after,
the report was still missing *and* the job went red. `tests/test_agent_config.py`
now checks every manifest-level field, which is the boundary that matters: the
same trap applies to `name:` and to any input/output `description`/`default`. Nothing in this repo parsed action
manifests before that, which is the same blind spot that hides
`.github/actions/claude-code-action`.

**Read trust from the default branch.** `ai.yml` read its controller allowlist
from the checked-out PR ref, so a proposer with push access could add themselves
to `.github/ai-controllers.json` on their own branch and self-authorize. Same
class of bug in `untrusted-comment-guard`: on `pull_request_review_comment` the
default `GITHUB_REF` is the PR merge ref, so a bare checkout would have fetched
fork code that `github-script` then `require()`s with a write-scoped token. Both
now pin `ref: ${{ github.event.repository.default_branch }}`.

**Don't trust bare bot names.** The ported trust gate listed `"claude"`,
`"dragon-ai-agent"` and `"github-actions"` as bot logins, and bots are trusted —
so registering one of those usernames would have granted automatic trust. Only
the `[bot]` suffix, which GitHub reserves for Apps, is a reliable signal.

**Strip code spans for the gate, not for the payload.** `ai.yml` strips fenced
and inline code before matching the mention keyword, so *documenting* the
trigger does not fire it. Extracting the request from that stripped copy would
silently delete inline code from a legitimate request
(`fix \`genes/human/TP53\`` → `fix `). Gate on the stripped text; extract from
the original.

**The review workflow's own failure mode moved.** At the SHA we pin,
`claude-code-action` already throws when the agent errors, so the "phantom green
check" it used to produce is closed by the pin itself. What remains worth
catching is *why*: a Claude weekly usage limit silently no-ops every agent
workflow account-wide and is otherwise indistinguishable from a problem with the
PR. The diagnostic step reports that specifically, and deliberately uses
`!cancelled()` rather than `always()` — with `cancel-in-progress: true`, every
follow-up push cancels the in-flight review, and `always()` turns the most
routine event in the repo into a red X.

---

## Known gaps

- **`ai4c-reviewer` approvals are currently excluded from GitHub's required-
  review decision while its installation has Contents read.** The deterministic
  Shepherd follows DisMech's aggregate `APPROVED` policy rather than requiring
  that identity, so this does not block ordinary closing passes. It still
  affects the generated-page lane, whose independent approval is deliberately
  tied to `ai4c-reviewer`.
- **`dragon-ai-agent` holds `admin` on this repository**, and is an active
  `ai4curation` organization owner. This entry was described here as "stale" and
  the account as "deleted"; both were wrong. In July the account was *suspended*
  — `GET /users/dragon-ai-agent` 404s for a suspended account, which is easy to
  misread as deletion, but the membership API returns `state: active` and a
  deleted account would have lost that membership. It was then **unsuspended on
  2026-08-05** and is operating again. So the grant is live, not vestigial:

  ```
  GET /repos/ai4curation/ai-gene-review/collaborators/dragon-ai-agent/permission
      -> permission: admin
  ```

  No workflow here needs it — that is the point of this migration — so the
  privilege is unearned. Reducing it is a settings change, not a code one.
  The recipes that re-added the account and re-installed `PAT_FOR_PR` were
  removed in the cleanup PR; before that, a single `just gh-add-secrets` would
  have reinstalled the exposed credential and undone this migration.

  Worth stating plainly, since it has now been misread in both directions: a
  revoked token is not a revoked account, a suspended account is not a deleted
  one, a deleted account is not a removed collaborator, and unsuspension
  silently restores every privilege the account held. Membership and permission
  endpoints are authoritative; `GET /users/:login` is not.
- **The `PAT_FOR_PR` secret still exists**, though nothing references it — the
  only mentions left in the tree are two do-not-reintroduce comments
  (`justfile:180`, `ai.yml:187`) and this document. It
  should be deleted. Note it is already non-functional — a checkout using it
  fails outright, which is how `pr-shepherd` came to fail 121 runs in a row — so
  deleting it is bookkeeping rather than a cutover.
- **Five workflows run with `--dangerously-skip-permissions`**:
  `arba-issue-monitor`, `curation-scanner`, `shadow-issues-worker`,
  `pr-shepherd` and `weekly-compliance`. Not just the scanners —
  **`pr-shepherd` reads PR titles, bodies, diffs and review comments**, a wider
  untrusted-input surface than upstream GO issue text. The mitigations are the
  prompt-level untrusted-input guardrail and the App token's scope, not tool
  restriction. `litscan-module-member`, `claude-code-review` and `claude` all
  enumerate `--allowedTools` instead, so the precedent for tightening the other
  five is already in the repo.
- **`.github/actions/claude-code-action` is a partly-unmanaged agent path.** It
  is an older composite — `npm install -g` plus a CBORG endpoint — sitting behind
  both steps of `claude-issue-triage`. The manifest and checkout
  tests do reach it, but the pinned-SHA, input-vocabulary and central-model
  guards do not: it never calls `anthropics/claude-code-action`, and it is not in
  `agent-config.yaml`, so its model and its agent version are uncontrolled.
  Migrating it is its own change.
- **`weekly-compliance` has no post-run assertion that it opened a PR.** The
  missing token that made it a no-op is fixed and its output is captured, but
  "the agent ran cleanly and produced nothing" is still indistinguishable from
  "there was nothing to fix." Closing that needs a decision about what should
  happen on a week with no low-scoring files, not just a check.

## Not adopted

dismech has scanners this repo deliberately did not take: `discussion-scanner`,
`literature-scan`, `preprint-scan`, `knowledge-gap-scan`. ai-gene-review does
less literature mining and more scanning of GO repositories, which its own
`shadow-issues-worker` (which replaced `go-annotation-scanner`), `arba-issue-monitor`
and `litscan-module-member` cover.
`post-review-agent` (turns human review comments into suggested changes) and
`auto-merge-compliance` are still open candidates.

What dismech's scanners also do is feed the curation scanner's effort tiers:
they file `curation,low_effort` issues. Without an equivalent, this repo's
`low_effort` and `medium_effort` tiers had no candidates at all (the labels did
not even exist), and every curation issue went to the high tier. Two feeds now
fill them. `litscan-module-member` tags each lead `medium_effort` (bounded to one
module, member already reviewed) or `high_effort`. `validation-cleanup-scan`
(weekly, deterministic, no agent) reads the `validation-all-report` artifact of
`main.yaml`'s scheduled full validation and files one
`curation,low_effort,validation-cleanup` issue per review file whose warnings
have mechanical fixes (`LOW_EFFORT_CHECKS` in
`src/ai_gene_review/validation/cleanup_issues.py`), capped at 15 open.

## Deterministic PR Shepherd closing pass

The Shepherd's closing decision is code, not an LLM judgment. The agentic job
may update a branch or repair review feedback, but it cannot approve, merge, or
enable auto-merge. A separate `merge-ready` job starts on a fresh runner and
re-reads GitHub state before it will squash-merge anything.

Manual dispatch exposes three independent controls:

- `run_agent=false` skips the LLM job, which permits a deterministic-only run;
- `merge_mode=audit|execute|off` selects the closing pass.
- `include_drafts=true` includes otherwise eligible approved drafts. Audit mode
  only reports them; execute mode marks each verified draft ready, re-reads all
  merge guards, and only then performs the head-pinned merge. If any later
  guard or the merge fails, it restores the PR to draft state.

Schedules audit by default. They execute only while the repository variable
`PR_SHEPHERD_MERGE_ENABLED` is exactly `true`. Manual execute also requires that
flag and must be dispatched from the default branch. The execute preflight
checks that the default branch reports as protected before it mints a write
token.

The deterministic closing pass intentionally has a broader ingress and
authorship scope than the agentic tending job. It considers an otherwise
eligible PR regardless of whether a bot or a human authored it, and it does not
itself reject fork heads. Author login, head repository, and agent-style head
prefixes are not trust signals for this pass; only `auto/generate-*` is excluded
for its separate lifecycle. Automatic agentic review remains limited to
same-repository PRs, but the closing pass uses GitHub's aggregate `APPROVED`
decision just as DisMech does. With stale-review dismissal enabled, a head push
invalidates that approval; unrelated movement on `main` does not. An optional
Bot-identity allowlist remains available to manual controller invocations
through `--trusted-reviewer`, but the production workflow does not enable it.
The exact-head binding itself is always enforced: at least one approval must
refer to the precise PR commit that the controller is about to merge.

The production closing pass has no file-path allowlist. An approved, green,
conflict-free PR is not blocked because it changes caches, history, code,
workflows, or documentation. Regenerating a cache during conflict repair is a
separate concern from deciding whether a conflict-free PR can merge.
The optional `--allowed-path-prefix` argument restricts an explicitly scoped
manual invocation; it is not enabled by the production workflow. Each prefix
must be a normalized directory ending in `/`, so `src/` cannot accidentally
authorize a sibling such as `src_generated/`.

The controller requires all of these at fresh reads immediately before merge:

- open, unassigned, old enough by PR creation time, and targeting `main`;
- non-draft unless a manual run explicitly sets `include_drafts=true`;
- no `shepherd:hold` label and no `auto/generate-*` head branch;
- GitHub's aggregate review decision is `APPROVED`;
- at least one approval is bound to the exact current PR head;
- GitHub reports mergeable and clean;
- all reported checks are complete/non-failing, and `test (3.12)` is explicitly
  successful.

The path inventory is fetched from the paginated REST endpoint on both fresh
verification passes, matched against the PR API's total `changedFiles` count,
and rejected above GitHub's 3,000-file REST completeness cap. Rename source
paths are checked as well as destinations. The controller re-reads the head
after each file inventory, and the final merge remains pinned to that head.

The age gate intentionally measures `createdAt`, not the latest push, approval,
or branch update. It is a backlog-age threshold, not a soak period for the
current content. Consequently, fresh commits pushed to an old PR can merge as
soon as that exact new head receives approval, passes CI, and meets the
remaining guards. Unrelated changes on `main` do not force a rebase,
CI rerun, or new review; GitHub still rejects current conflicts. This keeps old
approved work moving, but it also means operators must use draft state,
assignment, or `shepherd:hold` when fresh content needs additional observation
time.

Reads use the built-in read-only token. A separately scoped ai4c-agent token
(Contents write + pull-request write, matching DisMech) is supplied only to the
head-pinned merge and best-effort courtesy-comment subprocesses. API uncertainty
fails an execute run red. A positively observed head movement is instead a
benign skip: concurrent automation changed the candidate, so its new state must
pass a later sweep. The separate ai4c-reviewer credential is explicitly scoped to
pull-request write only; it can record the approval but cannot push content.

The feature flag and execute preflight are not substitutes for protection. The
preflight's `GET branches/main` / `.protected == true` read is deliberately only
an existence smoke test available to the read-only workflow token; a weak rule
also satisfies it. It does **not** verify any of the settings below. This rollout
requires a classic branch-protection rule on the literal `main` branch. Classic
protection is confirmed to make `.protected` true; a repository-ruleset-only
configuration is not supported by this preflight and must not be substituted
without a ruleset-aware implementation and tests.

Before setting `PR_SHEPHERD_MERGE_ENABLED=true`, manually verify the classic
rule in repository settings or with
`GET /repos/ai4curation/ai-gene-review/branches/main/protection`:

- required status checks are non-strict (a PR need not be rebased after
  unrelated `main` changes) and contain exactly `test (3.12)` from the GitHub
  Actions App (`app_id: 15368`);
- one approving review is required and stale approvals are dismissed; requiring
  a separate approval for the latest push is disabled, matching DisMech;
- the approval policy intentionally accepts bot-only approval on infrastructure
  paths as well as curation paths, per the maintainer's direction for PR #3041.
  An AI-approved PR may therefore update the automation's own merge policy.
  There is no additional human or CODEOWNERS gate for `.github/`, `scripts/`,
  or `src/`; do not infer one from `.protected`. The same current-head approval,
  CI, conflict, hold, and age checks apply to all files;
- the ai4c-agent App installation grants Contents and Pull requests write, the
  two permissions requested by DisMech's merge token and this workflow. The
  separate reviewer token remains scoped to Pull requests write only;
- unresolved review conversations block merging;
- the ai4c-agent and ai4c-reviewer Apps have no pull-request bypass allowance,
  while force pushes and branch deletion remain disabled;
- on a green, conflict-free PR whose recorded base is older than `main`,
  `gh pr view N --json reviewDecision,mergeStateStatus` reports `APPROVED` and
  `CLEAN` rather than `REVIEW_REQUIRED`, `BEHIND`, or `BLOCKED`;
- `GET branches/main` returns `.protected: true`, the `shepherd:hold` label
  exists, and the feature flag remains false until an audit and controlled
  execute smoke test complete.

If any setting is weakened later, set the flag false and cancel any in-flight
Shepherd run.

During the PR #3041 review, the live merge flag was already `true` (set August
10), and `main` required one review with stale-review dismissal and no CODEOWNERS
requirement. The ai4c-agent App and its ai4curation installation both lacked
Workflows write. The review follow-up added a request for that ungranted
permission, which would make token creation fail before any PR could be processed
in execute mode. That request has been removed to match DisMech's two-permission
merge token; no App permission upgrade is a prerequisite for this workflow.
The controller still applies no file-path veto, and reports GitHub merge errors
per PR while continuing to process other candidates.

DisMech currently uses a merge queue; this repository does not. DisMech uses the
same scoped token for both enqueueing and its direct-merge fallback. The latter
uses `gh pr merge --squash --match-head-commit`, as this controller does. Matching
the token scope does not establish that GitHub accepts every workflow-changing
direct merge: any such rejection needs evidence from that specific operation,
not an unconditional permission request that blocks all candidates at token
creation.

Generated-page PRs use a separate lane. Their workflow's staged-file allowlist
proves the commit contains derived artifacts only and always builds from the
default branch. After pushing, it first asks ai4c-reviewer for an approval
anchored to the exact generated commit; rollout or protection-check failures
therefore cannot suppress the independent review. A later step enables
auto-merge only under the shared feature flag, only when that approval step
succeeded, and only with the exact generated head pin. The general Shepherd
controller and agent both exclude this lane. Before calling
`gh pr merge --auto`, the generated lane also requires the repository default
and literal PR base to both be `main`, then reads `branches/main` with its
current ai4c-agent token and fails without arming if `.protected` is false or
unreadable. Like the Shepherd preflight, this is only a protection-existence
smoke check; the exact settings still require the manual checklist above. If
the reviewer App is temporarily unavailable after a long render, the approval
step emits a loud warning but does not discard the already-pushed artifacts or
red-X the job; the later step refuses to arm auto-merge until approval is
retried.

## Recommended follow-up: append-only curation history

DisMech's `history/` system is worth reusing, but its target model should be
adapted rather than copied literally. It stores one schema-validated,
append-only YAML record per curation/review/audit session, outside the curated
object; provides a `just new-history` scaffolder; validates records in CI; and
gives an advisory warning when a curated object changes without a matching new
record. This is useful provenance and is intentionally distinct from GitHub's
commit/PR history and from workflow run summaries.

The ai-gene-review version should use a standalone history schema (not add
workflow metadata to `gene_review.yaml`) and a species-aware layout so symbols
that occur in more than one organism cannot collide:

```text
history/genes/<organism>/<gene>/<timestamp>-<actor>-<shortid>.yaml
history/projects/<project>/<timestamp>-<actor>-<shortid>.yaml
history/modules/<module>/<timestamp>-<actor>-<shortid>.yaml
history/schema/<target>/<timestamp>-<actor>-<shortid>.yaml
```

The target should record `kind`, repository-relative `path`, and—for gene
targets—both `organism` and `gene_symbol`. Preserve DisMech's session actors,
model/tool/version, issue/PR links, event vocabulary
(`CREATE|EDIT|REVIEW|AUDIT|GENERAL`), outcome, sections, summary, details, and
supersession mechanism. Add `gene_review`, `prediction_review`, `project`,
`module`, `schema`, and `other` target kinds.

Adopt it as a separate PR after the Shepherd cutover: add the schema,
scaffolder, `just` recipes, layout/schema tests, documentation and AGENTS/agent
instructions, then an advisory-only CI coverage check for changed
`*-ai-review.yaml` and `*-predictions-review.yaml` files. Do not backfill a
synthetic record for every existing review, and do not make history coverage a
merge requirement until normal human and agent curation paths reliably emit
records. Rendering per-gene history on the site can follow once real records
exist.

## September 2026: stalled PRs and independent review recovery

[PR #2804](https://github.com/ai4curation/ai-gene-review/pull/2804) was formally
approved on August 31 against its current head, `80209fb14c296fba3484e600c6bced5f91a00e9a`.
Its September 12 stall was after review: the
[closing pass](https://github.com/ai4curation/ai-gene-review/actions/runs/34724996466/job/103637476941)
reported `changed files outside the allowed path scope: cache/go/terms.csv`.
Six other PRs had the same cache-file exclusion, and two were excluded for
curation history. The default file-path veto is removed entirely: a conflict-free
PR does not need a filename exception once review and checks pass. An explicit
manual `--allowed-path-prefix` restriction remains available. Approval,
current-head binding, CI, and branch-protection requirements still apply.

DisMech's separate `retry-reviews` job is ported here as
`scripts/retry_failed_reviews.py`. It retries existing failed or timed-out review
jobs without waiting for the agent's shortlist or the merge controller. Each
job has its own concurrency group. The retry job uses a read token for discovery
and a separate App token with only Actions write permission for rerun requests;
it never pushes, merges, or posts PR comments.

Scheduled retry passes execute with a default budget of five PRs. Manual runs
default to `review_retry_mode=audit`; `execute` enables reruns and `off` disables
the lane. `max_review_retries=0` also disables recovery without minting a writer
token. `review_retry_delay_hours` defaults to one; successive attempts back off
to six and then 24 hours. `pr_number` narrows recovery to a specific PR.
Standalone script invocations also default to audit; live operation requires
both `--execute` and `GH_RETRY_TOKEN`.
Set the repository variable `PR_SHEPHERD_RETRY_ENABLED=false` to switch scheduled
recovery to audit without minting a writer token; an unset or other value keeps
the live schedule. Manual `review_retry_mode` remains independent. This switch
does not cancel requests accepted by previous sweeps.

The retry sweep checks the current PR and attempt again before acting, skips
superseded commits, generated-page branches, and
already running or newer reviews, and reports actions and deferrals in the
Actions summary. Draft state, author identity, assignment, PR age, and merge
eligibility do not suppress recovery of an already-triggered review. A formal
approval or change request does not suppress recovery either: the verdict can
predate a later failed run, or a job can fail after posting its verdict. The
failed Actions check still needs recovery. GitHub's
[rerun limits](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)
restrict this lane to runs less than 30 days old and below the attempt limit.
Missing/cancelled reviews, successful runs without a verdict, and expired or
exhausted failures still need a new dispatch from the tending agent.

A live dry run exposed an additional global stall in the copied recovery logic:
[run 32212423440](https://github.com/ai4curation/ai-gene-review/actions/runs/32212423440)
had been marked queued since August 19, with no jobs and no API PR association.
The original unresolved-active-run guard made that one record veto every retry.
Recovery now reports an unassociated queue record as a diagnostic when a fresh
read confirms it is still queued, has no jobs, and has had no updates for at
least 24 hours. It does not cancel or restart that record. Fresh queues, other
active states, nonempty job lists, and uncertain reads still defer recovery.
This is a liveness policy for duplicate-review prevention, not a claim that the
old run is terminal; a dormant run could theoretically start later.

The tending prompt now recognizes maintainer-created `codex/` branches and
requests an explicit large PR inventory instead of the CLI's first page. It
respects assignments and holds. Review runs have a numeric PR run name for
recovery, and real review triggers share one concurrency lane per PR. Ordinary
comments use a separate lane so a skipped comment event cannot cancel a review.
Reopening a PR or marking it ready also triggers review.

These changes do not require merge queues. DisMech's queue enqueueing and
deterministic candidate-selection policy have not been ported: AIGR retains its
protected direct-merge policy. The LLM still selects which branches to tend;
this port makes failed review recovery independent, rather than replacing all
tending with a deterministic shortlist.

Read-only verification after these changes found #2804 eligible under the full
closing predicate, including its 41 paths, formal approval, current head,
mergeability, and CI. A one-day retry audit with a two-PR budget selected #3006
and #3005, deferred #3008 and #3007 at the budget, and reported no errors. Neither
audit issued GitHub writes.

A failed read for one PR is a warning, not a job failure (#9340, porting
DisMech's fix for the same fault). The PR is skipped this sweep and reconsidered
on the next; the warning carries `gh`'s stderr and is also emitted as a run
annotation. The job turns red only when at least three candidate PRs, and more
than half of those inspected, cannot be read, which points to an outage or rate
limit; a sweep of one or two candidates therefore never turns red on read
failures alone. With `--specific-pr`, its one failed read fails the job, since
the operator asked about that PR. A malformed API payload for a PR, a failed
rerun request, or a failed discovery (including the open-PR listing) still fails
the job. Red does not mean that earlier
retry requests were rolled back; the summary identifies the accepted requests
and failures separately.

The December 2026 failures had two causes, both in lookup volume. `gh` 2.101
refuses to print job logs, which contain ANSI colour codes, without
`--allow-escape-sequences`, so every log-based association of a comment-run
failed after two requests; comment runs created since the run-name was added
(2026-09-28) are now resolved from their run-name, and log reads pass the flag.
And most runs in the 30-day window belong to merged or closed PRs, each of which
cost a commit lookup and then two refresh reads. One open-PR listing now drops
finished `pull_request` runs on branches no open PR uses, and failed runs of
PRs that are no longer open, before any per-run request. Together these kept
the sweep within the `GITHUB_TOKEN` hourly request limit, which it had been
exhausting.
