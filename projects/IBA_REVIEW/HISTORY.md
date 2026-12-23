---
title: "IBA Annotation Quality — History, Methodology & Lessons"
species: [human, MYCTU, VIBCH, SCHPO, ECOLI, CANAL, worm, yeast, ANOGA, POPTR, DANRE]
genes:
  - DPYSL2
  - CRMP1
  - DPYSL3
  - AGO4
  - UBAC2
  - CAPG
  - CRYAA
  - CRY1
  - CRY2
  - BCL2
  - EIF4E2
  - AGK
  - PIWIL1
  - cds1
  - RIMBP2
  - arnF
  - ndhA
  - ndhD
  - ndhK
  - rpoB
---

# IBA Annotation Quality — History, Methodology & Lessons

[← back to the findings page](../IBA_REVIEW.md)

This is the working log for the IBA quality project. The main page holds the
**findings**; this page holds the **process**: the dated log, how each candidate
was verified, what got retracted, and — most importantly — the lessons I want my
future self to apply before ever flagging an IBA as wrong.

---

## Lessons learned (read this before flagging any IBA)

These are written to myself. The recurring failure mode is **acting on one line of
evidence**. Flagging a curated IBA as wrong is a strong claim; treat it like one.

1. **No single source is sufficient — synthesize.** A review YAML assertion, a
   UniProt keyword, and a PANTHER node label are each individually weak. Before
   REMOVE, I should have at least two independent lines pointing the same way
   (e.g. UniProt CAUTION *and* direct enzymology; a curated NOT *and* the term
   definition).

2. **Read the GO term *definition*, not the label.** My worst miss: I called
   ATP7B's `GO:0015677` "copper ion import" a direction inversion because ATP7B is
   a copper *exporter*. But the definition is "movement into a cell **or
   organelle**," and ATP7B pumps Cu into the Golgi lumen — so the term is
   defensible. The label looked opposite; the definition was not. **Always fetch
   the definition (QuickGO/OLS) for any "directionally wrong" claim.**

3. **"By similarity" is weak; direct experiment in the target species beats it.**
   My second miss (in the *other* direction): I retracted the AGK ceramide/sphingosine
   flags because UniProt "curates" them — but the ceramide claim was only a
   propagated "By similarity" tag, UniProt *also* says "Does not phosphorylate
   sphingosine," and two papers (PMID:15939762, PMID:16269826) report no
   ceramide/sphingosine activity. Deferring to the keyword was exactly backwards.
   **Check the evidence code behind the UniProt statement (ECO:0000250 "by
   similarity" vs ECO:0000269 experimental) and read the cited paper.**

4. **Don't misread fragmented tool output.** I mis-paraphrased UniProt's "Does not
   phosphorylate sphingosine" as "phosphorylates sphingosine" from a line-wrapped
   `grep`. **Read the full FUNCTION block (`sed -n '/FUNCTION/,/-!-/p'`), not a
   keyword grep, before quoting it.**

5. **Use phylogeny / the PANTHER family composition.** Over-propagation almost
   always traces to a family node that lumps members of different
   function/specificity. Inspecting the family pays off: PTHR12358 mixes
   acylglycerol *and* sphingosine kinases (explains AGK); PTN000135648 mixes pro-
   and anti-apoptotic BCL2 members (explains the BCL2 sign error); PTN000222418
   lumps HMGCS paralogs (explains HMGCS2). **Always look at the IBA WITH/FROM and
   what the node contains.**

6. **Distinguish "absent" from "over-annotated/non-core".** HMGCS2 really does
   catalyze the HMG-CoA-synthase step (the mevalonate-pathway entry reaction); what's
   wrong is assigning it the *downstream FPP/isoprenoid* flux that belongs to the
   cytosolic paralog. That's a paralog over-annotation, not a fabricated activity —
   so the framing must be precise (over-annotation), not "it can't do this."

7. **Respect the curator (CLAUDE.md).** REMOVE is for IBA/IEA inferences I can argue
   against on biological grounds — not for second-guessing experimental annotations
   whose full text I haven't read. When I genuinely can't adjudicate, UNDECIDED.

8. **A label that "looks" like a name collision needs the WITH/FROM to confirm the
   cause.** PEX2 is biologically not in the Cdc73/Paf1 complex (solid), but the
   "old synonym PAF1" *mechanism* is unverified — the WITH/FROM is a PANTHER node,
   not a PAF1 gene. Separate "this is wrong" (provable) from "this is *why* it's
   wrong" (often a hypothesis).

9. **Read the WITH/FROM column before anything else.** It names the exact source
   proteins the IBA was transferred from. If they are the wrong family (NTN1's TF
   terms came from POU2F1/POU1F1/POU4F1; NOTCH1's axon guidance from SLIT1/2/3) or
   a single wrong paralog (ABRAXAS1's spindle terms from ABRAXAS2/Q15018; HINT2's
   cytoplasm from HINT1), that is near-mechanical evidence of error. If they are a
   broad, coherent set of true orthologs, the transfer is probably fine. I should
   pull WITH/FROM on *every* candidate, not just the puzzling ones.

10. **Uncertain ≠ wrong — leave the borderline ones (UQCRC1).** I nearly added
    UQCRC1 as a "pseudo-peptidase," but UniProt says the bc1 core subunits *"seem to
    have preserved their MPP processing properties (By similarity)"* and *"may be
    involved in"* processing UQCRFS1. That is genuinely unresolved, so the right call
    is UNDECIDED, not a confident REMOVE. Excluding it was the disciplined choice.

11. **For localization, place both compartments in the GO hierarchy first.**
    `GO:0005737` cytoplasm is defined as "the contents of a cell excluding the plasma
    membrane and nucleus, but including other subcellular structures" — and
    mitochondrion, ER, Golgi, and lysosome are all `part_of` cytoplasm. So "cytoplasm"
    is *not wrong* for a mitochondrial/ER/lysosomal protein (just imprecise); flagging
    it REMOVE is an over-reach. Valid localization REMOVEs need **mutually-exclusive**
    compartments: nucleus vs cytoplasm, plasma membrane vs internal, one organelle vs
    another. This is the same "read the definition" trap as ATP7B's copper import.

12. **Check taxon/lineage appropriateness for process terms.** The single biggest BP
    error class is processes transferred across kingdoms to organisms where they don't
    exist: inflammatory response on a mosquito Toll (from human TLR4), JAK-STAT on a
    worm (no JAK), aerobic respiration on chloroplast NDH subunits, smell perception
    on mosquito salivary OBP-fold proteins. The WITH/FROM naming a vertebrate/Drosophila
    source is the tell; GO taxon constraints catch some. Always ask "does this process
    occur in this lineage / this organelle system?"

13. **"Lacks the catalytic residues" needs the alignment, not the adjective.** A
    systematic residue pass over 17 pseudo-enzyme claims found **4 with a fully intact
    catalytic site** (CASP12, LPA, AZIN1, HSPA13). In each the protein really is
    inactive, so the conclusion survived — which is exactly why the error is easy to
    miss. The mechanism was truncation, a blocked activation junction, loss of substrate
    contacts, and a different domain respectively. Either run
    [`catalytic_residue_check.py`](msa/catalytic_residue_check.py) or describe the defect
    you can actually support. Corollary: verify the *identity* of a catalytic positive
    control before trusting the contrast — a mislabelled control (PGRP-LE for PGRP-LB)
    makes real enzymes look degenerate.

14. **Read the tree before arguing with a node.** For most of this project I judged node
    placements from the GOA row: a node id and a seed list. That is not what the PAINT
    curator saw, and it let three errors stand in this project's own flagship examples
    for months: a branch called the longest that was the second longest (Cds1), the
    family root called a gene's own subfamily node, with an IRD recommended there
    (CIRBP), and two rat RBMX-family seeds called rat Tra2 (CIRBP). `just phylo` states
    where the node sits, where the seeds sit and where the gene sits, in a file a review
    can quote. Quote it, and if it does not support the verdict, change the verdict.
    Corollary: never count residues along a PANTHER alignment row. The rows leave out
    unaligned stretches, so the count is not a position in the protein.

---

## 2026-11-17 — What review of the re-read found, and what changed

The pull request was reviewed after each push. The reviews found defects in the tooling
and in rows the re-read had already applied. All were put right
before any further batch was run. Details: [tree-evidence.md](tree-evidence.md#the-re-read)
and [tree-rereview](tree-rereview/README.md#what-the-script-will-not-do).

What was wrong, in the order it mattered:

- **The flagship example quoted around the fact that stood against it.** The CIRBP reasons
  said the seeds "all sit in one branch below" the node and that "CIRBP's own branch holds
  none of them": two different nodes, 14 steps apart, with the extract's "CIRBP is inside
  that clade" sitting unquoted between the two sentences that were quoted. I had corrected
  two factual errors in that review a week earlier and written the new reason from the
  parts of the extract that suited the verdict. The verdict is right; the argument for it
  is the duplications that separate CIRBP from each seed, and it now says so.
- **The same shortcut was open to the script.** A row could be applied with a quote that
  named the term and nothing adverse. 65 applied rows had left out the sentence saying the
  gene is inside the seed clade or shares its branch with seeds. A reading must now quote
  every such sentence, and `just validate` warns on any review that does not
  (`tree_evidence_adverse_unquoted`).
- **The extract called a seed a one-to-one ortholog across a horizontal-transfer node.**
  The re-read then used "all six seeds are one-to-one orthologs" to rewrite cab4's reason
  and swap its failure mode. Four of the six are separated from cab4 by transfer nodes.
- **An ortholog call was used against two reviews that dispute the placement itself**
  (mam, cab4). The call is read from the placement, so it cannot refute an argument that
  the placement is wrong. Failure modes are now a curator's to change.
- **Correcting a reason left the same claim standing in the summary, a source note or the
  list of affected subfamilies** (ten rows), and one edit reached a second row through a
  shared YAML block.
- **History records said "added to the reason" where the reason had been rewritten.**

What I take from it:

- **A quote check that asks only "is it verbatim" is passed by a true sentence chosen to
  mislead.** The check has to know which sentences are adverse.
- **A tool that refuses an edit must refuse it from both ends of a shared value**, and the
  check that compares the result with the intent must not share objects with the result.
- **A row's fields have to agree after an edit, not only the field that was edited.** If
  the script cannot make the whole correction, it should make none.
- **Review the first batches before running the rest.** The 61 unread batches would have
  repeated every one of these.

Since the plan was made, reviews merged on main have added 277 overruled IBA rows in 204
genes and 174 disputed node assessments in 106 families. They have extracts and listings
and are in neither plan.

**Pilot of the corrected rules.** Asked to run two of the unread batches on Opus before
any more. `g013` and `g014`: 47 rows, 46 applied, 1 left for a curator because the claim
the tree contradicts is in the summary and a source note as well as the reason. Every
reading quoted the sentences it had to; the verifier, now given every row with an adverse
sentence, faulted 3 of 36 and corrected all three; no failure mode was proposed. Cost:
311,000 agent tokens a batch and about two minutes of wall time each.

**After review of the pilot (2026-11-18).** The row left for a curator, ARATH MNS1
`GO:0036503`, said in its summary, its reason and a source note that no seed lies in
MNS1's own branch; human MAN1A1 does. The reviewer's point: the script's rule about what
it may rewrite should not decide whether a statement known to be false stays in a review.
MNS1 was corrected by hand with the reason the verifier had checked, and so were two
family assessments of the same kind (PTHR10048 `GO:0005944`, PTHR16675 `GO:0002476`: a
subfamily listed as affected has no leaf below the node), each after checking the release
tree. `finish` now names a row that both agents found contradicted and the script left,
and `needs-curator.yaml` counts them (0). Fifteen further readings of a contradiction
have no agreed correction, because the verifier faulted the draft; they need a fresh
reading under the corrected rules. Also sized, since the pilot kept meeting it four rows at
a time: 97 rows in 63 reviews are overruled for residue or sub-activity loss without a
residue claim (`residue-evidence-backlog.yaml`).

- **A rule about what a tool may edit is not a rule about what may stay wrong.** When
  both agents agree a statement is false and the tool cannot make the whole correction,
  the correction is made by hand before the batch ships, not filed.

**Fourth merge with main (2026-11-21).** One applied row had changed on main since it was
read (yeast SIR3 `GO:0003688`, now `MARK_AS_OVER_ANNOTATED` with a new reason) and was not
re-applied, which makes 29 such rows over four merges. Main's new reviews brought the
rows outside either plan to 288 overruled rows in 210 genes and 216 disputed node
assessments in 119 families; six genes and two families among them had no extract or
listing and now have one. From the review of the previous push: the count of
contradictions left standing covered only readings the verifier accepted whole, so the
15 whose draft it faulted are now counted apart (`contradiction_disputed`), and the
PTHR16675 seeds list agrees with its PAINT row.

**Fifth merge with main (2026-11-21, the same day).** Five conflicts, all in family
reviews and all of one kind: both sides had added entries at the same place (the
references list; in PTHR23024 also a new node assessment next to quotes added here). Both
kept; no applied row had changed on main. Three more genes and 19 more families from main
got an extract or a listing. Outside either plan there are now 293 overruled rows in 213
genes and 254 disputed node assessments: 238 in 138 families the plan does not cover and
16 new ones in 10 families it had read. The figure given at the fourth merge counted only
the first kind and so left 8 assessments out. The residue backlog grew to 105 rows in 65
reviews with main's new reviews. From the review of the previous push: a row not
re-applied after a merge is marked `needs_new_reading` in the work list (29), since its
entry describes the review as it was read; and `finish` prints how many disputed
contradictions a batch leaves.

**Sixth merge with main (2026-11-22).** Two conflicts, both taken as on main. Main had
re-quoted CANAL ERG13 itself, with the same sentence, so this branch's record of that
re-quote was withdrawn. And main changed the verdict of human SOD1 `GO:0005777` (the
peroxisome IBA row, now `KEEP_AS_NON_CORE`) after it had been read, so that row is not
re-applied: 30 such rows over six merges, and 595 rows applied. Thirteen more genes and
four more families from main got an extract or a listing; not read by the re-read there
are now 333 overruled rows in 226 genes and 272 disputed node assessments.

**Seventh merge with main (2026-11-22).** No conflict. The validation job had failed on
the sixth merge's head for a reason that lay on main: a content PR had rewritten cached
publications, and 395 quotes in 242 human gene reviews, nearly all of them a paper's
title, no longer matched. This PR saw it because it changes validators, which makes its
CI validate every gene review; main's own runs validate only the reviews a push changes.
The diagnosis, the count of title quotes still exposed to the next rewrite (about 19,600
in 1,534 reviews) and the repairs are on the repository's issue 6604; main restored ten
publication files and re-quoted two reviews. After the merge every quote of the rewritten
publications matches again (4,434), each of the 595 applied rows keeps the verdict that
was read, and four more genes and three more families from main got an extract or a
listing. Not read by the re-read there are now 337 overruled rows in 230 genes and 276
disputed node assessments. The extract of human ADAT3 records that PANTHER's sequence
for it (351 residues) is not the one in its UniProt file (367).

**Eighth merge with main (2026-11-22).** Twelve gene reviews conflicted. Main had run a
re-review of its own, of every IBA row marked `REMOVE` against the PAINT tree (the entry
of 2026-11-21 below), and had rewritten 16 gene rows that this re-read had edited; one
family assessment had been rewritten by a family review. All 17 are main's rows now and
were not re-applied: 47 such rows over eight merges, and 578 rows applied. Six of the
reviews hold no edit of this re-read any more. Three of the rows had carried a statement
the tree contradicts, corrected here (LCYB, MNS1, NDUFA9); main's text was checked and
does not make those statements. Five more rows that were waiting for a curator here were
rewritten by main too, and the work list now marks them as needing a new reading instead
of counting three of them as disputed contradictions. Four more genes and two more
families from main got an extract or a listing. Of the 1,695 overruled gene rows this
re-read has not read, main's re-review judged 654; 1,041, nearly all
`MARK_AS_OVER_ANNOTATED`, have been read against the tree by nobody.

**Ninth merge with main (2026-11-23).** Two family reviews conflicted. A review of the
ERG20 family had rewritten the reasons of two PTHR11525 assessments, and main's new
verdict `TERM_SUPERSEDED` (PAINT has superseded the IBD at the same node) had replaced
`WRONG_NODE` on a PTHR11550 assessment. All three are main's rows now: 50 rows not
re-applied over nine merges, and 575 applied. Three more genes and two more families
from main got an extract or a listing. The five family reviews that quote their tree
listing without a `references` list are now named in the work list, and `docs/phylo.md`
says that an extract's facts are per node and term, with yeast DUG2 as the example.

**Review of the ninth merge (2026-11-23).** The review found that taking a row as on main
had put a wrong statement back into a review. Before the merge, the PTHR11525 assessment
of FPP biosynthesis at the family root ended with the re-read's sentence that S. pombe
spo9 is itself a seed of that term. Main's rewritten reason treats the term like the FPPS
activity on the same node, for which spo9 is no seed, and the merge gave the sentence up.
At the eighth merge main's new text had been read before a correction was given up, but
only for the three rows whose reading had been a contradiction; at the ninth it was not
read at all. The fact is back, by hand, as a sentence checked against the node listing,
spo9's extract, the PAINT row and spo9's GOA file: 576 rows applied. Main's present text
was then read against the tree file for all 55 rows that had changed on main over the
nine merges (50 given up, 5 rewritten while they waited for a curator). This row was the
only one whose text states something its tree file contradicts. Three gene
rows (E. coli kdpC, mlaB and mlaF) do not say that the gene is itself the only seed of
its node; they state nothing the extract contradicts and wait for a new reading. The node
ids and leaf counts that main's rewritten texts cite match the release tree, but for one
leaf count that is off by one (yeast SSZ1). The run records now say for each of the 54
rows what the reading found (`main_text_read`), the work list counts rows given up
without it, and a test holds that count at 0. The review of that push asked for two
things more, both done with the next push: the PAINT-row quote of the corrected
assessment runs through the seed list, so that the fact the passage turns on is in a
quote, and `agrees` is defined by what bears on the verdict, since one such record
notes a leaf count that is off by one.

**Tenth merge with main (2026-11-23), made by another agent.** While this session was
down, the repository's merge agent merged main into the branch. Four family reviews
conflicted. It kept main's refined text and put the re-read's sentence and quotes after
it, which is not what the nine merges before had done: they had given every such row up.
In five rows main had changed something the re-read had edited (PTHR22573, PTHR31310,
PTHR43206, PTHR43452, PTHR43765). In one of them, PTHR43206, the merge reworded the
verified sentence to fit main's new text, and no record said so: the run record and the
history record went on describing a sentence that was no longer in the review. The
review of that merge asked for the rewording to be undone or recorded, and for a test
that would have caught it.

**Eleventh merge with main (2026-11-27).** Ten conflicts after 320 commits on main: nine
reviews and one import. Main's work on PAINT losses had changed eleven rows the re-read
had edited, mostly by naming the node for the loss. Each was set to main's text and
main's text read against the listing and the release tree. Seven rows keep the re-read's
sentence, put back word for word under main's text; in each the node main names is the
clade the sentence counts. Four are main's rows now: two PTHR24220 rows whose corrected
reason main's rewrite makes unnecessary, a PTHR43668 row to which main added a second
objection, and yeast PET100, whose disputed IBA is gone from GOA. That is 54 rows given
up over the merges and 12 kept under a change of main's, with 572 applied. The
PTHR43206 rewording was checked against the tree, kept, and recorded as a correction.
PET100's extract was made again from its new GOA file; no other gene with an extract
had its GOA file changed, and no family with a listing its PAINT slice. 56 more genes
and 35 more families from main got an extract or a listing. Three things changed in the
script. Every applied row now carries a digest of the review row its record vouches for,
and a test fails when the verdict, the reason or the tree quote of such a row is no
longer what was recorded. The same test compares the text each record says was applied
with the row's reason, word for word, and passes a difference only where a `correction`
says how the row was changed by hand: 558 of the 572 rows then applied held their text
and the other 14 were excused by a correction (24 applied rows carried one in all). A row
kept under main's text records what main changed and
what a reading of main's text found, as a row given up does. And the merge-time checks
that had lived in scratch files are commands: `changed-on-main`, `vouch` and `check`.

**Twelfth merge with main (2026-11-27).** Main moved 23 commits while the eleventh merge
was being checked, and conflicted again before it could be pushed: the docs navigation,
and the PTHR11748 review, where the review of human LDHD had rewritten two assessments
the re-read had edited and named the node for the loss. The commands of the eleventh
merge were enough this time. `changed-on-main` named the two rows; both were set to
main's text and main's text read against the listing and the release tree; the node main
names holds all thirteen SF119 leaves and no seed, as the sentences say; both sentences
went back word for word and `vouch` recorded the reading. That is 14 rows kept under a
change of main's, still 572 applied. Five more genes and three more families from main
got an extract or a listing (1,486 and 406).

**Thirteenth merge with main, by another agent (2026-11-29).** The pull request had been
green and approved for two days when main conflicted with it again, in three family
reviews, human PFKM and the quote baseline. The agent that tends stuck pull requests
merged main, 176 commits, and resolved the five files by hand. It kept main's text and
put the branch's tree material after it. For two rows that was the rule: PTHR11384 and
PTHR43206 hold main's text and the verified sentence word for word. In PTHR11822 main had
split two assessments in two and given the third another verdict, and the agent wrote
new sentences of its own to fit; in PFKM it also put back a quote main had removed. No
record said any of it. `check` named all five rows the same evening, and
`changed-on-main` listed the six main had changed. Main's texts were read against the
release tree: every node they name is what they say it is. PTHR11822 is main's review
again, whole, and its three rows are given up; PFKM has main's row with the verified
sentence and its two extract quotes, and not the quote main removed. That is 569 rows
applied, 57 given up over the merges and 16 kept under a change of main's. The extracts
of PFKM and yeast LPL1 were made again from the GOA files main had refetched, and 76
more genes and 17 more families from main got an extract or a listing (1,562 and 423).

- **Two re-reads of the same rows ran at once without knowing of each other.** Both were
  about the tree, both edited the reason of a `REMOVE` row, and sixteen rows had to be
  given up at the merge. Work of this kind should be announced where the other can see
  it before it starts.
- **A check that runs on part of the corpus says nothing about the rest.** The break
  above merged green and stayed invisible until a PR that validates everything met it.
  A source that other records quote needs its incoming quotes checked when it changes.
- **A long-lived branch pays for every day it stays open.** Nine merges in twelve days,
  each one a re-check of every applied row against a moving base. Where a re-read can
  land in small pieces, it should.
- **Giving a row up is an edit too.** A row taken from the other side of a merge loses
  whatever the re-read had made it say, and the rule that the row is the other side's
  says nothing about whether the other side's text is right. The text that replaces a
  given-up sentence is read against the same tree file, every time, and the record says
  so. A check made at one merge and skipped at the next was a habit, not a rule; it is a
  rule once something fails when it is skipped.
- **A record has to be checkable against the file it describes.** The run records said
  which sentence had been added to which row, and nothing compared the two. One merge
  by another agent was enough to make a record false without anyone seeing it. What a
  record vouches for is now a digest of the row, the text it says was applied is
  compared with the row's reason, and both comparisons are a test.
- **A check on files that others edit must not outlive the work it guards.** The
  first form of that test failed on any change to one of 572 review rows, on any
  branch. On this branch that is the point. On main, after the re-read has landed, it
  would have failed in the merge queue for every pull request that edits such a row,
  and main edits them several times a week. The test now binds only on the branch the
  re-read is in flight on and is skipped elsewhere, with the reason; the command
  reports the rows at any time. Found on re-reading the push, before it was merged.
- **Other agents will merge this branch.** The merge rule lived in this session's notes
  and scratch files, where the agent that made the tenth merge could not find it. A
  rule that only one session knows is not the repository's rule. It is in the README
  and in the script's commands now.
- **A rule in a README does not reach an agent that does not read it.** The thirteenth
  merge was made after the rule and the commands existed, by an agent that used neither.
  What caught it was the check, run by the session that owns the re-read when the merge
  woke it. CI could not have: it does not run the test suite on a pull request of more
  than 3,000 files. A merge by someone else is therefore read again as a matter of
  course, with `check` and `changed-on-main`, before anything is said about it.

---

## 2026-11-16 — Re-read with the tree: candidate genes and families

Asked to run the re-read as batches of agents. 278 gene rows (every gene with a row on the
candidate list) and all 386 disputed family node assessments were read against the tree
and checked by a second agent; 549 rows now quote their extract or listing and say what
the tree shows, and 113 are left for a curator, 26 of them because the review changed on
main between the reading and the merge. Results:
[tree-evidence.md](tree-evidence.md#the-re-read); method and run records:
[tree-rereview](tree-rereview/README.md).

What I would do the same way again, and what I would not:

- **Agents read; one script writes.** A checkout is 7.7 GB, so a worktree per agent does
  not fit. The agents return readings, and `tree_rereview.py` makes the edits from one
  checkout: quotes assembled from the extract's own sentences, one row's text changed at a
  time, the file reloaded and compared, the review validated and put back if it fails.
- **Give the reader a dossier and nothing else.** The first reader was given a 45-row
  dossier and leave to look around the repository. It spent 400k tokens exploring and
  returned nothing. With a 24-row dossier and an instruction to work from it alone, a
  reader finishes in two minutes.
- **The verifier earns its place.** It faulted about one reading in six, mostly a number
  or relation stated loosely, and it caught the cases where a row read as harmless hid a
  claim the tree contradicts.
- **A smaller model is not a substitute reader.** On two batches it agreed with the
  larger model on 38 of 43 readings and missed four of the five contradictions.
- **Seven in ten overrulings are not about the tree at all.** The extract's job there is
  to show that placement is not the issue.

Not done: the 61 gene batches with no candidate row, about 1,420 rows.

---

## 2026-11-10 — Tree and alignment evidence

Asked how deeply these reviews look at the full tree and the alignment, I counted the
artifacts committed behind every IBA row: 1.8% of 29,084 rows, and 4.5% of the 1,586 we
had overruled, had any tree or alignment artifact. The live PANTHER tree service timed
out from this environment, so the fix reads PANTHER's release files instead.

- **Tooling.** `just fetch-panther-release` (trees with events and branch lengths,
  family alignments, full-length sequences, node table), `just phylo <org> <GENE>`
  (`GENE-phylo.yaml`), `just phylo-family <PTHR>` (`<PTHR>-tree-nodes.yaml`). Format and
  limits: `docs/phylo.md`.
- **Checks.** `missing_tree_evidence`, `tree_evidence_other_row` and
  `missing_residue_evidence` in `just validate`; `NODE_TREE_EVIDENCE` in
  `just validate-families`. All advisory. A review row whose IBA has since been
  withdrawn from GOA is not asked for a quote: its extract has no row for it.
- **Backfill.** Extracts for the 1,184 genes whose review overrules an IBA row; node
  listings for 220 families.
- **Join.** `tree_evidence.py` joins all 29,101 reviewed IBA rows with their tree facts.
  Results, corrections and the 233 rows to re-review are in
  [tree-evidence.md](tree-evidence.md).
- **Three reviews re-read with the tree** (MYCTU and VIBCH `cds1`, human CIRBP): verdicts
  unchanged, reasons corrected, extracts quoted.

Two things found while building it, both now handled in the tool: a family's rows in
PANTHER's node table are not contiguous (its internal nodes and its leaves sit in
different places), and the alignment rows are trimmed to the model's match columns, with
selenocysteine written as `X`.

---

## 2026-12-23 — Every IBA row marked over-annotated re-judged against the PAINT tree

The same protocol as the removal pass below, applied to the 1,305 IBA rows whose review action
was MARK_AS_OVER_ANNOTATED. Of the 1,260 rows PAINT still propagates, 1,017 calls were upheld
on a stated ground (node deeper than its seeds 379, seed evidence overreaches 329, doubt on
the target 309), 242 changed action (117 kept as non-core, 68 removed, 28 too general, 24
modified, 5 accepted) and 1 could not be resolved. 45 rows are no longer propagated. The pass
ran in 47 reviewer batches, human first, followed by a reconciliation of rows that share a
node across batches. Record, tables and open items:
[overannotated-2026-11-24](overannotated-2026-11-24/README.md).

## 2026-11-21 — Every IBA removal re-judged against the PAINT tree

In November 2026 every IBA row a gene review marked `REMOVE` (788 rows in 561 reviews)
was re-judged against its PANTHER family tree and the PAINT node annotations. The
protocol, scripts and per-row records are in
[IBA_REVIEW/rereview-2026-11-21](rereview-2026-11-21/README.md).

| | Rows |
|---|---:|
| Live rows re-judged against the tree | 735 |
| REMOVE upheld | 658 |
| Action changed | 77 |
| PAINT no longer propagates the term | 53 |

A removal was upheld only on a ground that can be stated against the tree: loss or
divergence in the target's clade (359 rows), an IBD placed above the clade that holds
the experimental seeds (188), a seed annotation that is itself wrong (73), or a term
that does not exist in the target's lineage (38). Each upheld row names the PAINT
change it asks for and the node.

The 77 changed rows had been removed for reasons that are not grounds: no experimental
data on the gene, a short donor list, redundancy with another row, an obsolete term, or
a claim about where the seeds sit that the tree contradicts. Fifty-one became
`MARK_AS_OVER_ANNOTATED`, twelve `MODIFY`, nine `KEEP_AS_NON_CORE` and five `UNDECIDED`.
A reason that argued absence of evidence and cited no PAINT node changed action 31 percent
of the time (18 of 58 rows); a reason that cited a node, 7 percent (30 of 416).

### Scoring removals against later PAINT snapshots

A reviewed removal is a prediction about PAINT, and it can be scored. A script replays
each row's propagation through every dated PAINT snapshot of the pinned PANTHER release
(11 snapshots, September 2024 to August 2026) and dates the review's first `REMOVE`
from git history.

| Outcome | Rows |
|---|---:|
| Predicted: the review said REMOVE while PAINT still carried the term | 4 |
| Order undetermined: the review fell between two snapshots | 8 |
| Agreed after: PAINT had already dropped the term, and the review worked from a GOA file that still listed the row | 31 |
| Not a leaf: the gene is not on a readable tree | 8 |
| Still propagated | 737 |

The four predictions:

| Gene | Term | What PAINT did |
|---|---|---|
| human/CASP14 | positive regulation of neuron apoptotic process | added a loss |
| yeast/ACL4 | mitochondrion targeting sequence binding | withdrew the IBD |
| yeast/SIR3 | mitotic DNA replication checkpoint signaling | withdrew the IBD |
| yeast/LPL1 | monoacylglycerol lipase activity | moved the IBD off the lineage |

The 31 rows in the third line are independent agreement and not prediction: the
reviewer could not see PAINT's change, but PAINT made it first. Snapshots are months
apart, so only a loss record, which carries its own date, fixes the order to the day.

The 658 upheld removals are open predictions. Re-running
`upstream_outcomes.py` after each new snapshot scores them. It checks whether PAINT
dropped the term, and does not yet check whether PAINT's change is the one the row
asked for.

What this pass changed in how removals are reviewed, and the patterns it added to the
findings page (18 to 22), are on the [main page](../IBA_REVIEW.md#what-needs-action-now).

---

## 2026-11-11 — High-distance & shallow-parent IBA curation batches (Batches A–H: PRs #6213, #6236, #6271, #6289, #6482, #8197, #8255, and #8354)

Continued systematic triage of candidates surfaced by
`uv run python projects/IBA_REVIEW/single_organism_distance.py --candidates --all-regimes`
across eight 5-gene batches (**40 genes total**), refreshing the corpus-wide distance tables
in [`single-organism-distance.md`](single-organism-distance.md) across all **39,102 positive
GOA `IBA` rows** (**9,771 GOA genes**, **9,765 reviewed**; **5,484 non-self single-organism
IBAs**, **5,339 rated**; **11,866 rated non-self resolved IBA rows** with known donor lineages,
**12,025 incl. 159 in Tier 0**):

- **Batch A — Single-donor (`R1`) metabolic/vesicle role conflations & paralog sibling harmonization ([PR #6213](https://github.com/ai4curation/ai-gene-review/pull/6213)):**
  - `human/GNMT` (`GO:0006111 regulation of gluconeogenesis`, `R1` Tier 1 from mouse `Gnmt` `MGI:MGI:1202304` via `PTN001046627`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `rat/Gnmt`).
  - `human/PKM` (`GO:0032869 cellular response to insulin stimulus`, `R1` Tier 1 from rat liver `Pklr` `RGD:3336` via `PTN000212861`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `human/PKLR`, plus retirement of no-op self-replacement `MODIFY` rows and disputed PKM2 protein-kinase claims citing `PMID:26300261`).
  - `DANRE/fen1` (`GO:0030145 manganese ion binding`, `R1` Tier 3 from mouse `Fen1` `MGI:MGI:102779` via `PTN000871763`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `human/FEN1`).
  - `human/COPG1` & `human/COPG2` (`GO:0009306 protein secretion` from *Drosophila* `gammaCop` `FB:FBgn0028968` and `GO:0006888 ER to Golgi vesicle-mediated transport` from *S. cerevisiae* `SEC21` `SGD:S000005231` via `PTN000029440`; `KEEP_AS_NON_CORE`/`MODIFY` $\to$ `MARK_AS_OVER_ANNOTATED` as retrograde COPI role conflations).
- **Batch B — Shallow parent `IBA`/`IEA` terms refined from `KEEP_AS_NON_CORE` to `MODIFY` ([PR #6236](https://github.com/ai4curation/ai-gene-review/pull/6236)):**
  - `PSEAE/secF` (`GO:0015031 protein transport`, `R2` from *E. coli* `secD|secF` via `PTN000763987`, plus `IEA` parent terms $\to$ `MODIFY` to `GO:0043952 protein transport by the Sec complex`).
  - `yeast/PTM1` (`GO:0016020 membrane`, `R1` via `PTN000043866` and `IEA` $\to$ `MODIFY` to `GO:0000139 Golgi membrane` and `GO:0031901 early endosome membrane`).
  - `BACSU/spoVD` (`GO:0071555 cell wall organization`, `R1` from *E. coli* `ftsI` via `PTN000016686` and `IEA` $\to$ `MODIFY` to `GO:0042244 spore wall assembly` and `GO:0009252 peptidoglycan biosynthetic process`).
  - `DICDI/dmtA` (`GO:0032259 methylation`, `R1` Tier 6 from *Arabidopsis* `OMT1` via `PTN000419655` $\to$ `MODIFY` to `GO:0031148 DIF-1 biosynthetic process`).
  - `human/JAK1` (`GO:0035556 intracellular signal transduction`, `R1` Tier 4 from *Drosophila* `hop` via `PTN000786796`, plus `IEA`/`TAS` $\to$ `MODIFY` to `GO:0007259` and `GO:0019221`).
- **Batch C — Cross-kingdom organelle context, acentrosomal spindle divergence, and `KEEP_AS_NON_CORE` rationale cleanups ([PR #6271](https://github.com/ai4curation/ai-gene-review/pull/6271)):**
  - `DROME/nudE` (`GO:0007020 microtubule nucleation`, `R4` Tier 4 via `PTN000100519`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `worm/nud-2` and `EMENI/nudE`).
  - `SCHPO/pik3` (`GO:0005777 peroxisome`, `R1` Tier 3 from *S. cerevisiae* `VPS34` `SGD:S000004240` pexophagy context via `PTN000005955`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `worm/vps-34`).
  - `yeast/AHP1` (`GO:0005777 peroxisome`, `R3` Tier 5 via `PTN000046537`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `SCHPO/pmp20`).
  - `XENLA/gbx2` (`GO:0051960 regulation of nervous system development` rationale cleanup matching `human/GBX2`) & `yeast/YMR1` (`GO:0016020 membrane` rationale cleanup matching `human/MTMR12`).
- **Batch D — Deep-node eukaryotic/metazoan over-propagations, broad PPP5C/BSU1/PPEF ancestor lumping, and shallow parent `MODIFY` refinements ([PR #6289](https://github.com/ai4curation/ai-gene-review/pull/6289)):**
  - `human/TOMM20` (`GO:0016031 tRNA import into mitochondrion`, `R1` Tier 5 from *S. cerevisiae* `TOM20` `SGD:S000003314` via `PTN000277108`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `LINEAGE_OR_TAXON_MISMATCH` because yeast co-imports cytosolic $\text{tRNA}^{\text{Lys}}_{\text{CUU}}$ via pre-Msk1p/Tom20 whereas human mitochondria encode a complete 22-tRNA set including `MT-TK`; plus `GO:0030943` `MODIFY` $\to$ `GO:0140436` `propagation_review` and `IEA` `MODIFY` refinements).
  - `human/SGPP2` (`GO:0046839 phospholipid dephosphorylation`, `R1` Tier 5 from *S. cerevisiae* `LCB3` `SGD:S000001761` via `PTN000384324`; `KEEP_AS_NON_CORE` $\to$ `MODIFY` to `NTR` (`sphingoid base-1-phosphate dephosphorylation`, paired with a `proposed_new_terms` entry under `GO:0046839`) because `SGPP2` specifically dephosphorylates sphingoid-base 1-phosphates rather than glycerophospholipids (`PMID:12411432`), and `GO:0005783 endoplasmic reticulum` `IDA` $\to$ `ACCEPT` per the root-organelle policy).
  - `human/PFAS` (`GO:0005737 cytoplasm` and `GO:0006164 purine nucleotide biosynthetic process`, `R4` via `PTN008493809`; `ACCEPT` $\to$ `MODIFY` to `GO:0005829 cytosol` and `GO:0006189 'de novo' IMP biosynthetic process` as `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`).
  - `worm/pef-1` (`GO:0005634 nucleus`, retained as `REMOVE` with `propagation_review`, and `GO:0005829 cytosol`, `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `propagation_review`, both `R4` Tier 4 propagated at the broad `PP5/BSU1/PPEF` ancestor node `PTN001362369` from non-acylated soluble `PPP5C`/`BSU1`/`BSL1` phosphatases whereas *C. elegans* PEF-1 is constitutively myristoylated at Gly-2 and palmitoylated at Cys-3 to anchor at the plasma membrane and sensory ciliary axoneme, `PMID:11312268`, `PMID:39550471`; plus `IEA` `MODIFY` refinements).
  - `worm/sir-2.1` (`GO:0005637 nuclear inner membrane` and `GO:0033553 rDNA heterochromatin`, `R1` Tier 4 from human `SIRT1` `UniProtKB:Q96EB6` via `PTN000872223` at `Bilateria`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` because mammalian lamin-A inner-membrane and eNoSC nucleolar rDNA silencing complex localizations are not demonstrated for *C. elegans* SIR-2.1, which acts at subtelomeric and dosage-compensated X-chromosome chromatin, `PMID:19380489`, `PMID:22393255`; plus `GO:0016740` and `GO:0010468` `MODIFY` refinements).
- **Batch E — Legacy cross-supergroup ER-membrane over-propagation, vertebrate `TOP2A`/`TOP2B` subfunctionalization, obsolete GO replacement harmonization, and shallow `cytoplasm` / `pyrimidine` refinements ([PR #6482](https://github.com/ai4curation/ai-gene-review/pull/6482)):**
  - `human/DNAJC25` (`GO:0005789 endoplasmic reticulum membrane`, `R1` Tier 6 from *Oryza sativa* `ERDJ7` `UniProtKB:Q2QUP1` via legacy 2018 PAINT node `PTN002544518` shared between `PTHR44176` and `PTHR44653` at `Eukaryota`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `COMPARTMENT_OR_COMPLEX_MISMATCH` because rice donor `Q2QUP1` is a soluble ER-lumenal protein without transmembrane domains whereas human `DNAJC25` has three predicted transmembrane helices and stays at `GO:0016020 membrane` (`ACCEPT`) alongside `GO:0031072 heat shock protein binding` (`NEW` `IC`); plus `NO_FAILURE_NON_CORE` `propagation_review` on `GO:0006457 protein folding` from *S. cerevisiae* `ERJ5` `SGD:S000001937` on `PTN002544518`).
  - `worm/atg-18` (obsolete `GO:0034045 phagophore assembly site membrane` via `PTN000132136`; `MARK_AS_OVER_ANNOTATED` $\to$ `MODIFY` to `GO:7770114 phagophore membrane` with `TERM_SCOPING_PROBLEM`, harmonizing with sibling `human/WIPI2`, plus structured `propagation_review` on retained Tier 3–5 selective-autophagy and adaptor IBAs `GO:0030674`, `GO:0000425`, `GO:0044804`, and `GO:0061723`, and `ACCEPT` $\to$ `TOO_GENERAL` on `GO:0005737 cytoplasm` `IEA` and `IDA` rows per `projects/CYTOPLASM.md`).
  - `SCHPO/ura7` (`GO:0005737 cytoplasm`, `R1` Tier 5 from *Drosophila* `CTPsyn` `FB:FBgn0266452` via `PTN000167476`, plus `HDA` `PMID:16823372`, changed from `ACCEPT` $\to$ `TOO_GENERAL` because those rows' own evidence stops at `cytoplasm` while `GO:0005829 cytosol` and `GO:0097268 cytoophidium` are accepted on the review; and `GO:0019856 pyrimidine nucleobase biosynthetic process`, `R1` Tier 3 from *S. cerevisiae* `URA7` `SGD:S000000135` via `PTN000167473`, updated `MODIFY` replacement from `GO:0006221` `TOO_GENERAL` to `GO:0006241 CTP biosynthetic process` with `propagation_review`).
  - `human/GYG1` (`status: INITIALIZED` $\to$ `COMPLETE`; `GO:0005737 cytoplasm`, `R3` Tier 4 from `PomBase:SPAC5H10.12c|PomBase:SPBC4C3.08|PomBase:SPBC4C3.09|WB:WBGene00006863` via `PTN000127027`, plus `IEA` and 2 `ISS` rows, changed from `ACCEPT` $\to$ `TOO_GENERAL` with `propagation_review` alongside adding `GO:0042587 glycogen granule` as a `NEW` `IC` row and `ISS` `GO:0005634 nucleus` `propagation_review`).
  - `human/TOP2B` (`GO:0000819 sister chromatid segregation`, `R4` from single-`TOP2` invertebrate/fungal donors `FB:FBgn0284220|PomBase:SPBC1A4.03c|WB:WBGene00010785`, and `GO:0000712 resolution of meiotic recombination intermediates`, `R1` Tier 5 from *S. pombe* `top2` `PomBase:SPBC1A4.03c`, both on eukaryotic root node `PTN000018888`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `WRONG_ORTHOLOG_OR_PARALOG` and `FUNCTIONAL_DIVERGENCE` because pre-duplication mitotic/meiotic chromosome-segregation roles partition to vertebrate `TOP2A` `PTHR10169:SF14` whereas `TOP2B` `PTHR10169:SF36` diffuses into the cytosol during mitosis, `PMID:9049244`, and acts in interphase transcription and post-meiotic spermatid chromatin remodeling, `PMID:21228215`).
- **Batch F — Acentriolar *C. elegans* sensory-cilium divergence, P5A vs P5B ATPase tree-evidence resolution, and ortholog-supported `KEEP_AS_NON_CORE` retention (`awd`, `ATP13A1`, `DRG2`) ([PR #8197](https://github.com/ai4curation/ai-gene-review/pull/8197)):**
  - `worm/osm-6` (`GO:0005814 centriole`, `R1` Tier 4 from mouse `Ift52` `MGI:MGI:2387217` via `PTN000311746` at `Eukaryota`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `LINEAGE_OR_TAXON_MISMATCH` and `COMPARTMENT_OR_COMPLEX_MISMATCH` quoting `osm-6-phylo.yaml`, `PMID:9475731`, and `PMID:26124290`, because *C. elegans* `osm-6` is expressed exclusively in ciliated sensory neurons where centrioles are only transiently present at nascent ciliogenesis before degenerating, leaving mature OSM-6 at the acentriolar ciliary basal body `GO:0036064`, ciliary transition zone `GO:0035869`, and cilium / non-motile cilium `GO:0005929` / `GO:0097730`; plus `NO_FAILURE_CORE` `propagation_review` on the 4 core ciliary/IFT IBAs, `supporting_entities` synced across all 10 GOA `WITH/FROM` rows, and `NEW` `GO:0005198` updated from `IBA` to `IC` `PMID:22922713`).
  - `DROME/awd__P08879` (`GO:0005737 cytoplasm` `IBA` on `PTN000887110` and `IEA` changed from `ACCEPT` $\to$ `TOO_GENERAL` alongside adding `GO:0005829 cytosol` as `NEW` `IC` `PMID:1320004` per `projects/CYTOPLASM.md`; `GO:0005739 mitochondrion`, `R4` Tier 4 across 5 donor taxa on `Eukaryota` node `PTN000142925` including 1:1 ortholog *S. cerevisiae* `YNK1` `SGD:S000001550`—plus `ISS` from `UniProtKB:P36010`—retained as `KEEP_AS_NON_CORE` with `NO_FAILURE_NON_CORE` quoting `awd__P08879-phylo.yaml` and `PMID:12472466`, harmonizing with `SCHPO/ndk1` `PTHR11349:SF91` under `projects/ORGANELLES.md` Rule 3 because `awd` is the sole `PTHR11349` Group I NDPK leaf in *Drosophila*).
  - `human/PARD3B` (added verbatim `PARD3B-phylo.yaml` tree-evidence quotes—including adverse clade-membership sentences—on all 3 `MARK_AS_OVER_ANNOTATED` `PTN001046835` IBAs `GO:0000226`, `GO:0007155`, and `GO:0008104`, documenting the chordate duplication `PTN001818647` separating `PARD3` `PTHR16484:SF10` from `PARD3B` `PTHR16484:SF4`, plus structured `propagation_review` on all 7 remaining `PTN001046835` IBAs).
  - `human/ATP13A1` (upgraded `propagation_review` on `MODIFY` $\to$ `GO:0140567` Tier 5 `R1` IBAs `GO:0019829` on pre-`Eukaryota` duplication `PTN001944130` from *S. pombe* P5B paralog `cta5` `PomBase:SPAC29A4.19c` `PTHR45630:SF15` from `UNRESOLVED` $\to$ `PROPAGATION_BAD` and `GO:0015662` on `Eukaryota` P5A speciation node `PTN000643319` from 1:1 ortholog *Candida albicans* `SPF1` `CGD:CAL0000181174` `PTHR45630:SF7` from `UNRESOLVED` $\to$ `SOURCE_BAD` quoting `ATP13A1-phylo.yaml`, added `propagation_review` on all 5 retained IBAs including `NO_FAILURE_NON_CORE` on `R3` Tier 5 `GO:0006874 intracellular calcium ion homeostasis` on `PTN000643319` from three `Ascomycota` 1:1 orthologs `CGD:CAL0000181174|PomBase:SPACUNK4.07c|SGD:S000000757`, and synced `supporting_entities` across all GOA rows).
  - `human/DRG2` (added `NO_FAILURE_NON_CORE` `propagation_review` quoting `DRG2-phylo.yaml` on `R2` Tier 5 `GO:0002181 cytoplasmic translation` on `Archaea-Eukaryota` family root `PTN000193732` seeded by *S. cerevisiae* 1:1 `PTHR43127:SF2` ortholog `RBG2` `SGD:S000003405` and `PTHR43127:SF1` paralog `RBG1` `SGD:S000000034`, changed `GO:0005737 cytoplasm` `IEA` and `IDA` rows from `ACCEPT` $\to$ `TOO_GENERAL` per `projects/CYTOPLASM.md`, and synced `supporting_entities` across all GOA rows).
- **Batch G — Degenerate metazoan/fungal PEX12 RING allosteric-activator divergence, cryo-EM-resolved human PUS3 tRNA-only substrate specificity, mammalian `PARD3B` ortholog harmonization, and `cytoplasm` granularity refinements ([PR #8255](https://github.com/ai4curation/ai-gene-review/pull/8255)):**
  - `human/PEX12` (`status: IN_PROGRESS` $\to$ `COMPLETE`; `GO:0004842 ubiquitin-protein transferase activity`, `R1` Tier 6 from *Arabidopsis thaliana* `PEX12` `TAIR:locus:2100890` `PTHR12888:SF0` via `Eukaryota` family root `PTN000306679`—donor publication not inspected locally—changed from `ACCEPT` $\to$ `REMOVE` with `PROPAGATION_BAD`, `ROLE_CONFLATION`, `PSEUDO_OR_SUBACTIVITY_LOSS`, and `residue_claims_not_applicable` quoting `PEX12-phylo.yaml`, `PMID:24662292`, `PMID:35768507`, and `PEX12-uniprot.txt`, because human `PEX12` `PTHR12888:SF2` and fungal `Pex12` `Q04370` in `PTHR12888:SF0` carry a degenerate 5-Cys single-Zn RING domain lacking intrinsic E3 ligase activity—already curated as `NOT|enables GO:0061630` `IDA` `PMID:24662292`—and instead act as an allosteric activator `GO:1990757` of `PEX10`, while `core_functions[1]` retains `contributes_to_molecular_function: GO:0008320` alone and `ACCEPT` `NO_FAILURE_CORE` holds on `GO:0006513 protein monoubiquitination`, `GO:0005778`, `GO:0016558`, and `GO:1990429`; plus `IEA` `GO:0015031`/`GO:0046872` $\to$ `TOO_GENERAL` and bare `GO:0005515` `IPI` rows $\to$ `REMOVE`).
  - `human/PUS3` (`GO:1990481 mRNA pseudouridine synthesis`, `R1` Tier 5 `SAME_SF` on `Eukaryota` speciation node `PTN000124846` from 1:1 ortholog *S. cerevisiae* `DEG1`/`PUS3` `SGD:S000001895` `PTHR11142:SF5`, retained as `REMOVE` with structured `PROPAGATION_BAD` `propagation_review` quoting `PUS3-phylo.yaml` and `PMID:38996458` cryo-EM and `PUS3-/-` Pseudo-seq evidence; `GO:0005737 cytoplasm` `R1` Tier 5 on `PTN000124846` changed from `ACCEPT` $\to$ `TOO_GENERAL` per `projects/CYTOPLASM.md` alongside `GO:0005829 cytosol` `TAS`; `NO_FAILURE_CORE` `propagation_review` added on `GO:0009982`, `GO:0031119`, and `GO:0005634`; and shallow `IEA` rows `GO:0001522`, `GO:0009451`, and `GO:0016853` updated from `MARK_AS_OVER_ANNOTATED` $\to$ `TOO_GENERAL`).
  - `worm/pfd-6` (added `NEW` `IDA` `GO:0005829 cytosol` citing `PMID:30478249`, changed `GO:0005737 cytoplasm` `IBA` on `PTN000484524`, `IDA` `PMID:18062952`, and `IEA` rows from `ACCEPT` $\to$ `TOO_GENERAL` per `projects/CYTOPLASM.md`, and added `NO_FAILURE_CORE` `propagation_review` quoting `pfd-6-phylo.yaml` on `R1` Tier 4 `SAME_SF` `GO:0051087 protein-folding chaperone binding` from human `PFDN6` `UniProtKB:O15212` and `R4` Tier 4 `GO:0006457` and `GO:0016272`).
  - `HORSE/PARD3B` (added verbatim `PARD3B-phylo.yaml` tree-evidence quotes—including the adverse clade-membership sentence on `GO:0000226`—across all 3 `MARK_AS_OVER_ANNOTATED` `PTN001046835` IBAs `GO:0000226`, `GO:0007155`, and `GO:0008104`, updated `R1` Tier 4 `GO:0035091 phosphatidylinositol binding` from *Drosophila* `baz` `FB:FBgn0000163` from `UNDECIDED` $\to$ `KEEP_AS_NON_CORE` with `NO_FAILURE_NON_CORE` quoting `PARD3B-phylo.yaml` and `PARD3B-bioinformatics/RESULTS.md` PDZ2 conservation to harmonize with `human/PARD3B`, and added `propagation_review` on all remaining `PTN001046835` IBAs).
  - `human/ANKS6` (changed `GO:0005737 cytoplasm` `R1` Tier 4 `IBA` on `Opisthokonts` speciation node `PTN000066435` from *C. elegans* `gld-3` `WB:WBGene00001597` and `IEA` row from `ACCEPT` $\to$ `KEEP_AS_NON_CORE` with `NO_FAILURE_NON_CORE` quoting `ANKS6-phylo.yaml` and `ANKS6-deep-research-falcon.md`, removing `GO:0005737` from `core_functions` per `projects/CYTOPLASM.md`).
- **Batch H — Fungal mating-pheromone lineage mismatch (`FNTA`), `PANTHER19.0` Bud27/URI1 family-grafting over-propagation (`pfd-5` & `PFDN5`), vertebrate `DYRK2`/`DYRK3` clade-restricted nuclear activity (`mbk-2`), and `PFDN1` `cytosol` refinement ([PR #8354](https://github.com/ai4curation/ai-gene-review/pull/8354)):**
  - `human/FNTA` (`status: INITIALIZED` $\to$ `COMPLETE`; `GO:0007323 peptide pheromone maturation`, `R1` Tier 5 on `Eukaryota` speciation node `PTN000122903` from *S. cerevisiae* `RAM2` `SGD:S000001502` `PTHR11129:SF1`—donor yeast publication not inspected locally—changed from `KEEP_AS_NON_CORE` $\to$ `REMOVE` with `PROPAGATION_BAD` and `LINEAGE_OR_TAXON_MISMATCH` quoting `FNTA-phylo.yaml`, `PMID:8276393`, and `PMID:19246009`, because `GO:0007323` here denotes maturation of secreted CaaX-prenylated fungal mating peptide pheromones such as *S. cerevisiae* **a-factor**, absent in humans and other metazoans; plus `propagation_review` and `supporting_entities` synced across all 6 `IBA` rows).
  - `worm/pfd-5` & `human/PFDN5` (`GO:1990113 RNA polymerase I assembly`, `GO:1990114 RNA polymerase II core complex assembly`, and `GO:1990115 RNA polymerase III assembly`, `R1` Tier 5 on `Eukaryota` speciation node `PTN000293176` in `PTHR12674` from *S. cerevisiae* `BUD27` `SGD:S000001871` `P43573`, 796 aa—donor yeast publication not inspected locally—changed from `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `PROPAGATION_BAD`, `WRONG_ORTHOLOG_OR_PARALOG`, `FUNCTIONAL_DIVERGENCE`, and `COMPARTMENT_OR_COMPLEX_MISMATCH` quoting `pfd-5-phylo.yaml` / `PFDN5-phylo.yaml` and `PMID:32699605`, because `PANTHER19.0` places metazoan `URI1` (`O94763` / `Q966M4`) in separate family `PTHR15111` while grafting fungal `BUD27` into canonical prefoldin-5 family `PTHR12674` alongside true yeast prefoldin-5 `GIM5` `SGD:S000004559`, whereas in the eukaryotic prefoldin-like/R2TP complex `PFDL` canonical alpha subunits `PFD-3`/`PFD-5` and `PFDN3`/`PFDN5` are replaced by `URI1`/`Bud27` and `UXT`; plus `GO:0005737 cytoplasm` `ACCEPT` $\to$ `KEEP_AS_NON_CORE` on `worm/pfd-5`—noting `PMID:30478249` imaged `PFD-6::GFP` rather than `PFD-5`—and `ACCEPT` $\to$ `TOO_GENERAL` on `human/PFDN5` per `projects/CYTOPLASM.md`).
  - `human/PFDN1` (added `NEW` `IC` `GO:0005829 cytosol` citing `PMID:9630229` and `PMID:30955883`, changed `R1` Tier 4 `GO:0005737 cytoplasm` from *C. elegans* `pfd-1` `WB:WBGene00007443` via `PTN002325135` from `ACCEPT` $\to$ `TOO_GENERAL` with `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`, added `propagation_review` on obsolete `GO:0051082` `MODIFY` $\to$ `GO:0044183` and retained `GO:0006457`/`GO:0044183` IBAs, and updated bare `GO:0005515` `IPI` rows to `REMOVE`).
  - `worm/mbk-2` (`GO:0005634 nucleus`, `R2` Tier 4 `CROSS_SF` on `Metazoa-Choanoflagellida` speciation node `PTN001173333` from human `DYRK2` `UniProtKB:Q92630` `PTHR24058:SF51` and `DYRK3` `UniProtKB:O43781` `PTHR24058:SF35` inside chordate duplication clade `PTN000624614`—donor human publications not inspected locally—changed from `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED` with `PROPAGATION_BAD`, `COMPARTMENT_OR_COMPLEX_MISMATCH`, and `FUNCTIONAL_DIVERGENCE` quoting `mbk-2-phylo.yaml`, `PMID:16338136`, and `mbk-2-deep-research-wormbase.md`, because *C. elegans* MBK-2 `PTHR24058:SF112` sits outside `PTN000624614` and acts at the oocyte cortex, cytoplasm, germline P granules, and mitotic centrosomes/spindle/chromosomes rather than in an interphase nucleus; `GO:0005737 cytoplasm` `IBA` and 3 `IDA` rows changed from `ACCEPT` $\to$ `TOO_GENERAL` per `projects/CYTOPLASM.md`; and two bare `GO:0005515` `IPI` rows `PMID:19879147`/`PMID:19879842` carrying mis-ID'd `GO:0140663` changed to `REMOVE` under `protein_binding_policy`).
  - *Follow-up PAINT family-review targets (deferred from gene-slice PR per parallel-slice guidance)*: `PTHR11129` `PTN000122903`/`GO:0007323` (restrict to Fungi), `PTHR12674` `PTN000293176`/`GO:1990113–1990115` (restrict to `BUD27` leaf/clade), and `PTHR24058` `PTN001173333`/`GO:0005634` (add node assessment to existing `interpro/panther/PTHR24058/PTHR24058-review.yaml`, restricting nuclear propagation to `PTN000624614`).

**Synthesized impression across Batches A–H:** The remaining `--candidates --all-regimes` hits fall cleanly into three buckets:
1. **True biological over-propagations (`MARK_AS_OVER_ANNOTATED` / `REMOVE`, or paralog-source `MODIFY` with `PROPAGATION_BAD`)** driven by (a) lineage-specific catalytic-subactivity loss, substrate specialization, or organelle/metabolic divergence seeded deep at `Eukaryota`/`Opisthokonta`/`Bilateria` (`FNTA` fungal mating `peptide pheromone maturation` from yeast `RAM2` to human `FNTA`, `PEX12` autonomous E3 `ubiquitin-protein transferase activity` from *Arabidopsis* `PEX12` to degenerate 5-Cys single-Zn RING human `PEX12` that acts only as an allosteric PEX10 activator, `PUS3` `mRNA pseudouridine synthesis` from yeast `DEG1` to homodimeric human `PUS3` restricted by L-shaped tRNA geometry, `osm-6` centriole from mouse `Ift52` to *C. elegans* sensory neurons whose centrioles degenerate during ciliogenesis, `DNAJC25` ER membrane from soluble ER-lumenal rice `ERDJ7` across legacy merged node `PTN002544518`, `TOMM20` tRNA import from yeast, `pik3`/`AHP1` peroxisome, `sir-2.1` mammalian lamin-A/eNoSC sub-compartments), (b) broad PANTHER ancestor nodes or cross-family grafting splits that lump distinct subfamilies, paralogous assemblies, or pre-duplication single-copy orthologs (`pfd-5` and `PFDN5` inheriting Rpb5-dependent nuclear `RNA polymerase I/II/III assembly` from 796-aa fungal URI1 homolog `BUD27` grafted into canonical prefoldin-5 family `PTHR12674` while metazoan `URI1` sits in `PTHR15111`, `mbk-2` inheriting interphase `nucleus` from chordate duplication clade `PTN000624614` `DYRK2`/`DYRK3`, `TOP2B` inheriting mitotic/meiotic chromosome segregation from single-`TOP2` fungal/invertebrate donors on `PTN000018888`, `ATP13A1` P5A transmembrane-helix dislocase `PTHR45630:SF7` inheriting monoatomic cation transport `GO:0019829` from *S. pombe* P5B paralog `cta5` `PTHR45630:SF15` at pre-`Eukaryota` duplication `PTN001944130`, `pef-1` lipid-anchored ciliary RdgC/PPEF lumped with soluble nuclear/cytosolic PP5/BSU1 at `PTN001362369`), or (c) experimental assay/indirect-effect conflations on a donor (`ATP13A1` `GO:0015662` from pleiotropic fungal `SPF1` phenotypes on `PTN000643319` as `SOURCE_BAD`, `GNMT` gluconeogenesis, `PKM` liver `Pklr` insulin response, `COPG1`/`COPG2` retrograde COPI vs anterograde ER-to-Golgi/secretion).
2. **Valid homology transfers of overly general or obsolete GO terms (`MODIFY` or `TOO_GENERAL` with `TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`)** where earlier reviews used `KEEP_AS_NON_CORE`, `ACCEPT`, or `MARK_AS_OVER_ANNOTATED` while a more specific `is_a`/`part_of` descendant or replacement term is supported (`PFDN1`, `PFDN5`, `mbk-2`, `FNTA`, `PUS3`, `pfd-6`, `awd`, `DRG2`, `PFAS`, `ura7`, `GYG1`, `atg-18`, `secF`, `PTM1`, `spoVD`, `dmtA`, `JAK1`) or where a specific child term (`NTR: sphingoid base-1-phosphate dephosphorylation` under `GO:0046839` for `SGPP2`) is needed in `proposed_new_terms`.
3. **Valid deep ortholog-supported `KEEP_AS_NON_CORE` conservation (`NO_FAILURE_NON_CORE`) across `R1`, `R2`, `R3`, and `R4`** where `--candidates --all-regimes` matched skeptical caveats in `reason` noting secondary or pleiotropic context rather than propagation failure (`human/PARD3B` and `HORSE/PARD3B` `R1` Tier 4 `GO:0035091` and `GO:0016324` from *Drosophila* `baz`, `ANKS6` `R1` Tier 4 `GO:0005737` from *C. elegans* `gld-3` and `worm/pfd-5` `R4` Tier 4 `GO:0005737` per `projects/CYTOPLASM.md`, `DRG2` `R2` Tier 5 `GO:0002181` from yeast 1:1 ortholog `RBG2` + paralog `RBG1`, `ATP13A1` `R3` Tier 5 `GO:0006874` from three `Ascomycota` 1:1 `SPF1`/`cta4` orthologs, and `awd` `R4` Tier 4 `GO:0005739` from 5-taxon node `PTN000142925` including 1:1 ortholog `YNK1` under `projects/ORGANELLES.md` Rule 3).

---

## 2026-11-06 — Donor-support topology regimes ($d_{\text{MRCA}}$ vs $d_{\text{LCA}}$) and single-clade jump audit

Extended [`single_organism_distance.py`](single_organism_distance.py) (`--regimes`, `--all-regimes`) and
[`single-organism-distance.md`](single-organism-distance.md) across all 28,945 positive GOA
`IBA` rows (7,337 GOA genes; 3,988 non-self single-organism IBAs, 3,890 rated; 5,422 non-self
multi-organism resolved IBAs, 5,356 rated) to compare the **donor-set MRCA clade depth
($d_{\text{MRCA}}$)** against the **closest donor–target LCA depth ($d_{\text{LCA}}$)** across
all 9,090 rated non-self resolved IBA rows with known donor lineages (9,246 incl. 156 in Tier 0),
deduplicating dual-namespace seed tokens (`canonical_seed_gene`) and cross-tabulating with
PANTHER subfamily status (`SAME_SF` vs `CROSS_SF`):

1. **R1 — Single donor gene (`1 taxon, 1 distinct seed`, $n = 3{,}139$)**: **12.7% Fail**, **4.7% `REMOVE`** (7.6% Refine).
2. **R2 — Multi-paralog single taxon (`1 taxon, >= 2 distinct seeds`, $n = 744$)**: **12.5% Fail**, **4.7% `REMOVE`** (7.0% Refine) — confirming that multiple co-annotated paralogs in a single donor organism do not reduce over-propagation risk overall, and reverse above `R1` in Tiers 3–4 (**19.2% Fail, 6.9% `REMOVE`**, $n = 261$, vs **13.2% Fail** in `R1`) and small-$n$ Tier 6 plant-to-fungi/animal jumps (**48.0% Fail, 24.0% `REMOVE`**, $n = 25$).
3. **R3 — Multi-species single-clade jump (`>= 2 taxa`, $d_{\text{MRCA}} > d_{\text{LCA}}$, $n = 1{,}262$)**: **11.2% Fail**, **4.0% `REMOVE`** (7.0% Refine) — demonstrating that multi-species IBAs whose donors all coalesce inside a single donor clade before jumping to the target (e.g., `mouse` + `rat` $\to$ `worm`/`yeast`, `worm` + `fly` $\to$ `human`, or two bacteria $\to$ `human`) fail at nearly twice the rate of phylogenetically bracketed transfers (**12.0% vs 5.4% Fail** in Tiers 3–4; **15.2% vs 7.9% Fail** in Tiers 5–7).
4. **R4 — Phylogenetically bracketed multi-species (`>= 2 taxa`, $d_{\text{MRCA}} \le d_{\text{LCA}}$, $n = 3{,}945$)**: **5.8% Fail**, **2.1% `REMOVE`** (7.6% Refine) overall, splitting into **3.0% Fail (`1.4% REMOVE`, $n = 1{,}353$; strict all-donor match: 3.1% Fail, `1.4% REMOVE`, $n = 795$)** for `R4 + SAME_SF` vs **9.9% Fail (`3.7% REMOVE`, $n = 1{,}182$)** for `R4 + CROSS_SF` when the target and resolved donors sit in different PANTHER subfamilies.

Following the merge of the single-organism sibling harmonization and high-distance re-review
batches ([PR #5857](https://github.com/ai4curation/ai-gene-review/pull/5857) and
[PR #5861](https://github.com/ai4curation/ai-gene-review/pull/5861)), audited retained high-distance
Regime 2, Regime 3, and `R4 + CROSS_SF` rows and identified **5 additional candidate genes** for curation re-review ([PR #6157](https://github.com/ai4curation/ai-gene-review/pull/6157)):
- `ANOGA/DNAAF1` (`GO:0007368 determination of left/right symmetry`, Regime 3 Tier 4 jump from `Euteleostomi` donors `Danio rerio|Homo sapiens` via `PTN002915666`; `KEEP_AS_NON_CORE` $\to$ `REMOVE`).
- `human/ASAH2` (`GO:0042759 long-chain fatty acid biosynthetic process`, Regime 3 Tier 7 jump from `Bacteria` donors `M. tuberculosis|P. aeruginosa` via `PTN004377481`; `ACCEPT` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `DANRE/asah2`).
- `human/PARD3B` (`GO:0007155 cell adhesion`, a Regime 3 Tier 4 jump from `Ecdysozoa` donors `C. elegans par-3|D. melanogaster baz`, and `GO:0000226 microtubule cytoskeleton organization`, a Regime 4 Tier 1 `CROSS_SF` transfer from `FB:FBgn0000163|MGI:MGI:2135608|WB:WBGene00003918` across the vertebrate `Pard3` `SF10` vs `Pard3b` `SF4` duplication via `PTN001046835`; `KEEP_AS_NON_CORE` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `HORSE/PARD3B`).
- `worm/pdr-1` (`GO:0005783 endoplasmic reticulum` and `GO:0005794 Golgi apparatus`, Regime 3 Tier 4 jump from `Euarchontoglires` donors `Homo sapiens|Rattus norvegicus` via `PTN000188399`; `UNDECIDED` $\to$ `MARK_AS_OVER_ANNOTATED`, harmonizing with `DROME/park`).
- `human/ABHD2` (`PTHR10794:SF45`; `GO:0051792 medium-chain fatty acid biosynthetic process` from 3 *S. cerevisiae* fermentation esterase paralogs `EHT1|EEB1|YMR210W` `SGD:S000000381|SGD:S000004823|SGD:S000006016` and `GO:0051793 medium-chain fatty acid catabolic process` from `SGD:S000000381|SGD:S000006016` via `PTN000082647`, Regime 2 Tier 5; `KEEP_AS_NON_CORE` $\to$ `REMOVE` on `GO:0051792` and `MARK_AS_OVER_ANNOTATED` on `GO:0051793`).

---

## 2026-10-28 — Quantitative phylogenetic distance analysis for single-organism IBAs

Built [`single_organism_distance.py`](single_organism_distance.py) and
[`single-organism-distance.md`](single-organism-distance.md) to quantify how far up and
down the tree single-organism IBAs travel across all 25,298 positive GOA `IBA` rows
(6,382 GOA genes, 6,379 reviewed; 3,517 non-self single-organism IBAs across 2,165 genes;
3,433 rated: 3,426 with resolved donor lineage and 7 in `Tier 0`). Defined four
complementary metrics and separated **Propagation Failure (`Fail` = `REMOVE` +
`MARK_AS_OVER_ANNOTATED`)** from **Term Granularity Refinement (`Refn` = `MODIFY` +
`TOO_GENERAL`)**:

1. **Taxonomic LCA Clade Depth ($d_{\text{LCA}}$) & Branch Steps ($s_{\text{up}} + s_{\text{down}}$):**
   Propagation failure (`% Fail`) rates climb from **8.0%** (`REMOVE` **2.6%**, 14.0% total
   downgraded, $n = 1{,}346$) in close clades (Tier 1) and **12.2%–13.6%** (`REMOVE`
   **4.6%–5.9%**) in phylum/Bilateria splits (Tiers 3–4; small-$n$ Tier 2 has $n = 73$ with
   1.4% Fail, 0.0% `REMOVE`, and 16.4% `MODIFY`/`TOO_GENERAL` refinement) to **13.7%**
   (`REMOVE` **5.4%**, $n = 735$) across Opisthokonta/Amorphea (Tier 5), **19.3%**
   (`REMOVE` **10.8%**, $n = 83$) at Eukaryota root (Tier 6), and **22.6%** (`REMOVE`
   **15.0%**, 31.6% total downgraded, $n = 133$) at `LUCA` (Tier 7).
2. **Excess PAINT Node Depth ($\Delta_{\text{depth}} = d_{\text{LCA}} - d_{\text{PTN}}$):**
   Calibrated on close donor–target pairs ($d_{\text{LCA}} \ge 6$, $n = 1{,}538$ total: 785 in
   cached PAINT families with an explicit node taxid, 226 in cached families with an unrecorded
   blank `taxon:` in `*-paint.tsv`, and 527 uncached), single-organism IBAs whose `IBD` was placed at
   `LUCA`/`Eukaryota`/`Opisthokonta` ($d_{\text{PTN}} \le 1$, $n = 121$) or intermediate
   pre-vertebrate clades ($2 \le d_{\text{PTN}} \le 5$, $n = 252$) have a **7- to 8-fold
   higher `REMOVE` rate** (**4.1%** and **3.6%**, with **8.3%** and **7.1%** Fail, **14.9%** and
   **13.9%** downgraded) than those scoped within the clade/Vertebrata ($d_{\text{PTN}} \ge 6$,
   $n = 412$: **0.5%** `REMOVE`, **6.6%** Fail, **13.6%** downgraded). Rows with an unrecorded blank
   `taxon:` string ($n = 226$) show **8.4%** Fail and **4.9%** `REMOVE` (**12.4%** downgraded).
3. **PANTHER Subfamily Dilution (`CROSS_SF` vs `SAME_SF`):** Crossing a PANTHER subfamily
   boundary increases the propagation failure rate and nearly doubles the `REMOVE` rate
   (7.4% $\to$ 10.6% Fail, 2.3% $\to$ 4.2% `REMOVE` in close/moderate taxa, $n = 430$ vs
   $n = 189$; 12.3% $\to$ 19.1% Fail, 5.8% $\to$ 8.7% `REMOVE` in distant taxa, $n = 260$
   vs $n = 277$).
4. **Exact TreeGrafter Tree Steps & Duplications (`steps_from_ibd`, `duplication_on_path`):**
   Across all 383 rated single-taxon `IBD` paths in `projects/TREEGRAFTER/graft_paths_all.tsv`
   (which audits reviewed TreeGrafter `IEA` graft paths on non-PANTHER species, with $n = 2$
   direct row overlap with GOA `IBA` annotations), crossing a duplication node on `< 10` step
   paths raises the failure rate from **12.9%** (`REMOVE` **4.8%**, $n = 209$) to **17.3%**
   (`REMOVE` **8.0%**, $n = 162$), and to **20.0%** (`REMOVE` **10.0%**, $n = 10$) on paths of
   $\ge 10$ tree steps with duplication.

*Note on circularity*: Because existing review actions were generated under `IBA_REVIEW.md`
guidelines that already instruct reviewers to scrutinize cross-kingdom and deep-node
propagations, these rates partly reflect reviewer policy rather than an independent ground
truth. However, auditing the retained rows with `--candidates` (which flags Tier 4–7
`ACCEPT`/`KEEP_AS_NON_CORE` rows whose existing `reason` text matches 13 skeptical keywords,
supplemented by PANTHER family/ortholog consistency sweeps) reveals inconsistencies where
earlier reviews left high-distance over-propagations at `ACCEPT` or `KEEP_AS_NON_CORE`.

Used `--candidates` together with PANTHER family/ortholog consistency sweeps to **identify 15
candidate genes for re-review** (submitted in partitioned follow-up PRs
[#5703](https://github.com/ai4curation/ai-gene-review/pull/5703) and
[#5704](https://github.com/ai4curation/ai-gene-review/pull/5704)) where high-distance
single-organism IBAs had been left at `ACCEPT` or `KEEP_AS_NON_CORE` despite biological or
ortholog-review evidence of over-propagation:
- **Tier 7 / Tier 6 batch (8 genes, [PR #5703](https://github.com/ai4curation/ai-gene-review/pull/5703)):**
  `human/MDH1` (`GO:0006099` TCA cycle from *M. tuberculosis* `mdh` via `PTN000600336`),
  `BACSU/sigF` (`GO:0000976` transcription cis-regulatory region binding from an *Arabidopsis* plastid sigma factor `TAIR:locus:2084420` via `PTN000779307`),
  `human/IDI1` & `human/IDI2` (`GO:0009240` IPP biosynthesis from *Arabidopsis* `IPP1` `AT5G16440` via `PTN000853999`),
  `SCHPO/SPAC11D3.09` & `SCHPO/SPAPB24D3.03` (`GO:0009446` putrescine biosynthesis from *Arabidopsis* agmatinases via `PTN000144486`),
  and `SCHPO/SPAC17G8.02` & `SCHPO/SPBC1683.06c` (`GO:0006152` purine nucleoside catabolic process, single-organism *Arabidopsis* `NRH1`/`NRH2` IBA via `PTN000266727`, plus multi-organism `GO:0008477` purine nucleosidase activity on the same node).
- **Tier 5 / Tier 4 batch (7 genes, [PR #5704](https://github.com/ai4curation/ai-gene-review/pull/5704)):**
  `human/ATG4D`, `human/ATG2B`, & `DICDI/atg1` (`GO:0034727`
  piecemeal microautophagy of the nucleus from *S. cerevisiae* `ATG4`/`ATG2`/`ATG1` via `PTN002503342`/`PTN000324023`/`PTN000681273`),
  `SCHPO/cit1` (`GO:0005975` carbohydrate metabolic process from human `CS` via `PTN000201223`),
  `SCHPO/lsb6` (`GO:0005802`, `GO:0007030`, `GO:0007032` from *Drosophila* `Pi4KIIalpha` via `PTN000305230`),
  `SCHPO/oar2` (`GO:0048038` quinone binding from human `CBR4` via `PTN002449501`), and
  `human/HSPB2` (`GO:0042026` protein refolding from *Drosophila* sHSPs via `PTN000897708`).

---

## 2026-08-26 — Systematic MSA pass over the pseudo-enzyme backlog

The (e) pass built the first MSAs but only for Argonautes and CRMP; every other
`PSEUDO_OR_SUBACTIVITY_LOSS` claim in the corpus (~53 rows, ~35 genes) still rested on
UniProt text or an LLM assertion. `catalytic_residue_check.py` generalizes the method and
this pass ran it on all 17 targets where a catalytic reference with annotated active-site
features exists. Full table: [msa/RESULTS.md](msa/RESULTS.md).

**13 confirmed.** Notably three that were *named open items*: **PGRPLC**, excluded in pass
(e) for want of exactly this check (H→A310, C→S429 — reproducing an OpenScientist claim
position-for-position); **UBAC2**, whose Pattern 7 caveat said the residue loss was only
inferred (S→L131, H→A183); and **Epe1**, the project's founding example, never before
aligned against its own IBA donors (KDM2A/KDM2B) — Fe ligand His284→**Tyr370**, matching
UniProt's text exactly. Also cts2 (GH18 Glu→Asn166, again matching an OpenScientist claim),
SEPHS1 (catalytic Sec/Cys→Thr with the whole ATP/Mg site intact), CPS1 (GATase nucleophile
Cys→Ser, which is *why* it uses ammonia), KDX1 (β3 lysine→Arg, canonical pseudokinase),
SSZ1, wago-4, ADGB, ADPRHL1, AKTIP, and Arabidopsis CRY1.

**4 not supported as stated — the new lesson.** CASP12, LPA, AZIN1 and HSPA13 all have
**fully intact** catalytic sites. None of their conclusions is clearly wrong (truncation;
a blocked zymogen activation junction; loss of substrate rather than catalytic contacts;
a substrate-binding-domain defect) — but the *reason recorded* was wrong in every case.

**Lesson 13, added below**: "lacks the catalytic residues" is the cheapest sentence in
this project to write and one of the easiest to get wrong. On this sample it was wrong
24% of the time, always in the direction of asserting a mechanism that sounded right for
a protein that genuinely is inactive. Verify the residue, or describe the defect you can
actually support.

**Two method traps worth recording.** My first PGRP run used Q9VXN9 as the "PGRP-LB"
positive control; it is PGRP-**LE**, itself non-catalytic, which made the controls look
degenerate too — always verify the identity of a positive control, not just its label.
And fetching UniProt features with `?fields=ft_act_site` silently returns **zero**
features, which makes every reference look unannotated; use the plain `.json` endpoint.

---

## 2026-06-20 (e) — Final sweep + first actual MSAs

**MSAs (finally — addressing the standing gap).** Through passes (a)–(d) I never built
an alignment; "missing catalytic residue" rested on UniProt CAUTION text. Built a
reproducible FAMSA pipeline ([msa/](msa/RESULTS.md), `pyfamsa` under `uv`) that
pulls catalytic-residue *positions* live from UniProt feature tables and inspects them:
- **Argonautes**: AGO2 tetrad intact (D/D/H); AGO4 has **two** substitutions (D669G,
  H807R) → confirms no slicer activity. Bonus nuance: **AGO3 retains the tetrad**, so the
  blanket "only AGO2 has the residues" framing would have been wrong — the MSA corrected it.
- **CRMP/DPYSL**: all five paralogs have lost the carbamylated catalytic **Lys159** (→L/M/Q)
  plus Zn-coordinating His/Asp vs active DPYS — first-hand confirmation of the CAUTION.
This is the lesson-5 / lesson-9 method applied properly; cited from Pattern 7.

**Final sweep of remaining ~38 REMOVE stragglers.** Added the clearly-verified ones:
- Pseudo-enzyme (Pattern 7): **CASP12** (UniProt RecName "Inactive caspase-12") and
  **Serpinh1/HSP47** (non-inhibitory serpin; collagen ER chaperone).
- Regulator/effector (Pattern 15): **sigF/sigG/sigK** sigma factors given RNA-polymerase
  catalytic activity — a specificity subunit assigned the holoenzyme's catalytic activity
  (belongs to RpoB/RpoC).

**Excluded for insufficient verification (discipline):** PGRPLC/PGRPS1 (the PGRP/amidase-2
family has both catalytic and non-catalytic members; flagging amidase activity needs the
same residue check I did for CRMP — not done). Left in backlog with UQCRC1.

**Remaining backlog** is now heterogeneous singletons (e.g. lgg-1 GABA-receptor binding,
ubl-5 protein-tag activity, bbs-1 patched/smoothened binding, CFTR basolateral PM,
generic metal/calcium-binding over-annotations) — no further coherent clusters; returns
have diminished.

---

## 2026-06-20 (d) — Fifth pass: biological-process cluster

Triaged the 53 BP REMOVE candidates (44 genes). Verified each flagship against UniProt
+ WITH/FROM + (where cited) cached papers. Two new patterns, two reinforced.

**New Pattern 14 — lineage-inappropriate / cross-kingdom process transfer** (largest BP
class): TOLL9 inflammatory response ← human TLR4 (O00206); ndhA/D/K aerobic respiration
(UniProt: chloroplastic NDH, plastid); che-3 cilium motility (dynein-2 IFT; worm cilia
non-motile); D7r2/r4/r5/L1 smell perception (UniProt: blood-feeding salivary proteins);
sta-2 JAK-STAT (no JAK in worms; from fly/mouse STATs); fshr-1 hormone signaling (no
gonadotropins); HEN1 piRNA processing (plant; metazoan over-transfer); DpuGr29 male
courtship (Drosophila-specific term).

**New Pattern 15 — regulator/effector & direct/downstream conflation**: lys-7 (AMP
effector, not a signal transducer); SIR3 (represses origins ≠ replication initiation);
UBP3 (regulation of protein stability is downstream of its DUB activity).

**Reinforced Pattern 8 (sub-activity)**: worm pseudo-sHSPs — hsp-12.3/hsp-12.6 have *no*
chaperone activity (PMID:9744800 title verbatim), stronger than CRYAA. **Reinforced
Pattern 12 (mis-grouping)**: opa1/eat-3 peroxisome fission on mitochondrial-fusion OPA1
(DRP1-branch transfer); YAR1 transcription term on an RPS3-binding 40S-biogenesis factor;
ACL4 mito-import by TOM70-family over-transfer; plus BP versions of the PIWI/germ-granule
cluster (pgl-1 mRNA splicing/export, glh-4 SSU-rRNA maturation).

**Noted but not separately featured (paralog conflation, already a known pattern):**
mid1←mid2 (septin ring), Ang2←angiogenin/AMP paralogs, csr-1 (cell-differentiation IBA
traceable to a nuclear-receptor node, not the Argonaute — a wrong-grouping case I left
out pending tighter confirmation of the source).

---

## 2026-06-20 (c) — Fourth pass: the generic-localization cluster (two-sided)

Triaged the 32 generic-localization REMOVE candidates (cytoplasm 10, nucleus 7,
plasma membrane 6, mitochondrion 2, membrane 2, cytosol 2, peroxisome/Golgi/nucleoplasm
1 each). First fetched the **GO:0005737 definition** — it subsumes membrane-bounded
organelles — which split the cluster cleanly:

**Valid REMOVEs (mutually-exclusive compartment) → added as Pattern 13 Tier A:**
nucleus on cytoplasmic PIWI/Argonaute (PIWIL1, prg-1, wago-1, glh-1; WITH/FROM
includes nuclear-acting Piwi orthologs), nucleus on ER-kinase EIF2AK3 and on BIRC6,
plasma membrane on ribosome-associated chaperones SSB2/SSZ1, nucleoplasm on BAIAP2L2,
peroxisome on PIK3C3, cytoplasm on strictly-nuclear rqh1/HDA1, cytoplasm on secreted
SCGB1A1.

**Reviewer over-reaches (cytoplasm subsumes the organelle) → Pattern 13 Tier B, NOT
flagged:** "cytoplasm" REMOVE on Aga/GLA (lysosome), DHCR24 (ER), ISCA1/ATP5IF1/gtpbp3
(mito); "membrane" REMOVE on flvcr2a (a multi-pass membrane transporter). These
should be UNDECIDED/KEEP.

**Self-correction:** HINT2 (added in pass (b) as a wrong-paralog "cytoplasm" case) is
itself a Tier-B over-reach — mitochondrion ⊂ cytoplasm, so "cytoplasm" isn't strictly
wrong. Removed HINT2 from the findings table.

Net lesson: localization is where reviewers (me included) most often over-flag, because
"cytoplasm"/"membrane" are broad subsuming terms. Roughly a third of this cluster were
reviewer over-reaches rather than bad IBAs.

---

## 2026-06-20 (b) — Third pass: WITH/FROM-driven triage of the backlog

Worked through more of the ~167 un-triaged REMOVE candidates, this time leading
with the WITH/FROM column and confirming each against UniProt + family. Added 11
verified examples and **two new patterns** (mis-grouping revealed by WITH/FROM;
extended pseudo-enzyme + substrate/neofunctionalization sets).

**Added (verified):**
- **Pseudo-enzyme** — **AKTIP** (UniProt CAUTION: *"Lacks the conserved Cys residue
  necessary for ubiquitin-[conjugation]"*; UEV pseudo-E2) and **DPYSL4** (fourth
  CRMP-family member on the same non-catalytic basis as DPYSL2/3/CRMP1).
- **Substrate / neofunctionalization** — **SAMD8/SMSr** (UniProt: makes ceramide
  phosphoethanolamine from PE, not sphingomyelin from PC — *"The larger PC prevents
  an efficient fit in the enzyme's catalytic pocket"*) and **CPT1C** (UniProt RecName
  *"Palmitoyl thioesterase CPT1C"*; lost the ancestral carnitine-transferase activity).
- **Mis-grouping (WITH/FROM-confirmed)** — Tier A wrong-family: **NTN1/NTN3** (secreted
  Netrins carrying POU-domain TF terms; WITH/FROM = POU2F1 P14859, POU1F1 P28069,
  POU4F1 Q12837, POU4F3 Q15319), **NOTCH1** (axon guidance from SLIT1/2/3
  O75093/O94813/O75094), **IL23R** (prolactin-receptor activity from PRLR P16471).
  Tier B wrong-paralog: **ABRAXAS1** (spindle/MT from ABRAXAS2 Q15018), **HINT2**
  (cytoplasm reflects HINT1).

**Examined and deliberately NOT added (insufficiently certain):**
- **UQCRC1 / `GO:0017087` (MPP complex)** — UniProt: core subunits *"seem to have
  preserved their MPP processing properties (By similarity)"* and *"may be involved
  in"* UQCRFS1 processing. Residual activity is unresolved → UNDECIDED, not REMOVE.

**Still in the backlog (not yet adjudicated):** many generic localization
over-propagations (`GO:0005737` cytoplasm / `GO:0005634` nucleus on DHCR24, PIWIL1,
BIRC6, EIF2AK3, GLA, GK5, SCGB1A1, …) — these look like a high-frequency "default
compartment" category worth a dedicated future pass; CRY1/CRY2 photo-entrainment
(contested); ankzf1 ERAD-vs-RQC; CALCOCO2 PML-body; BAIAP2L2 nucleoplasm.

---

## 2026-06-20 — Second corpus pass (+ verification)

**Method.** Mined all 2,732 `genes/*/*/*-ai-review.yaml` for IBA-evidence
annotations and their review action. Distribution:
`ACCEPT 4651 · KEEP_AS_NON_CORE 943 · MODIFY 321 · MARK_AS_OVER_ANNOTATED 189 ·
REMOVE 190 · UNDECIDED 39 · NEW 33 · PENDING 11`. Shortlisted ~12 REMOVE candidates
and verified each against: UniProt `*-uniprot.txt` (FUNCTION block + evidence codes),
the GO term definition (QuickGO), GOA `*-goa.tsv` WITH/FROM provenance and PANTHER
family composition, cached `publications/`, and the gene `-notes.md`.

**Verification first pass — over-retracted three, then corrected on review:**

| Gene | First call | Why first call was wrong | Final |
|------|-----------|--------------------------|-------|
| ATP7B `GO:0015677` | flag → then retract | n/a — retraction was correct | **Stays out.** Term covers organelle import; ATP7B loads Cu into Golgi. Not a direction error. |
| AGK ceramide/sphingosine | flag → retract | I deferred to a UniProt "By similarity" keyword and **misread** "Does not phosphorylate sphingosine" | **Reinstated.** Two papers (PMID:15939762, PMID:16269826) + UniProt's own "does not phosphorylate sphingosine" refute the activity; ceramide is only "By similarity". |
| HMGCS2 `GO:0010142` | flag → retract | I deferred to UniProt's UniPathway "mevalonate biosynthesis" tag (shared reaction chemistry) | **Reinstated as paralog over-annotation.** FPP/isoprenoid flux belongs to cytosolic HMGCS1; mito HMGCS2 → ketogenesis. |

**Final verified additions (on the findings page):** pseudo-enzyme cluster
(DPYSL2/CRMP1/DPYSL3, AGO4, UBAC2), partial sub-activity loss (CAPG, CRYAA),
regulatory-sign inversion (BCL2, with caveat), complex/compartment/pathway
over-transfer (EIF4E2, ALDH1L1, HMGCS2, PEX2), substrate over-propagation (AGK).

**Evidence anchors per gene:**
- **DPYSL2/CRMP1/DPYSL3** — UniProt CAUTION: *"Lacks most of the conserved residues … essential for binding the metal cofactor"*.
- **AGO4** — UniProt FUNCTION: *"Lacks endonuclease activity and does not appear to cleave target mRNAs"*.
- **UBAC2** — rhomboid-*like* fold (inactive-rhomboid clan) + no curated protease activity (no explicit CAUTION → kept MEDIUM/cautious).
- **CAPG** — cached PMID:1322908 verbatim *"blocks the barbed ends … but does not sever preformed actin"*.
- **CRYAA** — GOA already contains a curated `NOT|involved_in` (ISS) to `GO:0042026` (refolding) that the IBA contradicts.
- **BCL2** — WITH/FROM node PTN000135648 mixes pro-apoptotic BAX (Q07812)/BAK1 (Q16611) with anti-apoptotic members; caveat: a separate NAS annotation to the same term exists + context-dependent pro-apoptotic roles → "IBA sign unreliable," not "impossible".
- **EIF4E2** — UniProt: *"is unable to bind eIF4G"*, *"Does not interact with eIF4G"*.
- **ALDH1L1** — UniProt *Cytosolic 10-formyltetrahydrofolate dehydrogenase*, `Cytoplasm, cytosol`, cytosol IDA; mito work is ALDH1L2.
- **HMGCS2** — IBA from PANTHER node PTN000222418 lumping HMGCS paralogs; notes reason out ketogenesis vs cytosolic mevalonate.
- **PEX2** — UniProt: peroxisomal RING E3 for PEX5 retrotranslocation; WITH/FROM is a PANTHER node (name-collision cause unverified).
- **AGK** — PTHR12358 mixes acylglycerol + sphingosine kinases; direct human enzymology (PMID:15939762, PMID:16269826) shows MAG/DAG only.

**Backlog (~175 un-triaged REMOVE-flagged IBAs)** — verify each the same way before
adding: e.g. PIWIL1 piRNA cross-aspect, human/CRY1 & human/CRY2 photo-entrainment,
ankzf1 ERAD vs RQC.

---

## 2026-03-04 — Added ECOLI/arnF (mechanism divergence within SMR superfamily)

PTHR30561 groups the whole SMR/DMT superfamily — EmrE (drug efflux), MdtI/J
(spermidine export), Gdx (guanidinium export), Mmr (multidrug resistance), and
ArnE/ArnF (lipid flipping). Same 4-TM fold, but ArnE/ArnF do intramembrane lipid
translocation rather than transmembrane solute export. The IBA WITH/FROM for
`GO:0022857` (transmembrane transporter activity) lists EmrE (P23895), MdtI
(P69210), MdtJ (P69212), Gdx (P69937), Mmr (P9WGF1), ArnE (Q47377) + ArnF — all
genuine exporters, correct for them but misleading for the flippase. Correct term:
`GO:0140303` (intramembrane lipid transporter activity). Severity MEDIUM: the IBA
isn't wrong in kind (it *is* a transporter), just wrong in mechanism. EcoCyc also
contributed two "response to iron(III) ion" over-annotations (IGI PMID:12139617,
IEP PMID:15322361) that conflate BasS-BasR transcriptional regulation of the arn
operon with direct function.

## 2026-01-26 — Added cds1 (neo-functionalization, opposite reaction) + RIMBP2

**cds1 (PTHR10314 SF135)** — the most severe error type: `GO:0019344` (cysteine
*biosynthesis*) propagated from the family root (PTN000034104) to a subfamily that
catalyzes cysteine *catabolism* (EC 4.4.1.1: L-Cys → H2S + pyruvate). Evidence of
neo-functionalization in SF135: longest branch length (0.528), different EC class,
~24% identity with synthases (synthases share 43%), distinct active-site motif
(ASSGST vs PTSGNTG). Experimental: PMID:34439535 (M. tuberculosis), PMID:34283874
(V. cholerae). Detail: `interpro/panther/PTHR10314/PTHR10314-notes.md`.

*Correction (2026-11-10): "longest branch length (0.528)" was wrong. The five branches below
the PTHR10314 root are 0.412, 0.528, 0.659, 0.458 and 0.402, so the Cds1 branch is the
second longest; the threonine synthase branch is the longest. What the tree does show is
that all 19 seeds sit in three of the other four branches and none in the Cds1 branch. See
[tree-evidence.md](tree-evidence.md).*

**RIMBP2** — organism/tissue context transfer: `GO:0007274` (neuromuscular synaptic
transmission) transferred from the Drosophila ortholog (FB:FBgn0262483, NMJ is the
fly model), but human RIMBP2 acts at central synapses (hippocampal mossy fiber,
CA3-CA1, auditory ribbon). Family PTHR14234 also contains non-synaptic RIMBP3 (SF21,
testis/spermiogenesis); the family research warns against propagating
"regulation of neurotransmitter release" to RIMBP3 paralogs.

## 2026-01-22 — Project creation (Epe1)

Documented IBA quality issues found through AI review. First key finding:
**pseudo-enzyme propagation** — Epe1 has a JmjC fold but an HVD (not HXD) motif and
lacks Fe(II) coordination; mass-spec assays show no demethylation; the H297A
catalytic mutant retains anti-silencing function. So the demethylase IBA
(`GO:0032452`) should be REMOVE. Recommendation that seeded the project: build a
pipeline to flag IBA enzymatic annotations on proteins with degenerate active-site
motifs.

*Correction (2026-09): the "HVD (not HXD)" call came from a regex motif scan and does not hold up, because HVD fits HXD. The real defect is Tyr370 in place of the third iron-ligand His (H297 and E299 are intact; UniProt O94603). The H297A phenotype depends on the assay, so the 2026-01-22 claim was partly right: at endogenous levels H297A behaves like epe1Δ in erasing tethering-induced H3K9me (PMID:25838386), and it fails to remove established ectopic heterochromatin while still suppressing variegation, i.e. prevention is retained and removal is lost (PMID:31206516); only when overexpressed does H297A still disrupt pericentric silencing, in a SAGA-dependent way (PMID:30573453). What is retracted is the inference chain, not only the motif string: the demethylase IBA should be removed on the biochemical and active-site evidence, not on the H297A phenotype. See PR #3229 (open).*
