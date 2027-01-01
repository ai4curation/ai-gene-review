# Shadow log — go-annotation 6753

**Issue:** PAINT issue: PTN001285482. The reporter, a PomBase curator, says that
`GO:0051999` mannosyl-inositol phosphorylceramide biosynthetic process is wrongly
propagated by IBA to *S. pombe* SPAC27E2.07 (pvg2, UniProtKB:O14001), calls the problem
"propagation, fission yeast (or at least clade-restricted family)", allows that pvg2
"might be a mannosyltransferase (although this isn't certain)", and points to its real
role, `GO:0051072` 4,6-pyruvylated galactose residue biosynthetic process.

**Study:** PROSPECTIVE (opened 2026-12-28, open upstream). **Blinding:** BLIND — read with
`just show-shadow-issue 6753 --opening-only`, and at the snapshot time
2026-12-29T15:04:52Z the thread held nothing but the author's own rename event, so the
opening post was all there was. The `PAINT annotation` label hint was visible, which is
sanctioned for a prospective issue.

**Worker:** claude-opus-5, 2026-12-29, Orca worker session 599449181961.

## Prior work in this repository

One file already covered the subject: `interpro/panther/PTHR32385/PTHR32385-review.yaml`,
a family review of this very family, written 2026-11-22 and last revised in commit
6f61272f192. I read it before doing anything else, so `saw_prior_work: true`. It had
already judged both PAINT rows of PTN001285482 `TOO_DEEP`, had already noticed that pvg2
sits in the SF20 inventory beside the genuine IPC mannosyltransferases, and had recorded
that no clean replacement node could be named because the PANTHER topology was not cached.
What it did not have is the residue evidence or the fission-yeast genetics, and it drew no
conclusion about pvg2 itself beyond listing it as a member whose IPC-to-MIPC role is
unverified. Gene reviews already existed for the seven comparators (imt1, imt2/SPCC4F11.04c,
imt3/SPAC17G8.11c, mitA/Q4WDG6, SUR1, CSH1, MIT1); none existed for pvg2, and none of them
says anything about pvg2.

## What I read and ran

- `just fetch-gene SCHPO pvg2 --uniprot-id O14001`, then `just phylo SCHPO pvg2` against a
  cached PANTHER 19.0 release database (symlinked from another worktree rather than
  re-downloading 1.3 GB).
- The family's committed PAINT slice, member inventory and tree-node extract.
- `publications/PMID_15173185.md` (abstract only here; full text read through the
  publisher's page and **not** quoted anywhere, since it is not cached),
  `PMID_23422075.md`, `PMID_20388730.md`, `PMID_16823372.md`, `PMID_9653120.md`, and
  `PMID_37002018.md`, which I fetched during this run and which the issue does not cite.
- Two analyses written for this issue, under `issues/go-annotation/6753/analysis/`:
  `dxd_motif.py` reads the GT32 DxD block off the PANTHER 19.0 alignment for all 53 leaves
  of the family; `pvg2_orthologs.py` does the same for every UniProt member of the family
  in Schizosaccharomycetaceae, by pairwise alignment to the four *S. pombe* members.
- QuickGO for the spread of the two IBAs and for the experimental annotations to both
  terms. The spread is recorded as a third analysis, `node_iba_spread.py` and its committed
  TSV: 576 rows for each of the node's two terms, 309 of them bacterial, 267 eukaryotic and
  66 fungal.

## Diagnosis

**The reporter is right, and the mechanism is a lost catalytic motif in a
Schizosaccharomyces-specific branch.**

pvg2 is a GT32 (SUR1/CSH1/Imt, OCH1-like) family protein by sequence, and PANTHER places
it in SF20 with the real IPC mannosyltransferases. In the family alignment every reviewed
member of that group keeps the GGxYxDxD block whose two aspartates are the DxD motif —
Sur1 Asp138/Asp140, imt1 Asp150/Asp152, imt3 Asp140/Asp142, mitA Asp142/Asp144 — while
pvg2 carries **GGVWMSRS, with Ser204 and Ser206 in place of both aspartates**. Altering
either aspartate of this motif in Mnn1 eliminates all enzymatic activity. Mnn1 is a Golgi
mannosyltransferase of the same conserved-motif group, not of this family: the paper found
the motif by comparing two apparently unrelated families and leaves open whether it marks
the catalytic site or an element of a shared fold. On either reading, losing both
aspartates is disqualifying, and the block's conserved tyrosine is a tryptophan in pvg2
and in all four of its orthologs as well. The loss
is not one degenerate sequence: the motif is broken in the pvg2 ortholog of
*S. octosporus*, *S. cryophilus*, *S. osmophilus* and *S. japonicus* as well. Three of
those carry both serines; *S. japonicus* (B6K802, GGIWVDRS) keeps the first aspartate and
has lost the second. Every imt ortholog in the table, eleven rows across the five species,
keeps both. The paper
that identified pvg2 in 2004 reached the same conclusion from a Sur1/Och1-like alignment
(its numbering, 187–189, is 17 off the current UniProt sequence).

The genetics is independent of the residues and just as decisive. Disrupting imt1, imt2 and
imt3 together abolishes MIPC and raises IPC **in a strain where pvg2 is intact**. If pvg2
contributed anything to MIPC synthesis there would be residual MIPC, so its contribution is
zero rather than redundant.

What pvg2 does instead is the pathway the reporter names, and the evidence places it one
step upstream of pyruvylation: pvg1 mutant glycans keep the terminal Gal-beta-1,3 and lose
only the pyruvyl group, whereas pvg2 to pvg5 mutant glycans lack the whole cap. A 2023
paper the issue does not cite sharpens this further and is the reason the review stops
where it does: pvg3 is the GT31 beta-1,3-galactosyltransferase, it is stably Golgi-localised
whether or not pvg2 is present, and pvg2 is therefore needed for pvg3's **activity**, not
its delivery. So pvg2's own molecular activity remains unknown — probably a non-catalytic
partner, in the way Csg2 partners Csg1 and Csh1 — and the right disposition for
`GO:0000030` is removal, not refinement to a narrower transferase term.

Two notes on what the tree does and does not say, because both cut against the verdict and
are quoted in the review rather than left out. For `GO:0051999` the four seeds all sit
inside the 22-leaf fungal clade PTN002529441 and **pvg2 is inside that clade too**, as a
Schizosaccharomyces paralog of imt2/imt3; being inside the clade that inherited a function
is normally a reason to keep an IBA. It is overridden here only because the function has
been assayed in pvg2's own organism, in a strain carrying pvg2. For `GO:0000030` the tree
reports the seeds as orthologs of pvg2 across later duplications, not paralogs, so the
removal rests on the residues and not on the relationship.

**Beyond the issue.** The IBD sits at PTN001285482, the family root, a LUCA speciation node
with 53 leaves in 22 species, so `GO:0051999` — a fungal sphingolipid process — is
propagated to 576 gene products, 309 of them bacterial and only 66 fungal. The existing family review already
called that `TOO_DEEP`, and the now-cached topology names what it could not: the seeds'
common ancestor PTN002529441, 7 steps below the root, which excludes the bacteria and the
diatoms. I did not add that as a PAINT request, because a move and an added loss on one
PAINT row are reported as conflicting requests, and the pvg2 exclusion is needed whichever
way the move goes; it is recorded in the family review's notes and in the proposed actions
instead.

## Proposed actions

For PAINT, two independent IKR losses at the pvg2 leaf PTN001596030 (the tree does not
separate pvg2 from imt2/imt3, so the loss cannot go on an internal node), one for each of
the two IBD rows. IKR rather than IRD because the loss rests on named residues. For GOA,
removal of both IBA rows on O14001. `GO:0051072` needs nothing: the reporter's positive
suggestion is already annotated twice, by IMP.

## What remains

- The ortholog pvg2 proteins of the other four Schizosaccharomyces species carry the same
  propagated rows (S9PXL2, for example, gets both terms by IEA from PTN001596030 itself)
  and are not reviewed here; the leaf IKR requested above does not reach them, since they
  are not leaves of this PANTHER tree.
- Where the two root IBDs should be re-placed is left to the existing TOO_DEEP assessments
  and is not requested as an action.
- pvg2's own molecular function is recorded as an open BIOLOGY knowledge gap, with two
  suggested experiments.
