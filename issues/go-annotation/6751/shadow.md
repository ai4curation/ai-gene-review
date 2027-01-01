# Shadow log — go-annotation 6751

**Issue:** "PAINT issue: GO:0000086 G2/M transition of mitotic cell cycle IBA with Q8TDC3,
Q8IWQ3, PTN008613667, S000001584". A PomBase curator reports that the term is wrongly
propagated to fission yeast SPBC21.07c, classifies the problem as propagation, says the
inferring genes are cdr1/cdr2 relatives, and argues that the pathway is exhaustively
studied in this organism and that deleting the gene causes no G2/M delay.

**Study:** PROSPECTIVE (opened 2026-12-22). **Blinding: PARTIAL** — read with
`just show-shadow-issue 6751 --as-of 2026-12-31T15:05:11Z`. At that snapshot the thread
held the opening post, three of the author's own assignment and labelling events, and one
comment from a PAINT curator reading in full "Done.", followed by the close. So the
resolution's *existence* was visible but not its content: nothing in the thread says what
was changed, at which node, or for which gene products, and that is exactly what this
shadow work had to decide. The `PAINT annotation` label was visible, which is sanctioned
for a prospective issue.

**Worker:** claude-opus-5, 2026-12-31, Orca worker session 945323762080.

## Prior work in this repository

One file already covered part of the subject: `genes/human/BRSK2/BRSK2-ai-review.yaml`,
which reviews one of the three seeds and has a row for this very node and term. Its
commit is 6f61272f192. I read it before starting, so `saw_prior_work: true`. It keeps the
seed's own `GO:0000086` IBA as `KEEP_AS_NON_CORE`, records that the exact term, node and
descendant set join the cached PAINT record, and says explicitly that "The full ancestral
tree/MSA was not independently reconstructed" — which is the question this issue turns
on. It draws no conclusion about any other member, and reaching it did not tell me where
the node sits. No review existed for ppk24, for the family PTHR24343, or for any other
member of either clade.

## What I read and ran

- `just show-shadow-issue 6751 --as-of <now>`; `just outstanding-shadow-issues`.
- `just fetch-gene SCHPO ppk24 --uniprot-id O94647`, then `just phylo SCHPO ppk24` and
  `just phylo-family PTHR24343` against a cached PANTHER 19.0 release database
  (symlinked from another worktree rather than re-downloading 1.3 GB).
- The committed PAINT slice and member inventory of PTHR24343.
- QuickGO: the full recipient list of the IBA, and the experimental cell-cycle
  annotations of every leaf below the node.
- PomBase's phenotype file (PHAF), for the deletion phenotypes of ppk24, cdr1 and cdr2.
- Papers: `PMID_23697806` (the genome-wide cell-cycle and cell-shape screen, fetched in
  this run), `PMID_17784954` (the two-yeast kinome comparison, fetched in this run),
  `PMID_16823372`, `PMID_16303567`, `PMID_23370392`, `PMID_10490630`, `PMID_9925642`,
  `PMID_15150265`, `PMID_23029325`, `PMID_9843572`, `PMID_7681363`, `PMID_7488221`,
  `PMID_8920934`, `PMID_9154797`, `PMID_12518319`, `PMID_27466270`.
- Three analyses written for this issue, under `issues/go-annotation/6751/analysis/`:
  `node_branches.py` splits the 97 leaves below the node by branch and marks the seeds and
  the 92 IBA recipients; `sister_clade_cell_cycle.py` asks QuickGO for every experimental
  cell-cycle annotation of those leaves; `deletion_phenotypes.py` reads the PomBase
  phenotype file for ppk24 beside cdr1 and cdr2.

## Diagnosis

**The reporter is right, and the cause is a node placed one duplication too high.**

`GO:0000086` is asserted at PTN008613667, a speciation node at Unikonts with 97 leaves in
42 species. Its three seeds are budding yeast HSL1 and human BRSK1 and BRSK2. All three
sit in **one** branch below it, PTN008613668 (Opisthokonts, 53 leaves), two steps down.
The gene under review sits in the **sister** branch, PTN009091695 (Opisthokonts, 41
leaves), nine steps below the node across three duplications, so the tree calls the seeds
paralogs of it rather than orthologs. The two branches are the daughters of one ancient
duplication, PTN009091694, which predates Opisthokonts. An assertion at the parent of a
duplication is made for both daughters; the evidence here covers one.

The split is not merely topological. The seed clade holds the family's cell-cycle
biology — 14 experimental annotations to the cell cycle or its regulation, on 9 of its 53
members, among them the three seeds' own and, in fission yeast, cdr1's positive regulation
of the G2/M transition by IMP and two IGI. The sister clade holds no experimental
annotation to this term or any descendant of it across all 41 leaves, and only 3 of those
41 carry any experimental cell-cycle annotation at all, five between them: PTK2 and VHS1
at G1/S, both by IGI from one multicopy-suppressor screen rather than from participation,
and ran1 at G1/S by IMP and EXP plus the negative regulation of the mitotic-to-meiotic
switch. Its characterised members are the budding yeast polyamine-uptake kinases PTK1 and
PTK2, plus SKS1, VHS1 and KSP1, and in fission yeast ppk24, ppk37, ksp1 and ran1.

The reporter's phenotype argument also holds in the primary data, which the issue does not
cite. In fission yeast a G2/M delay presents as elongation at division, because the cell
keeps growing while division is held; that is the readout of the genome-wide screen that
classified all 4,843 viable deletions and defined the 513 fission yeast cell-cycle genes.
It scored `ppk24Δ` as a viable cell of normal morphology and left it out of those 513,
while `cdr1Δ` and `cdr2Δ` are both in the elongated classes and are additionally recorded
as elongated upon mitotic entry.

One refinement of the issue's framing, which strengthens it. The reporter writes that the
inferring genes "are pombe cdr1/2 orthologs". That is true of the seeds, and cdr1 does sit
beside them. What the tree adds is that the annotated gene is not a cdr at all: ppk24 is
in the SKS1/PTK/HAL5 group on the other side of the duplication. A hand-built comparison
of the budding and fission yeast kinomes reached the same grouping independently of
PANTHER, pairing cdr1 and cdr2 with KCC4, GIN4 and HSL1 under CAMKL while placing ppk24
with HAL5 and KKQ8 in a separate, unpaired group. So the reporter's instinct — "I wouldn't
transfer this from a non orthologus kinase, even if related" — is precisely what the tree
says.

**Beyond the reported gene.** The row on ppk24 is one of 42. Of the 92 gene products that
receive this IBA, 50 descend from the seeds' own ancestor and keep the claim on the
evidence; 39 are in the sister clade and 3 are Amoebozoa leaves in the node's other
branch. Moving the IBD down to PTN008613668 withdraws all 42 at once and keeps all 50,
cdr1 included. That is why this is recorded as `TOO_DEEP` with `MOVE_IBD` rather than as a
pruning: an IKR at the reported leaf would fix one row and leave 41 standing.

## What I also did, and what I deliberately did not

The gene had no review, so I wrote one covering all 12 of its GOA rows. Two findings
beyond the issue: the `GO:0005634` nucleus IBA is marked over-annotated, because the one
direct localisation of this protein puts it in the mitochondrion and it carries a
mitochondrial transit peptide, even though the tree supports that transfer (quoted in
full in the review, against the verdict); and the `GO:0005737` cytoplasm IBA is
`TOO_GENERAL` under the cytoplasm policy, since the accepted mitochondrion row entails it
with the same qualifier.

I did **not** propose a meiotic process term, although UniProt records "a role late in
meiosis" for this gene and it carries the `mug29` synonym. The 2005 screen that gave it
that synonym names seven genes and ppk24 is not among them; the 2013 kinase knockout
screen scores it among five mutants with "various meiotic defects" with the data not
shown, and states that the role is unknown. PomBase curators have had both papers for
over a decade and annotated only `GO:0023052` signaling by NAS. That is restraint, not an
oversight, and it is recorded as an open BIOLOGY knowledge gap with two suggested
experiments instead.

## What remains

- The other 40 sister-clade products are not reviewed individually. The requested move
  covers them; nothing here checks them one by one. The leaf counts and the IBA counts do
  not line up exactly, and I did not chase the difference: of the 44 leaves outside the
  seed clade, 42 carry the IBA and 2 do not (both *Phaeosphaeria nodorum*), while of the 53
  inside it, 50 carry it and 3 do not (two cat proteins and a third *Phaeosphaeria*). The
  gaps are presumably products GOA does not cover rather than PAINT exclusions; either way
  they do not affect the 42 the move withdraws.
- The family's other 33 PAINT rows are untouched. The family review is `PARTIAL` and says
  so.
- Whether PANTHER's PTN009091694 duplication is correctly placed is taken as given. If
  the two clades were really one, the verdict would change; nothing in this run tests
  that beyond noting that an independent kinome comparison draws the same boundary.
