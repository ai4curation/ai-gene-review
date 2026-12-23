# Re-review of every IBA row marked MARK_AS_OVER_ANNOTATED, 2026-11-24

Scope: every `existing_annotations` row with `evidence_type: IBA` and
`review.action: MARK_AS_OVER_ANNOTATED` in `genes/`. This follows the pass over IBA
rows marked REMOVE ([`../rereview-2026-11-21/`](../rereview-2026-11-21/README.md)) and
uses the same tools (`inventory.py`, `treeview.py` in that folder) and the same PAINT
snapshot. Human genes are judged first.

## The question for each row

`MARK_AS_OVER_ANNOTATED` says the term is not entirely wrong for the gene but claims
more than the evidence supports. For an IBA, the evidence is a PAINT curator's IBD at
an ancestral node, so the claim has to be located on the tree. It holds when one of
these can be stated:

1. **SEED_OVERREACH.** The experimental annotations the node rests on do not show that
   the gene product does the work of the term: a phenotype read as participation, an
   overexpression or in vitro activity of unknown relevance, a transit location. The
   over-annotation starts at the seeds and the IBD spreads it. The PAINT fix is usually
   `REMOVE_IBD`, with the seed rows named.
2. **NODE_TOO_DEEP.** The seeds are sound, but they sit in one part of the clade and the
   node covers branches, the target's among them, where nothing shows the function and
   the biology gives reason to doubt it. The fix is `MOVE_IBD` to the seeded clade. If
   the doubt amounts to evidence that the target's branch lacks the function, the row is
   a `REMOVE` on MISPLACED_IBD grounds, not an over-annotation.
3. **TARGET_DOUBT.** Evidence on the gene or its subfamily that the function is weak,
   conditional or partly diverged, short of showing loss. No PAINT fix follows from
   doubt alone; say what experiment would settle it.

It does not hold, and the row gets another action, when:

- the node is soundly seeded, the target sits inside the seeded clade and nothing on the
  target argues against the term: `ACCEPT` if the function is core, `KEEP_AS_NON_CORE`
  if it is peripheral. "No experimental data on this gene", a short donor list, and the
  gene being one of its own seeds are not reasons to doubt an IBA;
- the term is true but less specific than the evidence supports: `MODIFY` to a
  supported descendant, or keep it when it is as precise as the evidence allows;
- the term is true but imprecise on its own, and a more specific term on another row of
  the review already entails it (`membrane` beside an accepted `plasma membrane`):
  `TOO_GENERAL`;
- the term is a root organelle term whose organelle claim holds
  (`projects/ORGANELLES.md`): keep it;
- the term is wrong for the target on TARGET_LOSS, MISPLACED_IBD, BAD_SEED or LINEAGE
  grounds as defined in the REMOVE pass: `REMOVE`, with the PAINT fix;
- the evidence could not be read: `UNDECIDED`.

Rows that share a term must carry consistent actions (`docs/action_consistency.md`).

## Batch record format

```yaml
genes:
- gene_file: genes/human/XYZ/XYZ-ai-review.yaml
  rows:
  - go_id: GO:0000000
    go_label: term label
    family: PTHR00000
    ibd_node: PTN000000000
    tree_reading: >-
      What the tree shows: where the seeds sit, where the target sits, the duplication
      or speciation between them, and any PAINT loss recorded for the term.
    ground: SEED_OVERREACH | NODE_TOO_DEEP | TARGET_DOUBT | TARGET_LOSS | MISPLACED_IBD | BAD_SEED | LINEAGE | NONE
    verdict: OVER_ANNOTATION_UPHELD | ACTION_CHANGED | UNRESOLVED
    new_action: ACCEPT            # only when verdict is ACTION_CHANGED
    paint_fix:
      paint_action: ADD_IRD | ADD_IKR | MOVE_IBD | REMOVE_IBD | NONE
      target_node_id: PTN000000000
    evidence_checked:
    - what was looked up, and what it returned
    review_edited: false
    notes: anything a later reader needs
```

`ground` is NONE exactly when the row moves to ACCEPT, KEEP_AS_NON_CORE, MODIFY,
TOO_GENERAL or UNDECIDED. `target_node_id` is read from `treeview.py` output, never composed.

## Files

- `inventory.tsv`: one line per row, written by `../rereview-2026-11-21/inventory.py MARK_AS_OVER_ANNOTATED inventory.tsv`.
- `batches/batch-*.yaml`: the manual verdicts. A note starting "Reconciliation" records a
  later decision made when rows on one node were compared across batches.
  `batches/withdrawn-upstream.yaml` lists the rows the PAINT snapshot no longer propagates.
- `results.tsv` and `paint_requests.tsv`: written by
  `../rereview-2026-11-21/summarize.py projects/IBA_REVIEW/overannotated-2026-11-24`, which also
  checks that every recorded action matches the gene review as it stands.
- `family_review_followups.tsv`: what the batch records say about family reviews, written by
  `family_followups.py`.

## Results

Every one of the 1,305 rows has a verdict, and every recorded action matches the gene review.

| | Rows |
|---|---:|
| Live rows re-judged against the tree | 1,260 |
| Over-annotation call upheld | 1,017 |
| Action changed | 242 |
| Unresolved | 1 |
| No longer propagated by PAINT, not re-judged | 45 |

The unresolved row is *Arabidopsis* LHP1 `GO:0043565`: its only seed is LHP1's own IDA row and
the paper's full text could not be read. Human genes account for 428 of the live rows, of which
341 were upheld and 87 changed.

Where the changed rows went:

| New action | Rows | Typical reason |
|---|---:|---|
| KEEP_AS_NON_CORE | 117 | soundly seeded, target inside the seeded clade, doubt rested on absence of data |
| REMOVE | 68 | target loss 28, misplaced IBD 24, lineage 10, bad seed 6 |
| TOO_GENERAL | 28 | `membrane` or `cytoplasm` beside an accepted, more specific location |
| MODIFY | 24 | a supported descendant the gene already carries |
| ACCEPT | 5 | the gene is its own seed for a core claim |

Grounds for the 1,017 upheld rows: NODE_TOO_DEEP 379, SEED_OVERREACH 329, TARGET_DOUBT 309.
In 451 of the 1,260 rows the gene review was edited, either because the action changed or
because the written reason rested on a non-ground or misstated the tree.

Share of rows changed, by organism: worm 25% (37 of 149), human 20% (87 of 428), fly 20%
(25 of 122), yeast 18% (23 of 129), *S. pombe* 22% (13 of 59), mouse 26% (13 of 50),
*P. aeruginosa* 9% (5 of 55), rat 5% (3 of 56), *E. coli* 4% (2 of 46), *Arabidopsis* 6%
(2 of 33), zebrafish 12% (3 of 24), others 27% (29 of 109).

`paint_requests.tsv` holds 502 requests in 391 families: MOVE_IBD 268, REMOVE_IBD 187,
ADD_IRD 45, ADD_IKR 2. A REMOVE_IBD that rests on a seed read only as an abstract is a request
to re-read the seed row, and the batch record says so.

## What recurred

- **Doubt resting on absence of data.** The commonest reason a call did not hold: the gene had
  no assay of its own, while a seed sat in its own clade, often its ortholog.
- **True but general location terms.** `cytoplasm` or `membrane` marked over-annotated on a gene
  that is itself a seed through an organelle row. These are TOO_GENERAL or MODIFY, not doubt.
- **Seed rows that do not match their paper**, confirmed against the full text: mouse Fbxo22
  rows from a paper about Fbxo32 (FBXO22), a macaque expression comparison coded as a mutant
  phenotype (DNAJC28), an indoxyl sulfate paper annotated to sulfite export (ABCG2), and a
  paper reporting that RNA does not bind cGAS (CGAS).
- **Leaf placement carrying a paralog's function.** A mouse Nsun4 seed attached to a testis
  isoform inside the NSUN2 clade drives rRNA terms onto NSUN2 and *S. pombe* trm402. MAP3K20,
  yeast KDX1 and fly Egm are leaves the tree places in the wrong clade.
- **A PAINT loss that stops one term while a related term passes** (RPE65, XYL2, fly boss,
  *A. nidulans* nudE).
- **Whole-complex assays recorded as `enables` on one subunit** (nine *E. coli* rows). The
  wanted change is a `contributes_to` qualifier, which is not a PAINT action.

## Open items

- **Seed papers read as abstracts.** Most seed doubts are queries to the annotating group, not
  confirmed defects. Rows that would become removals if the full text confirms the abstract:
  SLC28A2, GPHN `GO:0031594`, PCK2 `GO:0032869`, yeast INP51, yeast AGX1, ELOVL1, UGT74C1.
- **Family reviews.** `family_review_followups.tsv` lists 248 notes on 148 family reviews.
  Reviewers did not edit family reviews; the ones a note calls wrong or out of date need one
  catch-up pass.
- **Rows changed on main afterwards.** Four rows carry `action_on_main` in their batch record
  (PSEAE ligD, *S. pombe* atg101, human ATG13 `GO:0005776`, human RELN): a separate review
  merged to main changed the action after this pass judged the row, and the gene review carries
  the later action.
- **One earlier deliberate call reversed in reconciliation:** human ATG4C mitophagy is now
  over-annotated, to match horse ATG4C.
- **Rat Gamt and human GAMT nucleus still differ.** Rat is over-annotated on the tree reading
  (single yeast seed in the fungal sister clade); human stays KEEP_AS_NON_CORE, which the
  PTHR32379 family review on main records as deliberate.
- **Tree quotes.** Main now asks a REMOVE or MARK_AS_OVER_ANNOTATED on an IBA row to quote the
  row's summary from the generated `GENE-phylo.yaml`. Quotes main had already added were kept;
  rows this pass rewrote before that rule existed state the tree in `reason` but mostly do not
  yet carry the quote (a validation warning, not an error).
- **Project page.** The summary for `projects/IBA_REVIEW.md` (the request counts and a
  corrected CIRBP section) goes in a separate status PR after this one merges.
- ***M. tuberculosis* lpdC and dlaT.** The two rows were moved to KEEP_AS_NON_CORE on a 2015
  paper read in full. The accepted NOT rows for `GO:0004591` on both proteins and the dlaT
  `GO:0004149` row now sit uneasily with that paper and were not revised.
- **Tree tool.** The PANTHER API now serves release 20 while the repo is pinned to 19.0, so
  `treeview.py` cannot fetch a 19.0 tree that is not already cached. Node ids written after
  2026-11-26 were copied from batch records or `*-paint.tsv` files, not re-read from a tree.
- **Multi-node fixes.** Where seeds sit in more than one clade a MOVE_IBD needs several target
  nodes; the record gives one and its notes name the rest.
