---
title: "Tree and Alignment Evidence Behind IBA Verdicts"
species: [human, MYCTU, VIBCH, yeast, SCHPO, worm, DROME, rat, mouse, ECOLI]
---

# Tree and alignment evidence behind IBA verdicts

[← back to the findings page](../IBA_REVIEW.md)

**Bottom line:** An IBA is a PAINT curator's placement of a function on a node of a family
tree, made with the tree and the family alignment in view. Our reviews judged those
placements from the GOA row alone, which carries a node id and a seed list. A census on
2026-11-09 found a tree or alignment artifact behind 1.8% of 29,084 IBA rows, and behind
4.5% of the 1,586 rows we had overruled. Every review can now read the PANTHER 19.0 tree
and family alignment for its own rows (`GENE-phylo.yaml`, from `just phylo`), and a
`REMOVE` or `MARK_AS_OVER_ANNOTATED` on an IBA row is asked to quote it, including what in
it stands against the verdict. Joining all 31,805 reviewed IBA rows with their tree facts
shows that our verdicts follow the gene tree closely although almost none was made with
it: we overrule 1.3% of rows where the gene is itself a seed, and 21.1% where the gene lies
outside the clade the seeds span and has no one-to-one ortholog among them. The same join
found errors in two of this project's own flagship write-ups, and 256 rows whose verdict
and tree pull in different directions. Those rows are listed for re-review; the analysis
itself changed no verdict.

## What was missing

A review of an IBA row had the node id, the seed ids, the family's member table with
subfamily labels, and the UniProt record. It did not have the tree's topology, its
duplication and transfer events, the leaves below the node, or the alignment. The cached
PAINT slice records a node's taxon for 72% of IBD rows and nothing else about where the
node sits.

| Evidence committed behind an IBA row (2026-11-09) | All 29,084 rows | 1,586 overruled rows |
|---|---:|---:|
| A family review assesses that node and term | 22.9% | 26.4% |
| That assessment cites a tree or clade listing | 0.1% | 0.1% |
| Gene folder has a script that reads the PANTHER tree | 0.8% | 0.7% |
| Gene folder has a multiple-alignment script | 0.6% | 1.6% |
| Review carries structured residue claims | 0.6% | 2.6% |
| Any tree or alignment artifact | 1.8% | 4.5% |

The census counted committed scripts, files and structured fields. A reviewer who looked
at a tree and left only prose was not counted.

## What exists now

- **`just fetch-panther-release`** reads PANTHER's release files once into a local
  database: every family tree with its speciation, duplication and transfer events and
  branch lengths, every family alignment, the full-length sequence of every leaf, and the
  node table that ties tree nodes to `PTN` ids. The live PANTHER tree service timed out on
  every family tried from this environment, so nothing depends on it.
- **`just phylo <org> <GENE>`** writes `GENE-phylo.yaml`. For each IBA row it states where
  the PAINT node sits, how many steps and duplications separate it from the gene, whether
  the seeds bracket the node, whether the gene is inside the clade the seeds span, how
  each seed is related to the gene, their identity and coverage in the family alignment,
  PAINT losses on the path, and the family's curated residue sites read off the alignment.
  Each row ends in a one-line `summary` for quoting.
- **`just phylo-family <PTHR>`** writes `<PTHR>-tree-nodes.yaml`, the same description for
  every node of a family's PAINT slice.
- **Checks.** `just validate` warns when an IBA row is overruled without a quote from the
  gene's own extract (`missing_tree_evidence`), when the quote leaves out a sentence that
  stands against the verdict (`tree_evidence_adverse_unquoted`: the gene is itself a seed,
  is inside the seed clade, shares its branch with seeds, or every seed is an ortholog
  under a paralog claim), when a row is kept although PAINT has removed the term on the
  path to the gene (`kept_under_paint_loss`), and when a propagated row is overruled for
  residue loss without a checkable residue claim (`missing_residue_evidence`; 107 rows in
  68 reviews on 2026-11-29, [below](#residue-arguments-without-a-residue-claim)).
  `just validate-families` reports a node assessment that disputes a placement without
  quoting a tree listing (`NODE_TREE_EVIDENCE`).
- **Backfill.** Extracts are committed for 1,562 genes: every gene whose review overrules
  an IBA row that is still in its GOA file, and the genes with a kept row under a PAINT
  loss. Node listings are committed for 423 families: those whose family review disputes a
  node placement, and PTHR48034 (the CIRBP family below). A review row whose IBA has since
  been withdrawn from GOA has no tree row to quote and is not asked for one. The committed
  set is what was written when the tooling landed and at each merge with main since. It
  can therefore hold a gene whose review has stopped overruling its IBA row in the
  meantime (human SOD1, since 2026-11-22), and a listing that its family review has
  stopped quoting, because the rows that quoted it were given up to main at a merge
  (PTHR11822, since 2026-11-29). Such a file is still correct; the set is rebuilt as a
  whole with the regeneration for PANTHER 20.0. What a curator would act on in PTHR11822
  is the review: it still disputes four placements (three `NEEDS_PRUNING`, one
  `WRONG_NODE`), none of them quotes the listing any more, and the family validator's
  tree-evidence check reports each as `UNRESOLVED`.

The file format, the numbering rules and the limits are in
[docs/phylo.md](https://github.com/ai4curation/ai-gene-review/blob/main/docs/phylo.md).

Two things the extract settles that this project had been doing by hand:

- **Seed identity.** A PANTHER leaf carries its MOD id and its UniProt accession together
  (`RAT|RGD=1565256|UniProtKB=Q4V898`), so a MOD-id seed resolves by lookup, not by name
  match. The 31,778 placed rows carry 213,504 seed tokens; 567 of them (0.3%) name no leaf
  of the tree, and every seed resolves on 31,258 rows. Arabidopsis `AGI_LocusCode` seeds
  are resolved through UniProt's locus names.
- **Residue numbering.** PANTHER's alignment rows leave out the stretches the family model
  does not align, so counting along a row does not give a position in the protein. The
  extract lays each row back onto the full-length sequence and reports positions in the
  protein's own numbering.

## What the tree says about our verdicts

`tree_evidence.py` joins each reviewed IBA row with its tree facts. Of 31,783 positive
rows in 8,224 genes, 31,778 are placed in a PANTHER 19.0 tree (the figures are of
2026-11-17, after the second merge with main). "Overruled" is `REMOVE` or
`MARK_AS_OVER_ANNOTATED`; "refined" is `MODIFY` or `TOO_GENERAL`; "kept" is `ACCEPT` or
`KEEP_AS_NON_CORE`.

### Where the gene stands relative to the seeds

| | rated | kept | refined | overruled | % overruled | % `REMOVE` |
|---|---:|---:|---:|---:|---:|---:|
| Gene is itself a seed | 15,933 | 14,361 | 1,358 | 214 | 1.3% | 0.2% |
| Inside the seed clade, with a one-to-one ortholog seed | 4,322 | 3,840 | 353 | 129 | 3.0% | 0.8% |
| Outside the seed clade, with a one-to-one ortholog seed | 2,603 | 2,197 | 180 | 226 | 8.7% | 2.4% |
| Inside the seed clade, no one-to-one ortholog seed | 5,148 | 4,001 | 494 | 653 | 12.7% | 5.6% |
| Outside the seed clade, no one-to-one ortholog seed | 3,329 | 2,336 | 289 | 704 | 21.1% | 9.9% |
| PAINT loss on the path to the gene | 22 | 8 | 4 | 10 | 45.5% | 27.3% |

The seed clade is the smallest clade that holds all the seeds of the row. A one-to-one
ortholog is a seed that joins the gene at a speciation node with no duplication and no
horizontal-transfer node on either side since. Half of all IBA rows are on a gene that is
one of the row's own seeds.

"Inside the seed clade" means less than it sounds on many rows. When the seeds bracket the
node, the seed clade is everything below the node, so every gene the row reaches is inside
it; a gene can be outside only when the term was placed above the seeds' own common
ancestor. The "inside" rows therefore mix genes that sit in a tight clade with the seeds
and genes that merely descend from a node whose seeds span it, and this table and the one
on node height below describe partly the same variable. The extract says which case a row
is: for a bracketing node it gives the number of seeds on the gene's own branch below the
node instead.

A PAINT loss can be seen only where the family has a local PAINT slice, which is so for
24,133 of the 31,778 placed rows. The last line counts rows in those families and says
nothing about the others.

### Similarity to the seeds in the family alignment

Rows where the gene is not itself a seed, by identity to the most similar seed:

| Identity | rated | overruled | % overruled | % `REMOVE` |
|---|---:|---:|---:|---:|
| under 20% | 485 | 127 | 26.2% | 19.2% |
| 20-30% | 1,644 | 349 | 21.2% | 11.1% |
| 30-40% | 2,383 | 442 | 18.5% | 8.0% |
| 40-60% | 4,075 | 429 | 10.5% | 3.7% |
| 60-80% | 2,815 | 215 | 7.6% | 2.2% |
| 80% or more | 4,016 | 160 | 4.0% | 1.0% |

### Relation of the nearest seed, and duplications on the path

Rows where the gene is not itself a seed:

| | rated | overruled | % overruled | % `REMOVE` |
|---|---:|---:|---:|---:|
| Nearest seed is an ortholog | 11,543 | 999 | 8.7% | 3.0% |
| Nearest seed is a paralog | 3,786 | 707 | 18.7% | 9.6% |
| Nearest seed is a xenolog | 92 | 16 | 17.4% | 7.6% |
| No duplication between the PAINT node and the gene | 5,549 | 463 | 8.3% | 2.8% |
| One duplication | 4,749 | 612 | 12.9% | 5.9% |
| Two duplications | 2,771 | 372 | 13.4% | 5.7% |
| Three or more | 2,373 | 275 | 11.6% | 5.4% |

### How far above the seeds the node was placed

Rows with two or more seeds, by how far the seeds' own common ancestor is below the PAINT
node:

| | rated | overruled | % overruled | % `REMOVE` |
|---|---:|---:|---:|---:|
| Seeds bracket the node | 10,065 | 497 | 4.9% | 2.1% |
| Common ancestor one step below | 3,929 | 148 | 3.8% | 1.3% |
| Two or three steps below | 5,310 | 266 | 5.0% | 2.3% |
| Four or more steps below | 5,583 | 345 | 6.2% | 2.3% |

### Reading these tables

- **The gene's own position matters; the node's height above the seeds does not.** A
  curator placing a term several nodes above the seeds' common ancestor is not, by
  itself, associated with our overruling it. What is associated is the gene lying outside
  the seed clade, having only paralogs among the seeds, or being under 40% identical to
  every seed.
- **One duplication is most of the effect.** The rate rises from 8.3% to 12.9% with the
  first duplication between the node and the gene, and further duplications add little
  (13.4% with two, 11.6% with three or more).
- **These are our verdicts, not ground truth.** The tables say where we overrule, not
  where PAINT is wrong. They are less circular than the
  [species-distance analysis](single-organism-distance.md), whose reviewers had been told
  to scrutinise deep transfers: when these verdicts were made no row cited a tree extract,
  and under 2% had any tree artifact. A reviewer can still infer paralogy from gene names
  in the seed list, so the two are not independent.
- **The species-distance analysis measured a proxy.** Its distance is the depth of the
  donor and target species' common ancestor. Two proteins from the same species can be
  paralogs across the family root, and two from different kingdoms can be one-to-one
  orthologs. The tables here use the gene tree.

## What it corrected in our own write-ups

Reading the tree for this project's own featured examples found three errors that had
stood since the examples were written.

- **Cds1, "longest branch".** The findings page, the family notes and both gene reviews
  gave the Cds1 branch's length (0.528) as the longest from the PTHR10314 root and read it
  as evidence of neo-functionalization. The five branches below the root measure 0.412,
  0.528, 0.659, 0.458 and 0.402; the threonine synthase branch is the longest. What the
  tree does show is stronger: the root is a duplication, all 19 seeds of
  `GO:0019344` sit in three of the other four branches, none is in the Cds1 branch, and
  Cds1 is 21-27% identical to them. PAINT already stops the term at the other branch
  without a seed, the threonine synthases, with an IRD at `PTN000741516` (2026-08-28);
  the Cds1 branch (`PTN008304321`) is the one seedless root branch that still inherits
  it. Both gene reviews also quoted the family notes for the
  claim with text that is not in the notes: a paraphrase, which the quote check had on its
  list of known failures.
- **CIRBP, "its own subfamily node".** The findings page, the family analysis and the gene
  review called `PTN008729690` the CIRBP/RBM3 subfamily node, and recommended that PAINT
  put an IRD there. It is the root of PTHR48034, with all 405 leaves below it and above the
  node that carries the splicing terms. The CIRBP/RBM3 branch is `PTN008483167`, a
  speciation node at Euteleostomi with 45 leaves, 14 steps below the splicing node. The
  recommendation now names it.
- **CIRBP, "rat Tra2" seeds.** `RGD:1565256` and `RGD:1306751` were described as rat Tra2.
  The PANTHER leaf ids resolve them to rat Rbmx (Q4V898) and rat Rbmxrtl (P84586), in the
  same branch as human RBMX. Rat Tra2b is not a seed.

The verdicts on these rows stand. The reasons now rest on what the tree shows, and the
three gene reviews (MYCTU and VIBCH `cds1`, human CIRBP) quote their extracts.

Review of this work then found three more, in the work itself.

- **CIRBP, quoting around the adverse fact.** The corrected CIRBP reasons said the seeds
  "all sit in one branch below" the splicing node and that "CIRBP's own branch holds none
  of them". The first branch is the one directly below the node (`PTN000391533`); the
  second is the CIRBP/RBM3 clade 14 steps further down (`PTN008483167`). At the node's own
  level every seed is in CIRBP's branch, and CIRBP is inside the clade the seeds span,
  which the extract says in the sentence between the two that were quoted. The reasons now
  state both facts and quote that sentence. The verdict rests on what does separate CIRBP
  from each seed, a duplication (`PTN009224850` for the RBMX-family seeds, `PTN004472736`
  for TRA2A and TRA2B), and on the absence of splicing evidence for CIRBP.
- **"One-to-one ortholog" across a transfer.** The extract counted a seed as a one-to-one
  ortholog whenever it joined the gene at a speciation with no duplication between, even
  with a horizontal-transfer node on the way. For SCHPO cab4 it called all six seeds of
  `GO:0004140` one-to-one orthologs; four of them (the kinase-only proteins) are separated
  from cab4 by transfer nodes at 11-16% identity. Such seeds are now counted and named
  apart. 251 rows in 138 extracts changed, 34 of which had counted such a seed as
  one-to-one.
- **An ortholog call used against a review that disputes the placement.** For DROME mam
  and SCHPO cab4 the re-read removed the failure mode `WRONG_ORTHOLOG_OR_PARALOG` because
  the tree calls the seeds orthologs. Both reviews argue that the family or subfamily
  placement is itself the artefact, and the ortholog call is read from that placement. The
  mode is back on both, and the script no longer changes failure modes.

## Rows to re-review

`tree-evidence-candidates.yaml` lists 256 rows in three groups. None is a finding that
the verdict is wrong; each is a row where the verdict and the tree pull apart and someone
should look. The file is regenerated from the current reviews, so it grows as reviews are
merged and rows leave it as they are corrected. It held 233 rows when it was first built,
and the first twelve batches of the re-read below were planned from that list. The
committed list is of 2026-11-17, the second merge with main, and has not been rebuilt at
the later merges. It still names human SOD1 `GO:0005777`, whose verdict main changed on
2026-11-22.

| Group | Rows | Why it is listed |
|---|---:|---|
| PAINT loss on the path | 23 | PAINT has removed the term (IRD or IKR) between the node and the gene and not asserted it again below, so the cached IBA row is stale. We keep or refine 12 of these, which now raise `kept_under_paint_loss`. |
| Paralog claim without a duplication | 19 | Overruled as `WRONG_ORTHOLOG_OR_PARALOG`, but every seed joins the gene at a speciation and no duplication or transfer node lies between the node and the gene. In none of them is every seed a one-to-one ortholog. |
| Overruled although the gene is a seed | 214 | The gene's own experimental annotation is among the node's seeds. Either that annotation is disputed too (a seed-side error, as in the PseudoCAP sweep) or the verdict needs another look. |

Examples: yeast SSA1 to SSA4 are accepted for `GO:0042026` protein refolding while PAINT
carries an IRD for that term at the fungal node `PTN001065099` (2026-06-16), which lies on
their path as well as on that of SSB1, SSB2 and SSZ1. Either the loss is too broad or four
accepted rows are stale. SCHPO cab4 and yeast CAB4 are overruled as wrong paralogs where
every seed joins them at a speciation, four of the six across horizontal-transfer nodes.
Both reviews dispute the subfamily placement itself, so the rows are on the list as rows
to look at; the tree's relation is read from that placement and does not settle them.

When the list was first built, 1,689 overruled rows had an extract and 4 quoted it, and
392 node assessments in 219 family reviews disputed a placement, 6 of them citing a tree
listing. Now all 1,936 overruled rows have an extract and 232 quote it.

## The re-read

Between 2026-11-11 and 2026-11-16 every gene with a row on the candidate list, and every
disputed family node assessment, was read against the tree: by one agent working from a
dossier of the review's verdict next to the tree facts, checked by a second agent, and
then edited by script. The method, the plans and a record of every row are in
[tree-rereview](tree-rereview/README.md).

| | Rows read | Applied | Left for adjudication |
|---|---:|---:|---:|
| Gene reviews: the 12 batches that hold every candidate gene | 278 | 212, three of them by hand | 64, and 2 not read |
| Gene reviews: two further batches, as a pilot of the corrected rules | 47 | 41 | 6 |
| Gene reviews: sixteen more batches (`g015` to `g030`), read on 2026-12-22 | 359 | 300, 11 of them by hand | 42, and 17 not read |
| Gene reviews: twenty more batches (`g031` to `g050`), read on 2026-12-22 | 444 | 416, 26 of them by hand | 28 |
| Gene reviews: twelve more batches (`g051` to `g062`), read on 2026-12-22 and 2026-12-23 | 271 | 246, 22 of them by hand | 25 |
| Gene reviews: the last eleven batches (`g063` to `g073`), read on 2026-12-23 | 244 | 224, 19 of them by hand | 20 |
| Family reviews: every disputed node assessment without a tree listing | 386 | 295, three of them by hand | 91 |

An applied row quotes its own extract or listing in `supported_by` and says in its reason
what the tree shows. The script changed no verdict. 57 rows that had been applied were
changed on main before this work was merged with it, and were given up (26 at the first
merge, 2 at the second, 1 at the fourth, 1 at the sixth, 17 at the eighth, 3 at the
ninth, 4 at the eleventh, 3 at the thirteenth); 56 of them are counted here as left for
adjudication. The other, a PTHR11525 assessment given up at the ninth merge, got its tree
fact back by hand: main's text treats two terms alike that the tree files tell apart
(spo9 is itself a seed of FPP biosynthesis at the family root and no seed of the FPPS
activity there). Seventy-two more rows were given up after the work had landed, and are counted
as left for adjudication too: on 2026-12-05 four PTHR47737 assessments and one of
PTHR31793, which main's audit of bacterial L-carnitine catabolism had given the verdict
`UNRESOLVED`, on 2026-12-08 human POMC `GO:0001664`, which main's ligand project had
changed to `MODIFY`, and on 2026-12-22 PTHR11610 `GO:0004465` and the two assessments of
PTHR43489 at PTN001740130, in each of which main's family review now states the tree
facts itself and asks for the IBD to move (the two of PTHR43489 with the new verdict
`TOO_DEEP`), and on 2026-12-23 four rows of batches read the day before, which main's
re-reviews of two families had rewritten in the meantime: human LRIG1 `GO:0038023` (now
`KEEP_AS_NON_CORE`), human RPE65 `GO:0003834` (now `REMOVE`), and human LRIG2 and LRIG3
`GO:0038023`, where main's reason now states the tree facts itself. The fourteenth, on
2026-12-25, is the PTHR18968 assessment of `GO:0005948` at PTN000438758: main's review of
human HACL2 took SF166 out of the affected subfamilies and asks for an IRD at the
Eumetazoa node that holds HACL2. The other 58 were given up on 2027-01-02. Fifty-six of
them went when the rule was applied to two merges of main together: 48 gene rows and 8
family assessments that main's own passes over IBA rows had rewritten, nine of them with
a new verdict. In most of the rest main's reason now states the tree facts itself and,
where one stands against the verdict, answers it
([the account](tree-rereview/README.md#what-the-script-will-not-do)). The last two went at
a third merge later that day: human ARL6IP1 `GO:0005784` and `GO:0006613`, IBA rows that
the gene's refreshed annotation file no longer has and that main's new review of the gene
keeps as retired rows with the verdict `UNDECIDED`.
Eighty-two more rows that main changed keep the re-read's sentence, under main's new text:
five from the tenth merge, which another agent made, seven from the eleventh, two from
the twelfth, two from the thirteenth, and sixty-six after the work had landed: two on
2026-12-08 (human HSD17B12 and PTHR42940, in each of which main completed a truncated
UniProt quote), ten on 2026-12-22 (in four main changed only a quote, and in six it
added to the row beside the sentence), two on 2026-12-23 (human LRIG3 `GO:0007605`
and zebrafish rpe65a `GO:0003834`, to each of which main added quotes), two on
2026-12-25 (the PTHR18968 assessments of `GO:0050660` and `GO:0003984` at the family
root, where main wrote about human HACL2 beside the sentence) and fifty on 2027-01-02
(in 41 main left the reason alone and changed a quote or another field beside it, in
five it changed the reason around the sentence, and in four a summary or source note
that the re-read had corrected by hand went back into main's row). In most of
the others main had named the node for a PAINT loss, and the node is the clade the
sentence counts. Main's present text of every one of these rows, and of
24 rows main rewrote while they waited for a curator, has been read against the tree
file: the 82 kept rows agree with it; of the 149 that are main's, 146 state nothing that
bears on their verdict and that the tree file contradicts, and leave out no fact against
it, and 3 gene rows do not say that the gene is itself the only seed of its node
([the rule](tree-rereview/README.md#what-the-script-will-not-do)). The other three
waiting rows were corrected by hand and are applied: yeast SSZ1 `GO:0005886`, the one
text found to state something the data contradict, and two rows of yeast YAR1, which
still called an Opisthokont node a fungal node
([below](#mains-re-review-of-the-rows-marked-remove)). Sixteen of the
17 of the eighth merge are gene rows that main rewrote in its own re-review of every IBA
row marked `REMOVE` ([below](#mains-re-review-of-the-rows-marked-remove)). The three of
the ninth merge are family assessments: two reasons rewritten by a family review, and
one assessment given main's new verdict `TERM_SUPERSEDED`.

Review of the first batches found four things the script should not have done, and all
four were put right on 2026-11-16 and 2026-11-17, in the rows already applied and in the
script:

- **It quoted around adverse facts.** A row could be applied with quotes that left out the
  sentence saying the gene is inside the seed clade or shares its branch with seeds. 65
  applied rows in 52 reviews had done so; each now quotes that sentence too, and a reading
  that leaves one out is no longer applied. No reason among the 65 said the opposite of
  the sentence it had left out.
- **It changed failure modes.** On six rows it removed or added a failure mode as the
  reading proposed. Two of those changes were wrong (mam and cab4, above) and are undone;
  four were checked and kept. A reading that proposes a change of failure modes now goes to
  a curator.
- **It corrected a reason and left the same claim standing elsewhere in the row.** On five
  gene rows the claim the tree contradicts was in the summary or a source note as well
  (NDUFA9, SDHAF2 twice, TK2, ADH3; and HMOX2, whose source note called rat Hmox1 an
  ortholog and labelled it Hmox2), and on four family rows the corrected reason said that
  a subfamily listed as affected holds seeds of the assertion. Those fields now agree with
  the corrected reasons, and a reading whose contradicted claim is anywhere but the reason
  goes to a curator.
- **It let an edit reach a second row.** The mam failure-mode change reached a row the
  script had refused to edit, through a YAML block the two rows share. The editor now
  refuses a shared value from either side.

Two of the unread batches (`g013` and `g014`, 47 rows in 35 genes) were then run on the
corrected rules as a pilot, reader and verifier both on Opus. Every row whose extract has
a sentence against the verdict went to the verifier (32 of the 47), and every reading
quoted the sentences it had to. The verifier faulted 3 of the 36 readings it checked, each
for a fact stated wrongly in the sentence (a miscount, two facts run together, the wrong
seed named as the one on the gene's branch), and supplied the correction each time. One
reason was corrected: ARATH LCYB `GO:0005739` said the gene is outside the clade that
inherited the function, while two seeds share its branch. The script applied 46 rows and
left one for a curator, because its contradicted claim is also in the summary and a
source note: ARATH MNS1 `GO:0036503` said that no seed of the ERAD term lies in MNS1's own
branch, and human MAN1A1 does. The two batches took 622,000 agent tokens, 311,000 a
batch, against about 275,000 before the verifier was given every such row.

Review of the pilot asked why a statement that both agents had found false should stay in
a review because of what the script may rewrite. It should not. MNS1 was corrected by
hand in all three places, with the reason the verifier had checked. (Since the eighth
merge the MNS1 and LCYB rows are main's, rewritten in its own re-review; main's text says
that human MAN1A1 is a seed in MNS1's Golgi clade, and no longer puts LCYB outside the
seeded clade.) So were the two
family assessments of the same kind, PTHR10048 `GO:0005944` and PTHR16675 `GO:0002476`,
each of which listed as affected a subfamily with no leaf below the node; both were
checked against the release tree first, and the second against QuickGO (human HFE does
not carry the row). `finish` now names such rows, and `needs-curator.yaml` counts them
(`contradicted_and_left`, 0 today). That count covers a reading the verifier accepted
whole. A contradiction whose drafted correction the verifier faulted is counted apart
(`contradiction_disputed`, 33 today, below).

What the re-read leaves for a curator is in
[`needs-curator.yaml`](tree-rereview/needs-curator.yaml): the rows below, and the 945
applied rows on which the reader left a note, often about a verdict or failure mode that
no longer fits.

What the readers found in the gene rows of the first twelve batches, which were chosen as
the ones most likely to have a problem:

| Reading | Rows |
|---|---:|
| The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | 198 |
| The review states something about placement, relatedness or the seeds that the tree contradicts | 27 |
| The tree agrees with a placement argument | 26 |
| PAINT has itself removed the term on the path | 10 |
| A kept row under a PAINT loss (loss too broad 7, loss applies 6) | 13 |
| The verdict is not supported by the tree | 2 |
| Not read | 2 |

And in the family node assessments:

| Reading | Rows |
|---|---:|
| The tree agrees with the reviewer's argument about the node, its seeds or the subfamilies | 210 |
| The assessment rests on functional evidence the tree cannot settle | 115 |
| The assessment states something about the tree that the listing contradicts | 30 |
| The listing has no entry for the node or the term | 26 |
| The assessment is not supported by the tree | 5 |

Three things follow.

- **Most overrulings of an IBA are not arguments about the tree.** Seven in ten of the
  gene rows object to the term's scope, to the seed annotation itself, or to a missing
  domain, and the tree neither helps nor hurts them. For these the extract's use is to
  show that placement is not the issue, which several reviews had implied it was.
- **In about one gene row in eleven, and one family row in thirteen, the reader found a
  statement about the tree that the tree contradicts** (29 of 325 gene rows, 30 of 386
  family rows). Typical cases:
  a "paralog" that the tree makes a one-to-one ortholog, a "broad" node with five leaves,
  a seed list described from gene names, a subfamily named as affected that does not
  descend from the node. Counted from the run records after the thirteenth merge, 9 gene
  rows and 21 family rows carry a reason the script corrected after the verifier agreed
  with the correction, and three more were corrected by hand (DROME mam, and the two
  family assessments above). In 5 gene rows the verifier did not accept that the tree
  contradicts the review, and its own sentence was added to the reason instead; earlier
  versions of this page counted those five among the corrected reasons. The rest are
  among the rows left for a curator.
- **Family reviewers argue from the tree more than gene reviewers, and are mostly right.**
  More than half of the disputed node assessments make a placement argument that the tree
  bears out.

276 rows are left for adjudication, each with its reason in the run records: 91 where the
verifier did not accept the reading or its correction (among them 1 verdict the reader
found unsupported and 2 kept rows under a PAINT loss), 23 family rows whose node or term
is not in the listing (all read as `CANNOT_TELL`; the run records give them as "a row
that must be verified was not checked by the verifier", since the verifier was not asked
about a reading with nothing to check), 149 rows that changed on main after they were
read, 9 kept rows under a PAINT loss, and 4 family assessments the tree does not
support. Three gene rows of that kind, human DNAJC28 `GO:0001659`, human FBXO22
`GO:0048742` and worm dyn-1 `GO:0005874`, were applied by hand on 2027-01-02: the drafted
reason, for dyn-1 up to its conclusion, took the place of the statements the tree
contradicts, and the verdict, which neither the script nor the hand changes, is left to
a curator in the reason's own words. Nineteen gene rows were not read: for two the reader returned no entry, and 17
are the rows of `g029` that were not sent again after a safety classifier stopped the
reader (below). Of the 149
rows that changed on main, 128 had been applied and were not re-applied, and 21 were
already waiting for a curator when main rewrote them. All are marked `needs_new_reading`
in `needs-curator.yaml`: what their entries say describes the review as it was read, and
`main_text_read` says what main's present text was found to do with the tree file.

Thirty-three of the 91 are readings of a contradiction (30 gene rows, 3 family rows); seven more
were among them until main rewrote those rows (SCHPO mid1 and pom1, worm gpa-12, PTHR10202,
human GRB2, yeast CAB4 and ARG3). In most
of them the verifier accepted that the review states something the tree contradicts and
faulted the drafted correction: a clause that overstates, a second claim that is no
contradiction, a missing quote. No agreed text exists for these. Nine of them were also read
before the reader rules were corrected, and against extracts that have since been
regenerated, so the old drafts cannot simply be applied: they need a fresh reading under
the corrected rules. The 33 are the first rows a curator should look at. `needs-curator.yaml`
marks them `contradiction_disputed`.

Not yet read: 43 gene batches with no candidate row. 962 of their rows, in 651 genes,
are still overruled; main's re-review changed the verdict of the others. They still raise
`missing_tree_evidence`. So do 575 overruled rows in 374 genes that reviews merged on
main have added since the plan was made. 411 disputed node assessments are in the same
position: 391 in 204 families the plan does not cover, and 20 new ones in 12 families it
had read (as of the thirteenth merge, 2026-11-29). These have extracts and listings but are
in neither plan.

### Batches g015 to g030

Sixteen of the 59 batches with no candidate row were read on 2026-12-22, in runs of four
batches, on the rules of the pilot and with reader and verifier on Opus: 359 rows in 245
gene reviews.

| Reading | Rows |
|---|---:|
| The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | 198 |
| The tree agrees with a placement argument | 118 |
| The review states something about placement, relatedness or the seeds that the tree contradicts | 26 |
| Not read | 17 |

- **Rows no screen had picked out are contradicted by the tree almost as often.** In 26 of
  the 342 rows read, one in thirteen, the review states something about the tree that the
  tree contradicts; in the candidate batches it was one in ten. The tree agrees with a
  placement argument in a third of these rows (118), against one in ten there (26 of 276).
- **Most of the contradicted statements are labels, and the verdict does not rest on
  them.** A seed is named as another gene (mouse Tbk1 as Ikbke, mouse Nde1 and Ndel1 the
  other way round in three rows, rat cyclin E1 as a cyclin B, a *Mycobacterium* ceramidase
  as a second *Pseudomonas* one), a seed list leaves out a species (chicken TBX5 beside
  mouse Tbx5), or a node is given the wrong level (a family root at Eumetazoa called the
  bilaterian node, a Eumetazoa node called an insect node, a descendant called a sibling).
  Such a label was written from gene names or from memory, and the extract reads it off
  the tree.
- **In a few the label carried the argument.** DROME CycA `GO:0005815` was overruled
  because the association with the microtubule organizing center is "a B-type cyclin
  feature", while three of the seven
  seeds share CycA's own branch and one of them sits in the cyclin A subfamily. DROME
  Rheb `GO:0005886` was overruled because the plasma membrane seeds are "Ras, Ral and Rap
  GTPases", while one seed is yeast RHB1, a one-to-one ortholog of Rheb. DROME park
  `GO:0000151` was overruled because complex membership is "an Ariadne-clade property",
  while C. elegans pdr-1, a one-to-one ortholog of parkin, and human PRKN are seeds too.
  DROME SAK `GO:0005634` was called over-propagated to the Plk4 subclade, while mouse
  Plk4 is itself a seed on SAK's branch. The corrected reasons say so and keep the
  review's verdict, which now rests on the evidence for the fly protein alone. These four
  are the rows of these batches a curator should look at first; each is in the work list
  with the reader's note.
- **Twenty of the 26 are corrected.** The script corrected seven reasons. Thirteen rows
  it left, because the claim was also in the summary or a source note, and those were
  corrected by hand after a check of each fact against the release tree, and of seed
  names against UniProt ([the rule](tree-rereview/README.md#what-the-script-will-not-do)).
  The verifier faulted the other six readings or their drafted corrections; they are
  counted with the disputed contradictions above.
- **The verifier earned its place again.** It checked 206 of the 342 readings and faulted
  27. Ten of those rows were applied with the sentence it corrected, and 17 are left for
  a curator.
- **One batch was not read whole.** The reader's answer for `g029` was stopped by a safety
  classifier before any reading was returned. The batch holds four poplar genes, ten
  *Pseudomonas aeruginosa* genes and one *Salmonella* gene; which of them the classifier
  objected to is not known. The four plant genes were read again on their own and applied
  (6 rows). The 17 rows of the bacterial genes were not sent again, and are recorded as
  not read.

A run of four batches took about 1.2 million agent tokens, some 300,000 a batch, as in
the pilot.

### Batches g031 to g050

Twenty more batches were read on 2026-12-22 in the same way: 444 rows in 319 genes of
*S. pombe*, sea urchin, three bacteria and human.

| Reading | Rows |
|---|---:|
| The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | 254 |
| The tree agrees with a placement argument | 145 |
| The review states something about placement, relatedness or the seeds that the tree contradicts | 43 |
| The tree does not support the verdict | 2 |

- **The rates hold.** In 43 of the 444 rows, one in ten, the review states something
  about the tree that the tree contradicts, and the tree agrees with a placement
  argument in a third (145).
- **Thirty-five of the 43 are corrected.** The script corrected eleven reasons.
  Twenty-four rows it left, because the claim was also in the summary or a source note,
  and those were corrected by hand after a check of each fact against the release tree,
  and of seed names against UniProt
  ([the rule](tree-rereview/README.md#what-the-script-will-not-do), with the list). In
  one row the verifier did not accept the contradiction and its own sentence was added
  instead; it faulted the other seven readings or their drafted corrections, which are
  counted with the disputed contradictions above.
- **In eleven of the 24 the label carried the argument.** *S. pombe* ggt1 and ggt2
  `GO:0005886` were overruled because the plasma membrane is where animal
  gamma-glutamyltransferases sit, while one of the five seeds is Arabidopsis GGT2; hxk1
  and hxk2 `GO:0032473` because the location is a mammalian feature, while one of the
  two seeds is a *Brassica* hexokinase. Human CYP27B1 `GO:0042369` was said to be
  inferred from family members with the activity of CYP24A1, while both seeds are rodent
  Cyp27b1, one-to-one orthologs; human GPHN `GO:0007529` to derive from phenotypes in
  other lineages, while the only seed is mouse gephyrin. Human RSAD1 `GO:0006779` set a
  HemW clade apart from the HemN proteins behind the node, while two of the four seeds
  are HemW proteins of RSAD1's own subfamily. The others are *S. pombe* rqh1
  `GO:0005737`, sea urchin Gcm `GO:0042063`, and human DNAJB4 `GO:0000122` and FGF7
  `GO:0022008`. The corrected rows say what the seeds are and keep the review's verdict,
  which now rests on the evidence for the gene itself. These eleven are the rows of
  these batches a curator should look at first; each is in the work list with the
  reader's note.
- **Checking a name finds other wrong names.** The check of seed names against UniProt
  found seed labels the wrong way round in four reviews: the two yeast seeds of human
  ABHD2, mouse Fbxo2 and Fbxo6 in human FBXO17, mouse Jak1 called Jak2 in human JAK3,
  and mouse Mtch2 called Mtch1 in human MTCH1. In ABHD2 and FBXO17 the same labels stood
  in other rows of the review and were corrected there too.
- **The verifier.** It checked 270 of the 444 readings and faulted 39. Nineteen of those
  rows were applied with the sentence it corrected, and 20 are left for a curator.
- **Main moved while the batches were read.** Its re-reviews of two families changed
  five rows of these batches. Four were given up at the merge and one, human LRIG3
  `GO:0007605`, keeps the corrected reason under main's row (above).

A run of four batches again took about 1.2 million agent tokens.

### Batches g051 to g062

Twelve more batches were read on 2026-12-22 and 2026-12-23 in the same way: 271 rows in
170 genes of human, mouse, rat and *C. elegans*.

| Reading | Rows |
|---|---:|
| The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | 157 |
| The tree agrees with a placement argument | 81 |
| The review states something about placement, relatedness or the seeds that the tree contradicts | 33 |

- **The rates hold again.** In 33 of the 271 rows, one in eight, the review states
  something about the tree that the tree contradicts, and the tree agrees with a
  placement argument in three in ten (81).
- **Twenty-seven of the 33 are corrected.** The script corrected five reasons.
  Twenty-two rows it left, because the claim was also in the summary or a source note or
  the row had no reason, and those were corrected by hand after a check of each fact
  against the release tree, and of seed names against UniProt
  ([the rule](tree-rereview/README.md#what-the-script-will-not-do), with the list). The
  verifier faulted the other six readings or their drafted corrections, which are
  counted with the disputed contradictions above.
- **In thirteen of the 22 the label carried the argument.** Four *C. elegans* receptor
  guanylyl cyclases (daf-11, gcy-8, gcy-18 and gcy-23, `GO:0001653`) were overruled
  because receiving a peptide is a property of the natriuretic peptide receptors NPR-A
  and NPR-B, while two of the five seeds are other receptor cyclases, rat Gucy2d and
  Drosophila Gyc76C, each with experimental evidence for the term or a descendant of
  it. Worm dyf-5 `GO:0005634` was said to take a nuclear location from canonical MAP
  kinases and not from the MAK/RCK kinases it belongs to, while human and mouse MAK and
  CILK1 are among the seeds and share its branch. Mouse Cftr `GO:0016323` was overruled
  as a transfer from ABCC4, while the fourth seed is rat Cftr, a one-to-one ortholog;
  rat Syt4 `GO:0005886` as a transfer from other synaptotagmins, while mouse and
  Drosophila Syt4 are seeds; human WEE1 `GO:0005737` as a transfer from other family
  members, while mouse Wee1 is a seed. The others are human TUSC3 `GO:1903830`, rat
  Arrb1 `GO:0007600`, and worm bag-1 `GO:0005634`, drp-1 `GO:0005874` and nhr-49
  `GO:0030154`. The corrected rows say what the seeds are and keep the review's verdict
  and failure modes. In several the failure mode the review chose, a wrong ortholog or
  a divergence from the seeded group, has lost its argument, and the run record says so.
  These thirteen are the rows of these batches a curator should look at first.
- **Checking a name again finds wrong names.** A seed the review called an Arabidopsis
  protein is a human USP17-like protein (human USP36 `GO:0042981`), and two seeds called
  rat and human are chicken PCK1 and PCK2 (mouse Pck1 `GO:0070365`). A family id that
  the tree does not bear out is the one UniProt cross-references for the gene (human
  TBC1D14), as it was for BACSU ymfI. The one seed of worm nhr-49 `GO:0030154` that
  resolves to no leaf of the release tree is zebrafish hnf4a, by UniProt's
  cross-reference of the ZFIN id.
- **The verifier.** It checked 184 of the 271 readings and faulted 22. Nine of those
  rows were applied with the sentence it corrected, and 13 are left for a curator.
- **An interruption.** The account's usage limit stopped three verifiers of `g056` to
  `g058` on 2026-12-22. They ran again the next day from the readers' recorded answers,
  against dossiers regenerated and compared byte for byte with the ones the readers saw.

### Batches g063 to g073

The last eleven batches of the plan were read on 2026-12-23 in the same way: 244 rows in
159 genes, 37 of *C. elegans* and 122 of budding yeast. With them every gene batch of
the plan has been read.

| Reading | Rows |
|---|---:|
| The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | 150 |
| The tree agrees with a placement argument | 70 |
| The review states something about placement, relatedness or the seeds that the tree contradicts | 24 |

- **The rates hold to the end.** In 24 of the 244 rows, one in ten, the review states
  something about the tree that the tree contradicts, and the tree agrees with a
  placement argument in nearly three in ten (70).
- **Eighteen of the 24 are corrected.** The script corrected one reason. Seventeen rows
  it left, because the claim was also in the summary or a source note or the row had no
  reason, and those were corrected by hand after a check of each fact against the
  release tree, and of seed names against UniProt
  ([the rule](tree-rereview/README.md#what-the-script-will-not-do), with the list). The
  verifier faulted the other six readings or their drafted corrections, which are
  counted with the disputed contradictions above.
- **In ten of the 17 the corrected seeds bear on the argument.** Six reviews had set the
  gene apart from the seeds while an ortholog of the gene is one of them. Mouse Rab3a
  is a seed for the endosome term that worm rab-3 `GO:0005768` called foreign to the
  Rab3 clade; yeast RHB1, in the gene's own subfamily, is a plasma-membrane seed of
  worm rheb-1 `GO:0005886`; human SLC18A3, the vesicular acetylcholine transporter and
  the one-to-one ortholog, is a seed of the monoamine antiporter term of worm unc-17
  `GO:0015311`; fission yeast arg82, also one-to-one, is a cytoplasm seed of yeast ARG82
  `GO:0005737`; the three seeds of yeast ICL1 `GO:0005777` are fungal one-to-one
  orthologs, where the review named plant and fungal enzymes; and three of the five
  seeds of yeast URH1 `GO:0008477` share the gene's own branch. In four the seed the
  review argued from is not the seed. Yeast CLB2 `GO:0007089` rests on fission yeast
  cig2 and not on cdc13, and yeast MSI1 `GO:0070210` on fission yeast prw1 and not on
  Ume1; yeast CLB5 `GO:0005815` has a G1/S cyclin among seeds the review called mitotic;
  and the mouse seed of yeast IDP2 `GO:0005739` is Idh1, the cytoplasmic isozyme by
  name, with an experimental mitochondrion annotation of its own. The corrected rows
  say what the seeds are and keep the review's verdict and failure modes, and each run
  record says for a curator what the correction does to the argument. These ten are
  the rows of these batches a curator should look at first.
- **Checking a name again finds wrong names.** The rat seed that the yeast CLB5 review
  called a cyclin B is cyclin E1. The cdc13 that the yeast CLB2 review named as the one
  seed is not a seed; the seed is cig2, its paralog by the tree. The Rab10 proteins that the worm rab-3
  review listed among the node's members lie outside the node. The source entry of
  worm sma-6 `GO:0007399` named the family root where the row's node is a Bilateria
  node. The *Candida albicans* seed of yeast ICL1 is filed in the release tree under an
  accession UniProt has since deleted, so the correction names it by its CGD id.
- **The verifier.** It checked 164 of the 244 readings and faulted 26. Eight of those
  rows were applied with the sentence it corrected, and 18 were left for a curator. Two
  of the 18, of yeast YAR1, have since been corrected by hand as the verifier had
  prescribed ([below](#mains-re-review-of-the-rows-marked-remove)).

### Main's re-review of the rows marked REMOVE

While this work was in review, main ran a re-review of its own
([rereview-2026-11-21](rereview-2026-11-21/README.md)): every IBA row with the verdict
`REMOVE`, 788 rows in 561 gene reviews, judged against the PAINT tree with its own
inventory and tree view. It kept `REMOVE` on 711, 53 of them rows that PAINT no longer
propagates, and changed the verdict of 77. The two pieces of work overlap and do not
replace each other:

- **Rows both touched.** Sixteen gene rows that had been applied here were rewritten
  there, and five rows that were waiting for a curator here were rewritten too. All are
  main's rows now. Three of the sixteen had carried a statement that the tree contradicts
  and had been corrected here (LCYB, MNS1, NDUFA9); main's text does not make those
  statements.
- **Rows only main read.** Its rows state the tree facts in the reason and do not quote
  the extract, so `missing_tree_evidence` still fires on them. Of the 1,698 overruled gene
  rows this re-read has not read, main has judged 654 against the tree: 605 it upheld as
  `REMOVE` and 49 it moved to `MARK_AS_OVER_ANNOTATED`. The other 1,044 had then been read
  against the tree by nobody: 1,035 `MARK_AS_OVER_ANNOTATED` rows, and 9 `REMOVE` rows
  newer than main's inventory. Batches `g015` to `g073` have since read 1,301 rows, 850 of
  them `MARK_AS_OVER_ANNOTATED`.
- **Rows only this re-read covers.** `MARK_AS_OVER_ANNOTATED` rows, the family node
  assessments, the quotes of adverse sentences, and the checks.
- **A verdict changed on something the extract does not say.** In December main went
  through the `REMOVE` rows of its yeast reviews again with the extracts (pull request
  9572), wrote what each extract shows into the reason and quoted its summary. Twelve of
  those rows were waiting for a curator here, and eleven of the new texts agree with
  their extracts. In two of the eleven, of yeast YAR1, one word stood against the
  paragraph main had added (a fungal node, for a node at Opisthokonts with 2 animal
  leaves among its 53); it was corrected by hand as the first reading's verifier had
  prescribed, and the rows are applied. The twelfth, yeast SSZ1 `GO:0005886`, had been changed from `REMOVE` to
  `MARK_AS_OVER_ANNOTATED` because the extract shows no PAINT loss on the path, which
  the text took to mean that the placement is live. An extract describes the GOA row and
  records losses on the path; whether PAINT still makes the assertion is in the family's
  PAINT slice ([Limits](#limits)). That slice has no plasma membrane row at the node,
  QuickGO has no such annotation from it on any gene product, and the re-review above had
  upheld this removal as one of the 53 rows PAINT no longer propagates. The statements
  were corrected by hand on 2026-12-25, with the slice quoted; the verdict is main's and
  is left to a curator. Of the other 52 such rows, 51 still carry `REMOVE` and one no
  longer has an IBA row.

Whether a row main upheld should also quote its extract, or whether the check should
accept main's batch record as the tree evidence, is not decided here.

The readers of the candidate gene batches and of the first four family batches ran on the
session's model; the remaining family batches, the pilot and batches `g015` to `g073` ran on Opus. A trial of a smaller model as reader on
two batches gave the same reading on 38 of 43 rows but missed four of the five rows where
the review contradicts the tree, so it is not used.

### Residue arguments without a residue claim

The pilot met four rows overruled as `PSEUDO_OR_SUBACTIVITY_LOSS` with nothing in
`residue_claims` (ARATH CRY1 `GO:0003904`, and GID1A, GID1B and GID1C `GO:0016787`).
Counted over every gene review on 2026-11-29, with or without an extract: 179 rows in 100
reviews use the failure mode; 47 state residue claims, 16 say why the argument is not a
point-residue question, 9 are not overruled and so are not asked, and **107 rows in 68
reviews** raise `missing_residue_evidence` (85 `REMOVE`, 22 `MARK_AS_OVER_ANNOTATED`; 73
of them IBA rows). On 2026-11-18 it was 97 rows in 63 reviews; the difference came with
reviews merged on main. They are listed in
[`residue-evidence-backlog.yaml`](residue-evidence-backlog.yaml). For 5 of them the
gene's extract already reads the family's curated sites off the alignment. These are
rows as their reviews wrote them; the re-read notes them and changes none.

## Reproduce

```bash
just fetch-panther-release                                      # once per machine
uv run python projects/IBA_REVIEW/tree_evidence.py              # tree-evidence-rows.tsv.gz
uv run python projects/IBA_REVIEW/tree_evidence.py --summary    # the tables above
uv run python projects/IBA_REVIEW/tree_evidence.py --candidates # tree-evidence-candidates.yaml
uv run python projects/IBA_REVIEW/tree_evidence.py --seed-lists # GOA seed lists against the PAINT slices
uv run python projects/IBA_REVIEW/tree_evidence.py --residue-backlog  # residue-evidence-backlog.yaml (no database needed)
```

The census of 2026-11-09 was a one-off count of committed artifacts and is not
regenerated by these commands.

## Limits

- The tree is PANTHER's reconciliation and can be wrong. A horizontal-transfer node says
  one of its branches was transferred, not which, so transfers are counted and not
  interpreted.
- "Ortholog" and "paralog" are read from the event where two leaves join. An ortholog
  with duplications since the split is an ortholog of a whole group of later paralogs,
  which is why the tables separate one-to-one orthologs. An ortholog with a
  horizontal-transfer node between it and the gene is not one-to-one either. And every
  such relation is read from the family and subfamily PANTHER placed the gene in: it does
  not answer a review that disputes that placement.
- PAINT losses are read from a family's local PAINT slice. Rows in a family without one
  carry no loss information, so the loss counts here are over the families with a slice.
- Identity and coverage are over the family model's columns. A domain the model does not
  cover is invisible.
- A seed list in a cached GOA row is a snapshot and can lag PAINT. Of the 24,133 placed
  rows whose family has a local PAINT slice, 23,514 still have an IBD row for the same
  node and term in the slice. On those the two seed lists are the same on 87.0%, differ by
  one seed on 8.7%, by two on 1.8% and by three or more on 2.5%. The other 619 rows have no
  IBD row for that node and term in the slice: PAINT has since moved or removed the
  assertion. The extract describes the seeds of the GOA row, which is what the review is
  reviewing. For Cds1 the slice of 2026-08-28 lists fly `FBgn0031148` and MYCTU `P9WP51`
  where the GOA row lists E. coli CysK and CysM; the count is 19 either way.
- Genes outside PANTHER's reference proteomes are not leaves of any tree. TreeGrafter
  rows for such genes are not covered here; see [TREEGRAFTER](../TREEGRAFTER.md).
