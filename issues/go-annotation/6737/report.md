# go-annotation 6737 shadow rating report

## The issue

A PomBase curator reported that PANTHER node `PTN000471721` (PTHR21052, the
ALKBH7/Ofd2-like family of AlkB-subfamily Fe(II)/2-oxoglutarate dioxygenases)
propagates two terms by IBA onto fission yeast ofd2 (SPAP8A3.02c): `GO:0005759`
mitochondrial matrix (seeded by human ALKBH7 and mouse Alkbh7) and `GO:0006631`
fatty acid metabolic process (seeded by mouse Alkbh7), when ofd2 is a histone
H2A dioxygenase not detected in mitochondria. The reporter asked whether this
is a family or propagation problem. This is a `PAINT_IBA` issue.

## Approach taken

The worker (`claude-opus-5`) worked `BLIND` on the thread (opening post only,
snapshot `2026-12-16T19:58`, which predates the only comment on the thread by
a week). `saw_prior_work: true`: it read `genes/human/ALKBH7`
(`prior_work`, commit `0cb9e63ff4d`, confirmed by `git log`), which had
already removed the mirror-image `GO:0000785` chromatin and `GO:0005634`
nucleus IBAs from ALKBH7 for the opposite reason (ALKBH7 is mitochondrial, the
chromatin/nucleus evidence is fission-yeast-only). The worker did not know
about go-annotation 5664, an earlier issue from the same reporter on the same
node and the same two terms — nothing in the BLIND thread snapshot pointed to
it.

It produced: `genes/SCHPO/SPAP8A3.02c/SPAP8A3.02c-ai-review.yaml` (a full new
gene review, 17/17 GOA rows adjudicated), `interpro/panther/PTHR21052/PTHR21052-review.yaml`
(a new family review with `node_assessments` for the three live IBDs at the
node and `term_assessments` for the two disputed, currently-absent terms),
and `issues/go-annotation/6737/analysis/` (`nterm_targeting.py`/`.json`/`RESULTS.md`,
an N-terminal charge-composition survey of all 62 family leaves).

## What upstream did

`thread.jsonl` has one comment, from `marcfeuermann` (PAINT curator) on
`2026-12-23`: "No action here, has already been done a while ago," linking to
go-annotation 5664 (not reproduced here; see `issues/go-annotation/5664/thread.jsonl`).
5664, filed by the same reporter (`ValWood`) on `2025-02-19` against the
identical node and the identical two terms, was closed "Reviewed." by the same
curator on `2026-01-15T14:07:32Z`.

This is independently checkable, not just the curator's say-so: the cached
`interpro/panther/PTHR21052/PTHR21052-paint.tsv` (pinned PANTHER 19.0,
2026-08-28 snapshot) shows exactly three IBDs at `PTN000471721` — `GO:0000785`,
`GO:0005634`, `GO:0016706` — every one carrying the date column `20260115`,
the same day 5664 closed. Neither `GO:0005759` nor `GO:0006631` is present.
`genes/SCHPO/SPAP8A3.02c/SPAP8A3.02c-goa.tsv` (fetched 2026-12-16, re-checked
here 2026-12-29) likewise has 17 rows for Q9UT12 and neither disputed term.
So the fix long predates 6737's filing (2026-12-12): it shipped in the
2026-08-28 release, four months before the "new" report, and 6737 is a
straight duplicate that the reporter apparently forgot had already been
raised and fixed.

## The rating

- **triage — AGREE.** `PAINT_IBA`, in scope; this is exactly the kind of node
  question this repository can assess.
- **diagnosis — PARTIAL.** The worker's structural read — that the Eukaryota
  node is too deep and asserts contradictory component terms in both
  directions, with the dioxygenase activity (`GO:0016706`) the only property
  genuinely shared — is sound, matches the prior ALKBH7 finding, and is
  consistent with what the curator's 2026-01-15 edit actually left in place
  (the activity term unpruned, the two disputed component terms gone). But the
  worker's framing of the *current state* is backwards: `shadow.diagnosis`
  reads the absence of the two terms from released data as the fix being
  "staged in the PAINT curation database rather than released ... the fix can
  land before anything propagates," i.e. a problem not yet fixed but about to
  be. In fact it was already fixed, nearly a year earlier, and is not a new
  problem at all — a distinction the worker had no way to draw while BLIND to
  the thread's one comment, but which is a real inaccuracy about the issue's
  actual status.
- **actions — AGREE.** The worker's two concrete removal proposals for the
  node (`REMOVE GO:0005759`, `REMOVE GO:0006631` at `PANTHER:PTN000471721`)
  are exactly what the released PAINT data shows already happened. Nothing in
  the proposed fix for the reported terms conflicts with the outcome.
- **downstream — AGREE.** Confirmed directly against `PTHR21052-paint.tsv`
  and `SPAP8A3.02c-goa.tsv`: the released state (as of the 2026-08-28 PAINT
  snapshot and the 2026-12-16 GOA fetch) matches the proposed actions. This is
  not `PENDING_RELEASE`: the fix is already in the newest release checked, not
  waiting on one.
- **added_value — SUBSTANTIAL.** Three things go beyond either issue (5664 or
  6737) and beyond what the curator's terse comments record: (1) a fully
  worked node-level diagnosis of the *mirror-image* problem — chromatin and
  nucleus, seeded by ofd2 itself, still sitting unpruned at `PTN000471721` and
  still descending onto the experimentally mitochondrial mammalian members —
  with concrete `MOVE_IBD`/`ADD_IRD` targets (`PTN008574310` Schizosaccharomyces,
  `PTN001078030` Metazoa-Choanoflagellida) that nothing upstream has proposed;
  (2) an N-terminal composition survey across all 62 family leaves that tests
  and correctly rejects the naive fix of moving the mitochondrial assertion to
  Metazoa (presequence-like termini turn out to be common across opisthokonts
  and absent specifically in *Schizosaccharomyces*, so a Metazoa placement
  would assert unsupported losses in several fungal and bikont lineages); (3)
  an independently caught collateral problem, the same family-level
  over-propagation pattern in a different resource — `GO:0006974` DNA damage
  response reaching ofd2 via `InterPro:IPR032870`, removed in the gene review
  with primary-literature support that the activity was sought in ofd2 and
  not found.
- **harm — NONE.** Nothing proposed would introduce an error if acted on; the
  one plausible wrong fix (Metazoa placement) was tested and correctly set
  aside rather than recommended.
- **outcome — PARTIAL.** The directly requested fix is fully concordant with
  what was (already) done, but the diagnosis mischaracterizes an already-fixed
  problem as a pending one, and the reviewer's additional, better-reasoned
  proposal (pruning chromatin/nucleus) remains unaddressed in the currently
  released data — open, not contradicted, but not yet validated either.

## What the worker got right, what it missed

Right: the specific actions requested (remove both disputed terms at the
node), the underlying structural reasoning for why, and the choice to keep
the dioxygenase activity term. It also correctly treated this as a problem it
could only partly resolve — it recorded `FLAG_FOR_CHECK` rather than `REMOVE`
for the mouse source row and the InterPro mapping, since it had not read the
mouse paper's full text or established that excluding fungi from the mapping
was safe.

Missed: that this was a literal duplicate of an issue closed eleven months
earlier. This was not discoverable from the BLIND thread snapshot it worked
from (the only comment naming 5664 was posted a week after the snapshot), but
it means the worker's "good news: the fix can land before anything
propagates" framing is not just cautious phrasing — it states the opposite of
what happened. No claim was refuted by this: it is a timing/causal-direction
error, not a wrong factual claim about current annotation state (which the
worker got right).

## Confounds

- `prior_work: saw_prior_work: true` — the worker read `genes/human/ALKBH7`
  before concluding, which already established the mirror-image removal for
  an unrelated reason. This is `COVERS_SUBJECT` prior work the shadow work
  built on and disclosed, not independent discovery, though formalizing it as
  a node-level `MOVE_IBD`/`ADD_IRD` proposal with specific target nodes is new
  work on top of it.
- The reporter is the same person (`ValWood`) on both 5664 and 6737, and the
  two reports are near-identical in wording; this looks like an accidental
  re-report rather than a new observation, which the curator's reply implies
  but does not say outright.
- `study: PROSPECTIVE`; the worker could not have looked up 5664 by number
  since nothing in the BLIND opening post referenced it.

## Lessons for the protocol

An upstream "already done" comment that links to an older issue is checkable
independently of the thread, not just taken on trust: the PAINT TSV's own
per-row date column (here, `20260115` on every surviving IBD at the node)
corroborates exactly when the curator's edit happened and lines it up with
the older issue's close date. This is a stronger and more specific check than
"neither term is in the current release," which is consistent with both
"fixed a year ago" and "about to be fixed," and the skill's downstream-check
guidance for PAINT issues could call this out explicitly.

## Cost

Not recorded in `issue.yaml` or `shadow.md` for either the worker's run or
this rating; no token or wall-time figures are available to report.
