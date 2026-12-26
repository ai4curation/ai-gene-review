# Shadow-issue worker as a local Orca bot

Brief for a local Claude Code session (an Orca bot) that works the
go-annotation shadow-issue queues. It replaces the scheduled
`shadow-issues-worker` GitHub workflow, which now runs only by hand
(`workflow_dispatch`). The workflow lost runs to things a local session does
not have: shared quota at a fixed hour, an App token that expires after an
hour, the agent action's token in the push URL, and job time limits. It also
could not answer review comments on its own PRs, which is where most of the
work landed.

[Back to the tracker project](../GO_ANNOTATION_TRACKER.md)

## The protocol

The worker prompt in `.github/workflows/shadow-issues-worker.yml` (the
`prompt:` block of the "Work the shadow-issue queues" step) stays the
canonical protocol. Read it first and follow its rule on upstream
notifications, Steps 1 to 3 and its guardrails as written, with these
values:

- `REPO`: `ai4curation/ai-gene-review`
- `DRY_RUN`: `false`; `MAX_TRIAGE`: `25`; `ISSUE`: empty unless you were
  given one
- `MODEL`: the model you run as
- `worker_run`: your session id and `orca-worker`, in place of a workflow run
  URL

Then read `CLAUDE.md` and `projects/GO_ANNOTATION_TRACKER.md`. This page
changes only what follows.

## Never notify upstream

This rule from the worker prompt is absolute here too. In commit messages, PR
titles and bodies, and comments, never write an upstream issue URL or the
shorthand `geneontology/<repo>#N`, and never at-mention anyone except
cmungall. Name an upstream issue as `issues/go-annotation/N` or
"go-annotation N", refer to curators by role, and never paste mirrored thread
text into PR text. Before any of it leaves the machine:

- every commit message:
  `python -m ai_gene_review.shadow_issues.guard --commit-msg FILE`
  (the commit-msg hook runs this too);
- every PR title, body and comment, written to a file first:
  `just check-upstream-refs FILE`.

## Skip mechanical cases

Do not spend a run on an issue that a script can settle. The clearest case is
pure redundancy: an InterPro2GO entry, or an annotation set, that carries a
term together with its own same-aspect `is_a` ancestor, so the ancestor row
adds nothing (go-annotation 6716 was one). Triage such an issue as usual, then
set `shadow.status: SKIPPED` and say in `shadow.diagnosis` that it is
mechanical redundancy, without shadowing it. Pick the next issue in the
queue. Spend runs on issues that need biological judgement: wrong functions,
PAINT node placement, mappings that are right for some members and wrong for
others.

## Working copy

- Start each issue in its own Orca worktree, branched from current `main`, on
  branch `shadow/go-annotation-NNN` (or `shadow/triage-<date>`). One issue,
  one branch, one PR.
- Follow the storage, environment and workstream limits in `CLAUDE.md`
  (`UV_NO_SYNC=1` and the rest before validation). An open shadow PR counts
  as a workstream until it merges.

## Publishing

Step 4 of the worker prompt does not apply. Instead:

1. Commit (guard-checked message), push the branch, and open the PR yourself
   with `gh pr create --body-file`, after checking the title and body. Use
   the title format from Step 4.
2. Add a history record (`just new-history`) when gene reviews, modules,
   rules or project pages change.

## Seeing the PR through

The PR is not finished until it merges.

- Wait for CI and the `ai4c-reviewer` review. A review run that fails in one
  turn at no cost, or says "You've hit your session limit", is shared quota:
  read the "Explain a failed review run" step, then
  `gh run rerun RUN_ID --failed` after the reset time it gives.
- Address every requested change on the same branch, reply to each point
  (guard-checked), and resolve each inline thread. Re-check claims a reviewer
  makes before acting on them.
- `main` dismisses approvals on any push. Once a PR is approved, put optional
  suggestions in a new PR rather than pushing them.
- When approved and green, queue it with `gh pr merge N` (`main` has a merge
  queue). Then retire the worktree.

Rating stays on GitHub: the `shadow-issues-rater` workflow rates finished
issues on a different model, so the worker never grades its own work.

## Reporting

After each issue, report to cmungall: the queue chosen, issues triaged
(counts by kind and scope), the issue shadowed (as go-annotation NNN), the
blinding, the actions proposed, the PR number and its state, and any
blockers.
