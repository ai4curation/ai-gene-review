# Re-reading overruled IBA rows with the tree

[← tree and alignment evidence](../tree-evidence.md)

A review that marks an IBA row `REMOVE` or `MARK_AS_OVER_ANNOTATED` argues with a PAINT
curator's placement of a term on a tree node. Until 2026-11 almost none of those verdicts
was made with the tree in view ([tree-evidence.md](../tree-evidence.md)). This folder is
the re-read: every such row, read again next to what the gene's tree extract
(`GENE-phylo.yaml`) says about it.

## Scope

`plan.yaml` is the frozen work list for gene reviews: 1,699 rows in 1,180 genes, in 73
batches of about 24 rows, which is what one agent reads in one go. Genes with a row on the
candidate list ([`tree-evidence-candidates.yaml`](../tree-evidence-candidates.yaml)) come
first.

- 1,686 rows are IBA rows with an overruling verdict that are still in the gene's GOA
  file and do not yet quote the extract.
- 13 rows are kept or refined although PAINT has removed the term on the path to the
  gene. They need a decision about the loss, not a quote, and are read but never edited
  by the script.

`plan-families.yaml` is the work list for family reviews: 386 node assessments in 218
families that dispute a PAINT placement (`TOO_DEEP`, `WRONG_NODE`, `NEEDS_PRUNING`,
`LOSS_CONTRADICTED`, `LOSS_TOO_BROAD`) without citing a tree listing, in 18 batches. They
are read against the family's node listing (`<PTHR>-tree-nodes.yaml`) in the same way,
with two additions from the release tree: where each seed sits, and how many leaves of
each subfamily the review names as affected lie below the node.

## Status (2027-01-02)

| | Batches | Rows read | Applied | Left for adjudication |
|---|---:|---:|---:|---:|
| Gene reviews, candidate genes (`g001` to `g012`) | 12 of 73 | 278 | 212, three of them by hand | 64, and 2 not read |
| Gene reviews, pilot of the corrected rules (`g013`, `g014`) | 2 of 73 | 47 | 41 | 6 |
| Gene reviews, the next sixteen batches (`g015` to `g030`) | 16 of 73 | 359 | 300, 11 of them by hand | 42, and 17 not read |
| Gene reviews, twenty more batches (`g031` to `g050`) | 20 of 73 | 444 | 416, 26 of them by hand | 28 |
| Gene reviews, twelve more batches (`g051` to `g062`) | 12 of 73 | 271 | 246, 22 of them by hand | 25 |
| Gene reviews, the last eleven batches (`g063` to `g073`) | 11 of 73 | 244 | 224, 19 of them by hand | 20 |
| Family reviews (`f001` to `f018`) | 18 of 18 | 386 | 295, three of them by hand | 91 |

`tree_rereview.py status` prints the current counts. Results and what they show are in
[tree-evidence.md](../tree-evidence.md#the-re-read). What is left for a curator is in
[`needs-curator.yaml`](needs-curator.yaml).

The re-read landed on main on 2026-12-01. Main has since changed 55 of the rows applied
by then, which is why 23 of them are no longer applied: 17 family rows and six gene
rows (see "A row main changed after it was read", below). The other 32 keep the
re-read's sentence. Three rows that were waiting for a curator are applied by hand since
2026-12-25, after main had rewritten them: yeast SSZ1 `GO:0005886`, where main had
changed the verdict on a statement about PAINT that the PAINT data contradict, and two
rows of yeast YAR1, where one word about the node was still wrong (below).

Batches `g015` to `g030` were read on 2026-12-22, reader and verifier both on Opus, in
runs of four batches. Of their 359 rows, 198 rest on something the tree cannot settle,
in 118 the tree agrees with the review's placement argument, and in 26 the review states
something the tree contradicts. Twenty of those 26 are corrected, 13 of them by hand
(below), and the verifier faulted the other six readings. In `g029` the reader's answer
for the whole batch was stopped by a safety classifier. The batch's four plant genes
were then read on their own (6 rows); the 17 rows of its ten *Pseudomonas aeruginosa*
genes and one *Salmonella* gene were not sent again and are recorded as `not_read`.

Batches `g031` to `g050` were read on 2026-12-22 in the same way. Of their 444 rows, 254
rest on something the tree cannot settle, in 145 the tree agrees with the review's
placement argument, in 43 the review states something the tree contradicts, and in 2 the
reader found that the tree does not support the verdict. Thirty-five of the 43 are
corrected, 24 of them by hand (below). In one the verifier did not accept the
contradiction and its own sentence was added instead, and it faulted the other seven
readings. While these batches were being read, main re-reviewed two families that hold
four of their genes; four applied rows were given up to it at the merge of 2026-12-23
(below), which is why 418 rows were applied then and not 422.

Batches `g051` to `g062` were read on 2026-12-22 and 2026-12-23 in the same way. Of
their 271 rows, 157 rest on something the tree cannot settle, in 81 the tree agrees with
the review's placement argument, and in 33 the review states something the tree
contradicts. Twenty-seven of the 33 are corrected, 22 of them by hand (below), and the
verifier faulted the other six readings.

Batches `g063` to `g073`, the last of the plan, were read on 2026-12-23 in the same way.
Of their 244 rows, 150 rest on something the tree cannot settle, in 70 the tree agrees
with the review's placement argument, and in 24 the review states something the tree
contradicts. Eighteen of the 24 are corrected, 17 of them by hand (below), and the
verifier faulted the other six readings. Two more rows of these batches, of yeast YAR1,
were corrected by hand on 2026-12-25 (below).

On 2027-01-02 the rule for rows that main changed was applied to two merges of main
(below). It gave up 56 applied rows: five of `g001` to `g012`, 25 of `g015` to `g030`,
two of `g031` to `g050`, twelve of `g051` to `g062`, four of `g063` to `g073`, and eight
family rows. Two of the 25 had been corrected by hand. On the same day the two rows of
`g031` to `g050` whose verdict the reader had found unsupported were applied by hand,
after the review of this work asked for it: human DNAJC28 `GO:0001659` and FBXO22
`GO:0048742`. In each the only seed is a one-to-one ortholog of the gene, where the row
spoke of distantly related family members and a broad family node (DNAJC28) or of an
over-propagated inference (FBXO22). The reason the reader drafted and the verifier
checked took the place of those statements, with the extract quoted. No verdict was
changed: each reason says that the verdict is left as it was given and what is left to a
curator, and the record's `correction` names the verdict the reader proposed. That is
why the range still showed 418 applied rows, 26 of them by hand. The third row of this
kind, worm dyn-1 `GO:0005874` of `g010`, was first left with the curator: its drafted
reason ends by saying that the row cannot be called an over-annotation until the worm
annotation behind the gene's own seed has been read, and the hand does not change a
verdict. The next review of this work pointed out that the row's false statements can be
corrected without that conclusion: the row said that no C. elegans study places DYN-1 on
microtubules and that the transfer traces to the purification of mammalian dynamin,
while dyn-1 is itself one of the three seeds of the term, with human DNM2 and
Arabidopsis DRP1A. The row was applied by hand later that day: the drafted
reason up to its conclusion, a summary and a source note that no longer make the two
statements, and the extract quoted. The verdict, root cause and failure mode are
untouched. In place of the draft's conclusion the reason says what the review leaves
open: the gene's annotation file has one experimental row under microtubule, on spindle
microtubule (`GO:0005876`, IDA, PMID:12498685), and the review leaves that row undecided
because the cached abstract gives the spindle result for mammalian cells. The source
note had been in a block shared with the row on microtubule binding (`GO:0008017`),
which keeps the old text in a copy of its own. Four smaller corrections were made by hand
on that day after the first of the two reviews. Yeast SSZ1 `GO:0005886` now says in its reason that
removing the row as stale is open again. The summary of the IEA row of human CYP27B1
`GO:0042369` names its source, a projection from the mouse ortholog. The source note of
the kept row human MC4R `GO:0007189` names the nine seeds as they are, seven
melanocortin receptors and two other receptors. Yeast ARG82 `GO:0005737` lists the paper
behind its one seed and quotes it for the kind of evidence it is, a localization screen
of the fission yeast proteome; the abstract cannot show the result for arg82 itself. The
five family reviews that quoted their node listing without listing it under `references`
now have a `references` list (PTHR11022, PTHR11058, PTHR11432, PTHR22773, PTHR43507).
After the second review the summary of human FBXO22 `GO:0048742` names the single seed,
the mouse one-to-one ortholog, as its reason already did.

Later on 2027-01-02 another agent merged main a third time, after main's new review of
human ARL6IP1 conflicted with this work. Two more applied rows of `g031` to `g050` were
given up, ARL6IP1 `GO:0005784` and `GO:0006613` (below), which leaves that range with 416
applied rows.

Every gene batch of the plan has now been read. The 19 rows recorded as `not_read` are
the only rows of the plan no reader has judged: one each in `g005` and `g009`, for which
the reader returned no entry, and the 17 bacterial rows of `g029`. Since
the plans were made, reviews merged on main have added 575 overruled IBA rows in 374
genes and 411 disputed node assessments: 391 in 204 families the plan does not cover, and
20 new ones in 12 families it had read (as of the thirteenth merge, 2026-11-29). Those have
extracts and listings, and are not in either plan; `plan` makes a plan once and does not
extend it, so they need batches of their own.

Main has also re-reviewed every IBA row marked `REMOVE` against the PAINT tree
([rereview-2026-11-21](../rereview-2026-11-21/README.md)). It judged 654 of the 1,698
unread gene rows; the other 1,044, nearly all `MARK_AS_OVER_ANNOTATED`, had then been
read against the tree by nobody. Batches `g015` to `g073` have since read 1,301 rows, 850
of them `MARK_AS_OVER_ANNOTATED`.

The plan is fixed in its batches, not in its rows. A batch names genes or families; its
rows are looked up when the batch is read, so a review that another change has edited in
the meantime brings its rows as they then are, and the counts above can drift from the
totals in `plan.yaml`. Making a record again for a batch that has been applied would
leave out its applied rows, which no longer need reading, so a batch is recorded once.

## Method

One batch at a time:

1. **Dossier.** `tree_rereview.py dossier` writes, for every row, the review's verdict,
   summary, reason, `propagation_review`, existing support and the other rows of the same
   review on the same term, next to the extract's facts for that row: where the PAINT node
   sits, where the gene sits, each seed with its relation to the gene and its identity in
   the family alignment, PAINT losses on the path, and the extract's summary by numbered
   sentence. Under the summary it names the sentences that stand against the verdict
   (`MUST QUOTE AND ADDRESS`).
2. **Reading.** An agent reads the dossier, and nothing else, and returns one reading per
   row (below), the summary sentences to quote, and one or two sentences on what the tree
   shows. It edits nothing. The instructions it works from are in
   [`workflows/`](workflows/).
3. **Verification.** A second agent tries to fault the first: every correction, every row
   on the candidate list, every row whose tree file has a sentence that stands against the
   verdict, and one in four of the rest. It checks the reading against the
   definitions and every fact in the sentence against the dossier. Where it faults a
   reading that only needs another reading, quote or sentence, it supplies the corrected
   one, which is then used whole; such a row is recorded with `verifier.agrees: false` and
   `outcome_detail: applied as corrected by the verifier`.
4. **Applying.** `tree_rereview.py apply` makes the edits from this one checkout:
   - quotes are assembled from the extract's own sentences and checked verbatim, so an
     agent never types a quote;
   - each edit changes the text of one row
     (`src/ai_gene_review/tools/review_row_edit.py`) and is refused if the reloaded file
     differs from the original by anything but the edit;
   - the review is validated afterwards and put back as it was if it no longer validates;
   - a history record is scaffolded for every review that changed, and checked against
     the history schema.

| Reading | Meaning | What the script does |
|---|---|---|
| `SUPPORTS` | The verdict argues about placement and the tree agrees | Quote the row; add the sentence to the reason |
| `NOT_A_TREE_ARGUMENT` | The verdict rests on something the tree cannot settle, and the tree contradicts nothing the review says | Quote the row; add the sentence |
| `PAINT_ALREADY_REMOVED` | PAINT has itself removed the term on the path; the cached row is stale | Quote the row, including the loss; add the sentence |
| `REASON_CONTRADICTED` | The review says something about placement, relatedness or the seeds that the tree contradicts, but the verdict stands on other stated grounds | If the verifier agrees and the claim is in the reason only: quote the row and replace the reason with the corrected one |
| `VERDICT_UNSUPPORTED` | The tree contradicts the argument the verdict depends on | Nothing. Listed for adjudication |
| `LOSS_APPLIES`, `LOSS_TOO_BROAD` | For the 13 kept rows under a PAINT loss | Nothing. Listed for adjudication |
| `CANNOT_TELL` | The dossier is not enough | Nothing. Listed for adjudication |

### What the script will not do

An edit is a quote plus a sentence, or a quote plus a corrected reason. Everything else
is left for a curator, with the reason in the run record:

- **No verdict is changed, and no failure mode.** A reading may propose either; the row
  then goes to adjudication. Six rows of the first batches had failure modes changed by
  the script before this rule. All six were checked by hand: two were put back (`DROME/mam`,
  `SCHPO/cab4`) and four were kept.
- **A contradicted claim outside the reason is not half-corrected.** The script rewrites
  `reason` (`assessment_reason` in a family review) and nothing else. When the claim the
  tree contradicts is also in the summary, in a failure mode, in a source note or in
  `affected_subfamilies`, rewriting the reason alone would leave the row contradicting
  itself, so the row is left alone. A row with no reason at all is left alone too.
  **Such a row is then corrected by hand before its batch is pushed.** The verifier
  accepted the reading whole, drafted correction included, so the review states something
  both agents found false, and what the script may rewrite does not decide whether that
  statement stays. `finish` names these rows, `needs-curator.yaml` marks them
  `contradicted_and_left` and counts them (0 today), and the run record's `correction`
  says what was done. Seventy-nine rows in all, each checked against the release tree before
  the edit: ARATH MNS1 `GO:0036503`, the family assessments PTHR10048 `GO:0005944` and
  PTHR16675 `GO:0002476`, thirteen rows of `g015` to `g030`, 24 rows of `g031` to
  `g050`, 22 rows of `g051` to `g062` and 17 rows of `g063` to `g073`. In nine of the thirteen
  the review had a wrong label for the node or for a seed, and the verdict does not rest
  on it: a family root at Eumetazoa called the bilaterian node (DROME BNIP3
  `GO:0043065` and `GO:0043653`), a node below the root called the family root (DROME
  loqs `GO:0005634`, HORSE CH25H `GO:0000254`), a Eumetazoa node called an insect node
  (DROME NtR `GO:0007271`), mouse Nde1 and Ndel1 named the other way round (DROME nudE
  `GO:0005813` and `GO:0007020`, EMENI nudE `GO:0007020`), and a *Mycobacterium* seed
  called a second *Pseudomonas* one (DANRE asah2 `GO:0042759`). In DANRE naa50
  `GO:0061733` the review named the wrong node and only one of the two seeds. In the other
  three the review had argued that the seeds are relatives of another kind, and one seed
  on the gene's own branch says otherwise: DROME CycA `GO:0005815` (a seed in the cyclin
  A subfamily), DROME Rheb `GO:0005886` (yeast RHB1, a one-to-one ortholog) and DROME
  park `GO:0000151` (C. elegans pdr-1, a one-to-one ortholog, and human PRKN). Their
  verdicts are unchanged and now rest on the evidence for the gene itself; each has a
  reader's note in the work list asking a curator to look at the seed. Seed names were
  checked against the leaf ids of the release tree and UniProt. Where the same wrong label
  stood in other rows of the same
  review (BNIP3, nudE, CycA), it was corrected there too, and `correction` says so.
  Of the 24 rows of `g031` to `g050`, seven had a wrong description of the node, and the
  verdict does not rest on it: a duplication node older than the common ancestor of archaea and
  eukaryotes called an Opisthokonta node (SCHPO oar2 `GO:0048038`), a Unikonts node called the family root
  (human ABHD2 `GO:0051793`), a node one step below the root called the root (human
  FIBCD1 `GO:0031012`), a family root at Eumetazoa called the vertebrate clade (human
  GNMT `GO:0006111`), a Eutheria node of one subfamily called the ancestral node of the
  family (human GSDMD `GO:0072559`), a node of 26 GPCR subfamilies called the
  melanocortin receptor node (human MC4R `GO:0005737`), and two seeds in one branch of
  the node said to sit in two (human ASB2 `GO:0005634`). In six the seeds were named or
  related wrongly: SCHPO elo2 `GO:0034625` (a seed list written from gene names), human
  ACTR10 `GO:0005634` (one seed is an ortholog across later duplications), human FBXO17
  `GO:0036503` (the two seeds form no branch apart from FBXO17), human IRAK4
  `GO:0005634` (four of the seven seeds are haspin kinases), human JAK3 `GO:0005131`
  (mouse Jak1 called Jak2) and human MTCH1 `GO:0016020` (mouse Mtch2 called the mouse
  orthologue). In the other eleven the review had argued from who the seeds are, and the
  seeds are others: a plant seed beside the animal ones (SCHPO ggt1 and ggt2
  `GO:0005886`, hxk1 and hxk2 `GO:0032473`), seeds in the gene's own subfamily or on its
  own branch (SCHPO rqh1 `GO:0005737`, STRPU Gcm `GO:0042063`, human FGF7 `GO:0022008`,
  human RSAD1 `GO:0006779`), seeds that are one-to-one orthologs of the gene (human
  CYP27B1 `GO:0042369`, human GPHN `GO:0007529`), and a single seed that is a close
  paralog where the review spoke of a divergent branch of the family (human DNAJB4
  `GO:0000122`). The verdicts of the eleven are unchanged and now rest on the evidence
  for the gene itself; the work list has the reader's note for each. The check of seed
  names against UniProt found labels the wrong way round in four of these reviews (the
  two yeast seeds of ABHD2, mouse Fbxo2 and Fbxo6 in FBXO17, Jak1 and Jak2 in JAK3,
  Mtch1 and Mtch2 in MTCH1); in ABHD2 and FBXO17 the same labels stood in other rows and
  were corrected there too.
  Of the 22 rows of `g051` to `g062`, four had a wrong description of the node: a node
  one step below the root of PTHR22957 called the root of PTHR47219, the family UniProt
  files the gene under (human TBC1D14 `GO:0005096`), a family root at Eumetazoa called
  the vertebrate clade (rat Gnmt `GO:0006111`), and a duplication node above both the
  Vasa-type and the DDX3-type helicases called the Vasa germline helicase node, with
  seeds on the gene's own branch below it (worm mut-14 `GO:0007276` and `GO:0030154`).
  In five the seeds were named or related wrongly: human USP36 `GO:0042981` (a human
  USP17-like protein called an Arabidopsis one), mouse Pck1 `GO:0070365` (chicken PCK1
  and PCK2 called rat and human), worm bag-1 `GO:0016020` (no BAG3 among the seeds), and
  worm che-3 `GO:0060294` and `GO:0097729` (15 and 23 seeds called orthologs, all of
  them paralogs). In the other thirteen the review had argued from who the seeds are,
  and the seeds are others: a seed in the gene's own family where the review placed it
  in another (human TUSC3 `GO:1903830`), one-to-one orthologs of the gene among the
  seeds (human WEE1 `GO:0005737`, mouse Cftr `GO:0016323`, rat Syt4 `GO:0005886`), seeds
  on the gene's own branch (worm drp-1 `GO:0005874`, dyf-5 `GO:0005634`), and seeds
  beyond the group the review named (rat Arrb1 `GO:0007600`, worm bag-1 `GO:0005634`,
  worm nhr-49 `GO:0030154`, and the peptide receptor rows `GO:0001653` of worm daf-11,
  gcy-8, gcy-18 and gcy-23, two of whose five seeds are not natriuretic peptide
  receptors NPR-A or NPR-B). The verdicts and failure modes of the thirteen are
  unchanged; where the corrected seeds take away the argument for a failure mode, the
  run record's `correction` says so for a curator. Three worm rows had a summary and no
  reason (bag-1 `GO:0005634` and `GO:0016020`, dyf-5 `GO:0005634`); there the reason the
  reader drafted and the verifier checked became the row's reason.
  Of the 17 rows of `g063` to `g073`, two had a wrong description of the node: a
  Bilateria node that also holds the type-2 receptors, one of them a seed, where the
  source entry named the family root and called it a type I receptor node (worm sma-6
  `GO:0007399`), and a duplication node before Eukaryota with 2,312 leaves, seeded by
  A-, B-, D-, F-, G-, I- and O-type cyclins, called the G1-cyclin node (yeast CLN3
  `GO:0005737`). In nine the seeds were named or related wrongly: worm unc-75
  `GO:1990904` (five seeds called poly(A)-binding proteins, one of them the yeast
  splicing factor PRP24), yeast CLB2 `GO:0007089` (the one seed is fission yeast cig2,
  where the review argued from cdc13), yeast CLB5 `GO:0005815` (rat cyclin E1 called a
  cyclin B, and a meiosis-specific cyclin and cyclin F among seeds called mitotic
  B-type cyclins), yeast ELO1, ELO2 and ELO3 `GO:0034626` (ten paralogs, human ELOVL3
  and ELOVL7 and a trypanosome elongase among them, called ELOVL2/4/5 orthologues),
  yeast IDP2 `GO:0005739` (no IDH2 among the seeds, and the mouse one is Idh1, the
  cytoplasmic isozyme by name), yeast MSI1 `GO:0070210` (Ume1 listed as a source of a
  row whose one seed is fission yeast prw1) and yeast URH1 `GO:0008477` (seeds from
  four species called Arabidopsis donors). In the other six the review had set the
  gene apart from the seeds, and an ortholog of the gene is among them: mouse Rab3a
  (worm rab-3 `GO:0005768`), yeast RHB1 in the gene's own subfamily (worm rheb-1
  `GO:0005886`), human SLC18A3, the one-to-one ortholog (worm unc-17 `GO:0015311`),
  fission yeast arg82, also one-to-one (yeast ARG82 `GO:0005737`), three fungal
  one-to-one orthologs where the review named plant and fungal enzymes (yeast ICL1
  `GO:0005777`), and a *Candida albicans* gene that the tree makes an ortholog of both
  Trr1 and Trr2 (yeast TRR2 `GO:0005829`). The verdicts and failure modes of the
  seventeen are unchanged; ten of the corrections say for a curator where the corrected
  seeds take away or weaken the review's argument. Yeast ARG82 `GO:0005737` had a
  summary and no reason, and the reason the reader drafted became the row's reason.
  Two reviews repeat the corrected source note in another row where it is true (yeast
  MSI1 `GO:0033698`, of which Ume1 is a seed, and yeast URH1 `GO:0006152`, whose two
  seeds are the Arabidopsis ones); those rows were left as they are.
- **A contradiction whose draft the verifier faulted is not applied either.** Here no
  agreed correction exists, so there is nothing to apply by hand. Often the verifier
  accepted the finding and faulted only the drafted text, and then the review may still
  state something the tree contradicts. `needs-curator.yaml` marks these rows
  `contradiction_disputed` and counts them apart (33 today, six of them from `g015` to
  `g030`, seven from `g031` to `g050`, six from `g051` to `g062` and five from `g063` to
  `g073`), with the verifier's
  objection;
  they need a new reading, and `finish` prints how many a batch leaves. A contradiction
  the verifier never saw would be counted here too; there is none today.
- **A row main changed after it was read is read again before a merge is pushed.** At a
  merge, `changed-on-main BASE MAIN` lists every row of the run records whose review row
  differs between the merge base and main's tip. Each is first set to main's text, whole,
  and main's new text is then read against the row's extract or listing: for what the
  re-read's sentence carried, and for whatever the text itself says about the tree. That
  the row is main's says nothing about whether main's text is right, and the sentence
  may have been the only place where the review faced a fact of the tree.
  - **Kept.** Where the sentence still holds and neither repeats nor contradicts main's
    text, it goes back under main's text word for word, with its quotes, through the
    script's editor. The row stays `applied`. Its record says what main changed
    (`changed_on_main`) and what the reading found (`main_text_read`); `vouch` writes
    both and renews the row's digest (below). 82 rows today.
  - **Given up.** Where main's text now says the same itself, or the sentence no longer
    describes the row, the row stays main's. So does a row main has split into two
    assessments or given another verdict: the script's edit has to reach exactly one
    row, and a reading was of one verdict. The work list marks it `needs_new_reading`
    (149 today): its `action`, `tree_reading` and `note` describe the review as it was
    read and may no longer describe the committed one. A row that was already waiting
    for a curator when main rewrote it gets the same mark: its record keeps why it was
    left (`outcome_detail`) and says what main changed. Twenty-one of the 149 are of this
    kind.
  - **A sentence is never reworded at a merge.** New wording is a new reading. It is
    made by hand, checked against the tree file and recorded in `correction`.

  The reading is recorded either way (`main_text_read`): `agrees` (nothing the text states that bears on its
  present verdict is contradicted by the tree file, and it leaves out no fact that stands
  against that verdict), `silent` (it leaves out such a fact that the given-up sentence
  carried) or `contradicted` (it states something the tree file contradicts, and the
  verdict or what it asks for rests on that). A slip that does not bear on the verdict is
  noted in the record and does not change the finding: main's text for yeast SSZ1
  `GO:0005634` gives a node 326 leaves where the tree has 325, and reads `agrees`. A
  `silent` row waits for a new reading
  with the rest, marked in the work list (`main_text_silent`, 3 today: E. coli kdpC, mlaB
  and mlaF, each the only seed of its own node). A `contradicted` row is corrected by
  hand before the merge is pushed, as a contradiction the script left is: the fact goes
  back as a sentence checked against the tree file as it now is, with its quotes, the row
  is `applied` again, and `correction` says what was done. The work list counts rows
  given up or kept without the reading (`main_text_unread`), and a test holds the
  committed count at 0. The rule dates from the review of the ninth merge. That merge
  had given up the sentence saying that S. pombe spo9 is itself a seed of FPP
  biosynthesis at the PTHR11525 root, under a text of main's that treats the term like
  the FPPS activity on the same node, for which spo9 is no seed. All 55 rows marked until
  then (50 given up, 5 rewritten by main while they waited for a curator) were read on
  2026-11-23, and that row was the only one to be corrected. The tenth merge, which
  another agent made, kept the sentences of five rows under main's rewritten text and
  reworded one of them (PTHR43206) with no record of it. Kept rows have been recorded
  since then, and that rewording is recorded as a correction. The thirteenth merge, by
  the same agent, wrote new sentences into three PTHR11822 rows that main had split or
  given another verdict; `check` named them, and they are main's rows again. The rule
  holds after the re-read has landed as well, for the next round on this branch: by
  2026-12-08 main had changed eight applied rows. Its audit of bacterial L-carnitine
  catabolism gave four PTHR47737 assessments and one of PTHR31793 the verdict
  `UNRESOLVED` and rewrote their reasons, and its ligand project changed human POMC
  `GO:0001664` to `MODIFY`; those six were given up. In human HSD17B12 and in PTHR42940
  it completed a truncated UniProt quote, and those two rows are vouched for again. It
  also changed the quotes of a row given up earlier (ANOGA PGRPS1), whose text was read
  again. By 2026-12-22 it had changed 19 more recorded rows. Eleven were applied. One
  was given up: for PTHR11610 `GO:0004465` main's family review now states the tree
  facts itself, in the sentence's own figures, and asks for the IBD to move to the node
  the sentence names. Ten are vouched for again: in four main changed only a quote
  (ARATH LHP1, worm pnk-1, yeast THI22 twice), and in six it added to the row beside the
  sentence (PTHR10430 twice, PTHR11610 `GO:0006633`, PTHR11707, human CFLAR, ARATH
  CRY2). The other eight were waiting for a curator, three of them given up or rewritten
  before (PTHR31814, worm gpa-12 twice); each records what main changed and what its
  text says against the tree. All 19 texts read `agrees`. Where a text names a node its
  tree file does not describe, the release tree was read too: it bears out the two
  moves main asks for (PTHR10202 to the Eumetazoa node, PTHR31814 to the Streptophyta
  node) and the leaves main's text says it could not read. Three slips that do not bear
  on a verdict are noted in the records (human CFLAR, human GRB2, mouse Grb2). While
  that round was being finished main changed two more applied rows, the assessments of
  PTHR43489 at PTN001740130 (`GO:0008903` and `GO:0046487`): main's review of human HYI
  changed their verdict from `NEEDS_PRUNING` to `TOO_DEEP`, asks for the IBD to move to
  the SF13 node, and kept the re-read's sentence in its own words. Both are given up,
  and both texts read `agrees` against the listing and the release tree. On 2026-12-23
  the rule met rows that had not been pushed yet: while batches `g031` to `g050` were
  being read and applied, main re-reviewed PTHR10543 (human RPE65) and the family UniProt
  files the three human LRIG genes under, and changed five of their rows and one row of
  `g018`. Four are given up: human LRIG1 `GO:0038023` (now `KEEP_AS_NON_CORE`, on
  evidence that LRIG1 is itself a receptor), human RPE65 `GO:0003834` (now `REMOVE`),
  and human LRIG2 and LRIG3 `GO:0038023`, where main's reason now states the tree facts
  itself and answers the one that stands against the verdict. Their reviews are main's
  files, and the history records written for them before the merge were dropped with
  the edits. Two are vouched for again. In human LRIG3 `GO:0007605` main added two
  quotes of the extract and left a reason saying that the seeds lie on both sides of the
  node, against the sentence it now quotes; the corrected reason went back under main's
  row, which keeps main's quotes. In zebrafish rpe65a `GO:0003834` main added quotes and
  a note on residues beside the sentence. All six texts read `agrees`; the slips noted
  are an identity figure given for all seeds that is the nearest seed's (the three LRIG
  rows). On 2026-12-24 a bot merged main into the pull request's branch, and the rule
  was applied to that merge the next day: main had changed 15 recorded rows. Three were
  applied, all assessments of PTHR18968 that main's review of human HACL2 had rewritten.
  `GO:0005948` at PTN000438758 is given up: main took SF166 out of the affected
  subfamilies and asks for an IRD at the Eumetazoa node that holds HACL2, a narrower
  target of the kind the reader's note had asked for, and the sentence, which counted
  SF166 whole, no longer describes the row. `GO:0050660` and `GO:0003984` at the family
  root are vouched for again; main wrote about HACL2 beside the sentence. The other
  twelve were waiting for a curator, all in yeast reviews whose `REMOVE` rows main had
  gone through again with the extracts: it added a paragraph on the extract and a quote
  of its summary to CAB4, ADK2, ARG3, GLK1, two rows of CAF120, two of YAR1 and three of
  NCL1 (given up at an earlier merge and read on 2026-11-23), and changed the verdict of
  SSZ1 `GO:0005886`. Eleven texts read `agrees`: what main added is what the extract says,
  and in each it takes up the fact that the first reading or its verifier had raised
  against the row. Slips that do not bear on a verdict are noted in the records. One of
  them was then put right by hand, after the review of the merge pointed to it: the two
  rows of YAR1 still called PTN000917496 a fungal node beside main's own sentence that it
  is an Opisthokont speciation node, the one word the first reading's verifier had asked
  to have corrected. They now say a node at Opisthokonts whose seeds for the term are all
  fungal, and are `applied`, each with a `correction`. The
  twelfth is the first text to read `contradicted`. Main had changed SSZ1 `GO:0005886`
  from `REMOVE` to `MARK_AS_OVER_ANNOTATED` on the statement that the PAINT placement is
  live, since the extract shows no loss on the path. An extract describes the GOA row
  and records losses on the path; it does not record whether PAINT still makes the
  assertion. The family's PAINT slice has a nucleus row and a cytosol row at the node
  and no plasma membrane row, QuickGO has no such annotation from the node on any gene
  product, and main's own re-review of 2026-11-21 had upheld the removal as withdrawn
  upstream. The statements were corrected by hand, with two rows of the slice quoted,
  and the row is `applied` again. Main's verdict, root cause and failure mode are
  untouched, and the record leaves the choice between the two verdicts to a curator. Of
  the other 52 rows that re-review lists as withdrawn upstream, 51 still carry `REMOVE`
  and one no longer has an IBA row. On 2026-12-27 another agent merged main into the pull
  request's branch and took main's side of seven conflicted reviews, with no records, and
  by 2027-01-02 the branch conflicted with main again. The rule was applied to both
  merges together on 2027-01-02, from the base of the first: main had changed 111
  recorded rows. Fifty are vouched for again. In 41 main left the reason alone and
  changed a quote or another field beside it: in 28 it re-pointed UniProt quotes from the
  accession to the cached record, and in seven it took out a quote of a record's own GO
  cross-reference line or of the header of a deep-research file. In five it changed the
  reason around the sentence (PTHR10695 `GO:0004140`, PTHR10858 `GO:0006309`, PTHR21089
  `GO:0009423`, PTHR32303 `GO:0016020`, fly cos `GO:0003777`). In four it had rewritten a
  summary or source note that the re-read had corrected by hand, and the corrected field
  went back into main's row (zebrafish asah2 `GO:0042759` and naa50 `GO:0061733`, worm
  daf-11 `GO:0001653`, human FBXO17 `GO:0036503`). Fifty-six are given up, 48 gene rows
  and 8 family assessments. Nine have a new verdict: PTHR11931 `GO:0061621`
  (`TERM_SUPERSEDED`, the class being obsolete), fly cos `GO:0030705`, crb `GO:0005112`
  and dlg1 `GO:0098609`, fission yeast cdc42 `GO:0019901`, worm nud-2 `GO:0016477` and
  unc-26 `GO:0052658` (all six `KEEP_AS_NON_CORE`), fission yeast dcr1 `GO:0003723`
  (`TOO_GENERAL`, as the reader's note had suggested) and Dictyostelium stlB `GO:0006633`
  (from `REMOVE` to `MARK_AS_OVER_ANNOTATED`). In the other 47 main rewrote the reason,
  most often with its own reading of the extract: it states the tree facts the sentence
  carried and, where one stands against the verdict, says so and answers it. Six of the
  47 are the assessments of PTHR11706 at the family root, where main widened the pruning
  from one subfamily to seven. Two had been corrected by hand: fly Rheb `GO:0005886`,
  where main's text now states the correction itself, and fly NtR `GO:0007271`, where
  main's source note gives the node its level while its reason calls it an nAChR node
  again. The last five were waiting for a curator (PTHR43440 twice, PTHR45953, fly cos
  `GO:0007018`, fly aub `GO:0005634`). All 111 texts read `agrees`. Where a text names
  nodes its tree file does not describe, the release tree was read too, and a residue
  statement was checked in the family alignment where that holds the residues (fission
  yeast cts2, human AKTIP); main's own alignment of worm wago-4 with human AGO2 was not
  checked, and the record says so. Seven slips that do not bear on a verdict are noted
  in the records (zebrafish naa50, tbx5a and tbx5b, Dictyostelium gcA twice, fly NtR
  twice). Twenty-seven gene reviews of `g015` to `g073` lost every row this work had
  applied. They are main's files again, and the history records written for them were
  dropped with the edits; in twenty of them that meant taking out the entry for the
  extract under `references`, which main's own text quotes without listing it. Later that
  day another agent merged main a third time. One review conflicted, human ARL6IP1, which
  main had reviewed again, and main had changed two recorded rows, both applied rows of
  `g035`: ARL6IP1 `GO:0005784` and `GO:0006613`. Main's refreshed annotation file no
  longer has either IBA row. Its review keeps both as retired rows, with the verdict
  `UNDECIDED` in place of `REMOVE` and a reason about the mouse source of the
  annotation. Both are given up, the review is main's file again and the history record
  of the edit is dropped. The gene's new extract has no row for either term, so the two
  quotes of it could not have stayed. Both texts read `agrees`: main says that the old
  assignment at PTN002719799 is no longer in the PAINT table, and the extract lists four
  IBA rows, all at another node; and the one-to-one ortholog that the given-up sentence
  named does not stand against `UNDECIDED`.
- **Every applied row is vouched for.** The record of an applied row carries a digest of
  the review row as the edit left it (`row_digest`): the verdict, the reason and the
  other fields a reading depends on (the summary, failure modes and source notes of a
  gene row; the affected subfamilies, proposed action and seeds of a family
  assessment), with white space collapsed and the quotes left out. `check` compares
  every applied row with its review: the row has to match one row of it, carry the
  verdict that was read, quote its tree file, have the digest on record, and hold in its
  reason the text its record says was applied (the reader's sentence, the verifier's
  where that was the one applied, or the corrected reason), word for word, unless the
  record has a `correction` that says how the row was changed by hand. A merge, or
  anyone, that changes such a row makes `check` name the row until it has been read
  again and vouched for. The digest says that the row has not changed since it was
  vouched for; the comparison of texts says that what was vouched for is what was read.
  Of the 1,734 applied rows, 1,706 hold their recorded text word for word and the other
  28 are excused by a `correction`. 103 applied rows carry a correction in all;
  75 of them hold their recorded text as well.
- **The test suite holds that only while the re-read is in flight.** The script names
  the branch on which the re-read is merged with main until it lands (`IN_FLIGHT_ON`).
  While that branch is checked out, or is the head of the pull request CI is testing,
  the test over the committed records fails on any row `check` names: merges with main
  are what alters such rows. On any other branch the test is skipped and says why, and
  the merge queue's own branch is such a branch. Once the re-read has landed,
  later edits of these reviews are main's ordinary work. Main changes rows the re-read
  edited several times a week, and a test that failed on each would stop, in the merge
  queue, every pull request that touches one of them. `check` still lists the rows
  that have changed since they were vouched for, and a later round of the re-read
  starts from that list and names its own branch.
- **At a merge the guard is `check`, run by hand.** CI runs the test suite on a pull
  request only when its path filter sees a change to source, and the filter sees at
  most the first 3,000 files GitHub lists for a pull request. The re-read's pull request
  changes more than that, and its files under `projects/`, `src/` and `tests/` come
  after them, so CI has not run the suite on it. Whoever merges main into the branch
  runs `changed-on-main` and `check` before pushing (see Reproduce). The merge queue
  is the last time main's tip is combined with the branch, and its run skips the test,
  so the same two commands are run against main's tip right before the pull request is
  put in the queue.
- **Quoting around an adverse fact.** A reading must quote more than the sentence that
  names the term, and must quote every sentence that stands against the verdict: that the
  gene is itself a seed, that it is inside the clade the seeds span, that seeds share its
  own branch below the node, that every seed is an ortholog although the row claims a
  paralog; for a family review, that the seeds bracket a node assessed as `TOO_DEEP`. The
  same rule is a validation warning for every gene review
  (`tree_evidence_adverse_unquoted`, [docs/phylo.md](../../../docs/phylo.md)).
- **A seed-list fact is quoted from the PAINT row.** A family's node listing gives the
  number of seeds of an assertion and where they sit, not which genes they are, and its
  sentence on the branches is the same for many nodes. So when a passage turns on a gene
  being, or not being, among the seeds of a node and term, the quote of the family's
  `-paint.tsv` row runs through the seed column, far enough to show it. The PTHR11525
  assessment of FPP biosynthesis at the family root quotes the row of that term, which
  names spo9, and the row of the FPPS activity, which does not.
- **An edit that would reach more than one row.** A row is matched by term, evidence code
  and negation (by node, term and negation in a family review). When a review has several
  such rows the edit is not made.
- **A value shared through a YAML anchor**, from either the row that defines it or a row
  that refers to it. Only a shared `supported_by` list is handled: it is written out in
  full in each row that used it, and the history record says so.

A row is also left for adjudication when the verifier disagrees with its reading without
supplying a usable correction.

### A review that disputes the placement itself

The relation between a gene and a seed ("ortholog", "one-to-one ortholog") is read from
the family and subfamily PANTHER placed the gene in. A review whose argument is that this
placement is the error (the gene lacks the domain that defines the family, the subfamily
lumps proteins of different architecture, the alignment covers a small part of the gene)
is not refuted by the relation, because the relation is the thing disputed. Such a row is
`NOT_A_TREE_ARGUMENT`: the sentence says that the tree places the seeds as orthologs and
that the review disputes that placement, and the failure mode `WRONG_ORTHOLOG_OR_PARALOG`,
whose definition includes a wrong family or subfamily, stays. A seed with a
horizontal-transfer node between it and the gene is never a one-to-one ortholog.

## Files

- `plan.yaml`, `plan-families.yaml`: the batches. Made once and kept.
- `runs/<batch>.yaml`: one record per batch. Every row with its reading, the sentence, the
  verifier's check where there was one, and the outcome: `applied`, `adjudicate` or
  `not_read`, with the reason in `outcome_detail`. `quotes_added` lists sentences added to
  a row's quotes afterwards (`requote`), and `correction` says what was put right by hand
  after review. An applied row has its `row_digest`. A row main changed has
  `changed_on_main` and `main_text_read`.
- `needs-curator.yaml`: what the re-read leaves for a curator, from the run records: every
  row left for adjudication or not read, and every applied row on which the reader left a
  note. An applied row quotes its tree file, so it leaves the work list and the validator's
  warnings; the note, often about a verdict or failure mode that no longer fits, would
  otherwise be lost in a run record. `contradicted_and_left` and `contradiction_disputed`
  mark the two kinds of row left for adjudication after a contradiction was read (see
  above); a row whose review changed on main after the reading is in neither and is marked
  `needs_new_reading`, with what a reading of main's present text against the tree file
  found (`main_text_read`). `kept_over_main_change` names each applied row whose sentence a
  merge kept under a text main had changed, with what main changed and what the reading of
  main's text found. A kept row with a reader's note is under `applied_with_note` as well,
  and `kept_with_note` counts those rows. `tree_file_not_listed` names each review that
  quotes its tree file in an applied row and does not list the file under `references`,
  because it has no
  `references` list the script could add to (none today: the five family reviews that
  had no list were given one by hand on 2027-01-02). A curator adds the list; the script
  does not create one.
- `workflows/`: the instructions the reading and verifying agents work from, as workflow
  scripts. They define the readings.
- `tree_rereview.py`: `plan`, `dossier`, `inputs`, `record`, `apply`, `finish`, `status`,
  `worklist`; three commands for merges, `check` (is every applied row still the row its
  record vouches for), `changed-on-main` (rows whose review row differs between two
  revisions) and `vouch` (record the reading of a kept row and renew its digest); and
  two repair commands for rows applied before a rule existed: `requote` (add the
  sentences a row must quote) and `references` (list the quoted tree file under the
  review's `references`; `apply` now does this itself). Tests are in
  `tests/test_tree_rereview.py`.

## Reproduce

```bash
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py status
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py dossier g001 --out /tmp/dossiers
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py worklist
```

A batch is run in three steps: `inputs g013 g014 --out DIR` writes the dossiers and the
arguments for the workflow in `workflows/`; the workflow returns the readings; `finish
--journal JOURNAL --date YYYY-MM-DD --pr N` records them, applies them, writes the history
records with the pull request linked, and renews `needs-curator.yaml`. Before the batch
is pushed, the rows `finish` names as contradicted and left are corrected by hand.

A merge with main is finished in the same spirit before it is pushed:

```bash
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py changed-on-main BASE MAIN
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py vouch f014 PTHR43363 GO:0032265 \
    --node PANTHER:PTN001262736 --date YYYY-MM-DD --changed "what main changed" --read "agrees: what was read"
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py check
uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py worklist
```

Every row `changed-on-main` lists is read against its tree file, and is then kept or
given up as described under "What the script will not do". `check` then reports no
applied row with a problem, and `worklist` reports `main_text_unread: 0`. The same is
done against main's tip right before the pull request is put in the merge queue, where
no test holds it. A gene whose
GOA file main changed has its extract made again, and a family whose PAINT slice main
changed its listing, before the quotes of their rows are trusted.

The readings themselves are agent output and are not regenerated by a command; the run
records are their record.
