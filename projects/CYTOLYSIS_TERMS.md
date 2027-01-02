---
title: "Cytolysis: Phenotype, Self-Lysis or Killing Another Cell?"
maturity: IN_PROGRESS
tags: [OBSOLETION, BIOLOGY_DOMAIN]
species: [human, DROME, LAMBD, BPT4, BPT7, BPP2]
collections: [GO_TRACKER_BACKLOG]
index_group: GO_TRACKER_BACKLOG
---

# Cytolysis: Phenotype, Self-Lysis or Killing Another Cell?

**Bottom line:** A 2017 GO tracker issue asks whether GO:0019835
*cytolysis* (the rupture of a cell's membranes) is a process at all or a
phenotype, and how its annotations should be split between self-lysis,
killing of cells of the same organism, and killing of cells of another
organism. A 2017 plan was agreed: make GO:0019835 a do-not-annotate
grouping term and obsolete the "in other organism" regulation terms. Part of
it was done. The regulation terms and the do-not-annotate tag were not, and
PomBase's 2020 "Can we go ahead with this?" got no reply. In this repo the
picture is clear. 22 of 37 rows on GO:0031640 *killing of cells of another
organism* are phage lysis proteins, and reviews already MODIFY those to
GO:0044659 *viral release from host cell by cytolysis*. The only direct
GO:0019835 rows are NINJ1, its fly orthologue and human CAMP, a case the thread
never considered.

**The audit is done.** The evidence is in
[evidence-note.md](CYTOLYSIS_TERMS/evidence-note.md), written for the issue
owners. Its four headline findings: the three surviving regulation-of-cytolysis
terms carry **three annotations between them in all of GOA**, so two of the three
cost nothing to obsolete and the third costs one accepted core function with no
fitting replacement; GO:0019835 is 99.4% IEA and 97% UniProt-assigned, but its 21
experimental rows include three `NOT|involved_in` rows on NINJ2, which only mean
something if the term names a real process; tagging GO:0019835 do-not-annotate
would strand the ninjurins, because GO has `disruption of plasma membrane
integrity in another organism` and **no self-directed counterpart**; and 79% of
the GO:0031640 rows here come from the UniProt keyword mapping, which conflates
phage entry lysozymes with exit endolysins.

## Upstream ticket

| Issue | Opened | Last substantive comment | Checklist last edited |
|---|---|---|---|
| [go-ontology#13041](https://github.com/geneontology/go-ontology/issues/13041) | 2017-02-22 | 2020-02-03 | 2026-02-10 |

Thread summary as of 2026-11-16, and term states from a go-ontology checkout
of 2026-11-12. Nothing has been posted to the issue.

## Where the thread stands

- **The original objection** (2017-02-22) was that if cytolysis is just the
  observed outcome of membrane rupture, "then it’s a phenotype rather than a
  process, and it shouldn’t be in GO." The three E. coli annotations then on
  the term looked like autolysis or same-species killing.
- **The 2017-12-21 plan:** "Keep GO:0019835 cytolysis as a grouping term (+
  tag 'do not annotate')", obsolete GO:0051715 and the regulation-in-other-
  organism terms, and move annotations to the symbiont terms.
- **Done:** GO:0051710, GO:0051713, GO:0051714, GO:0051801 to GO:0051804,
  GO:0051838 to GO:0051841 and GO:0001898 are obsolete.
- **Not done:**
  - GO:0042268 *regulation of cytolysis* and its positive and negative
    children are live.
  - GO:0019835 has no do-not-annotate subset and keeps related synonyms such
    as "holin" and "necrosis".
  - GO:0051715 was renamed *cytolysis in another organism* and now has
    children (GO:0001897 symbiont-mediated cytolysis of host cell, GO:0044179
    hemolysis in another organism) rather than being obsoleted.

## What this repo already has

All non-obsolete is_a/part_of descendants of GO:0019835 and GO:0031640
with at least one row, computed 2026-11-16 with
[`term_actions.py`](GO_TRACKER_BACKLOG/term_actions.py).

| Term | Rows | Genes | ACCEPT | KEEP_AS_NON_CORE | MODIFY | MARK_AS_OVER_ANNOTATED | REMOVE | UNDECIDED | Other | Core in |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| GO:0019835 cytolysis | 6 | 2 | 6 | 0 | 0 | 0 | 0 | 0 |  | 2 |
| GO:0031640 killing of cells of another organism | 37 | 37 | 2 | 2 | 22 | 1 | 3 | 0 | NEW 3, TOO_GENERAL 4 | 4 |
| GO:0044659 viral release from host cell by cytolysis | 30 | 24 | 20 | 0 | 1 | 1 | 0 | 0 | NEW 6, TOO_GENERAL 2 | 22 |
| GO:0001897 symbiont-mediated cytolysis of host cell | 3 | 1 | 3 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0001907 symbiont-mediated killing of host cell | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0019836 symbiont-mediated hemolysis of host erythrocyte | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | NEW 1 | 1 |
| GO:0044179 hemolysis in another organism | 2 | 1 | 2 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0039640 viral release via suppression of host peptidoglycan biosynthetic process | 3 | 2 | 3 | 0 | 0 | 0 | 0 | 0 |  | 2 |
| GO:0044660 viral release via pore formation in host cell membrane | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0090680 viral release via disruption of host outer membrane | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |  | 2 |
| GO:0044696 killing by virus of host cell by post-segregational killing | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0052151 symbiont-mediated activation of host apoptosis | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |  | 1 |
| GO:0070943 neutrophil-mediated killing of symbiont cell | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | TOO_GENERAL 2 | 0 |
| GO:0070944 neutrophil-mediated killing of bacterium | 5 | 3 | 3 | 1 | 0 | 0 | 1 | 0 |  | 1 |
| GO:0070945 neutrophil-mediated killing of gram-negative bacterium | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |  | 0 |
| GO:0070947 neutrophil-mediated killing of fungus | 5 | 3 | 3 | 1 | 0 | 0 | 0 | 1 |  | 1 |

**These counts are the 2026-11-16 scoping snapshot and are now stale.** The
2026-12-24 re-read found **120 rows on 61 reviewed gene products**, and
GO:0051715, recorded here as carried by no review, now has four rows (ASPFU/cwhA
and human/GBP1 ACCEPT, human/GBP5 MARK_AS_OVER_ANNOTATED twice). The current
per-term table is in [evidence-note.md](CYTOLYSIS_TERMS/evidence-note.md). The
GO_TRACKER_BACKLOG index still carries the old 104/51 figure.

Of the regulation terms the 2017 plan left alive, only GO:0045918 *negative
regulation of cytolysis* is used here: one ACCEPT row on LAMBD/S, for the S-107
antiholin that delays holin hole formation. No review carries GO:0042268 or
GO:0045919, and no GOA file in the corpus contains either. GO-wide the three
terms have 1, 2 and 0 annotations respectively.

What stands out:

- **Phage lysis is the dominant real use, and it already has a home.**
  - The 22 MODIFY rows on GO:0031640 are holins, endolysins and spanins from
    lambda (S, R, Rz, Rz1), T4, T7, P2, phi6, MS2 and Qbeta. Nearly all were
    moved to GO:0044659 or one of its mechanism-specific children.
  - Four more are marked TOO_GENERAL for the same reason.
  - The thread's "holin" synonym on GO:0019835 points the same way.
- **NINJ1 is a self-lysis case the thread did not foresee.** human/NINJ1 and
  DROME/NijA carry GO:0019835 (all ACCEPT, 6 rows). NINJ1 oligomerizes to
  rupture the plasma membrane of the cell that expresses it, during lytic
  cell death. That is the cell's own lysis. It argues for keeping a
  self-lysis concept (or GO:0019835 as it stands) rather than tagging the
  term do-not-annotate.
- **Killing by immune cells is a separate axis.** The neutrophil-mediated
  killing rows concern immune killing of microbes, which the thread does not
  discuss.

## What gene review can and cannot settle

- **Can settle, per row:**
  - self-lysis (NINJ1, autolysins);
  - lysis of a host by a symbiont, phage or pathogen (already the
    GO:0044659/GO:0001897 branches);
  - killing of another organism's cells by a toxin or immune effector;
  - phenotype only.
- **Can provide:** the evidence that GO:0019835 has live, non-phenotypic
  annotations (NINJ1), which bears on the do-not-annotate plan.
- **Cannot settle:** whether GO:0051715 should still be obsoleted now that it
  has children, or what replaces the regulation-of-cytolysis terms. These are
  editor decisions.

What the audit added, with the numbers in
[evidence-note.md](CYTOLYSIS_TERMS/evidence-note.md):

- **Two of the three regulation terms cost nothing to retire; the third does
  not.** GO:0042268, GO:0045918 and GO:0045919 carry 1, 2 and 0 annotations
  GO-wide. GO:0042268's single row is an ISO projection and GO:0045919 has none,
  so those two are free. But LAMBD/S holds GO:0045918 as **ACCEPT**, reasoned as
  the core regulatory function of the S-107 antiholin and carried in
  `core_functions.directly_involved_in`, and no live term fits as a replacement:
  GO:0044659 is not a negative-regulation term, GO:0039639 is superinfection-
  specific, and GO:0048525 *negative regulation of viral process* is far too
  broad. There is no *negative regulation of viral release from host cell* term.
  So PomBase's 2020 question is nearly cost-free, and the remainder is one new
  term.
- **GO:0019835 has 21 experimental annotations GO-wide, and three are negated.**
  NINJ2 carries `NOT|involved_in` from three papers by IDA. A NOT annotation
  presupposes the term names a process a gene product can be responsible for, so
  the "it's a phenotype" framing does not fit what the ninjurin curation does with
  the term.
- **The self-lysis side of the 2017 split has no term.** GO has GO:0051673
  *disruption of plasma membrane integrity in another organism* and no
  self-directed counterpart; the only GO term whose name contains "rupture" is
  GO:0001543 ovarian follicle rupture. NINJ1's review already requests a *plasma
  membrane rupture* term whose proposed parent is GO:0019835 itself, so retiring
  GO:0019835 from annotation removes both the ninjurins' only term and the parent
  of the term they need.
- **The E. coli rows are colicin lysis proteins.** All 28 GO:0019835 annotations
  in taxon 562 are IEA, and the accessions resolve in UniProt to lysis proteins
  for colicins E1, E2/E3, N and E5. These lyse the *producing* cell to release a
  bacteriocin — the bacterial twin of phage holin-mediated release — and GO has no
  term for it: searching for "bacteriocin release" returns only GO:0043213
  bacteriocin transport.
- **Perforin carries no term in either subtree.** human/PRF1 is annotated entirely
  through GO:0001909/GO:0001913/GO:0042267 cell-mediated cytotoxicity plus
  GO:0140911 pore-forming activity. The immune-effector axis does not compete for
  these terms, which is why the thread never raised it. The exception is the
  neutrophil-mediated killing block under GO:0031640 (17 rows, 6 genes here).
- **The keyword mapping confuses phage entry with phage exit.** BPT4 gp5 and BPT7
  gp16 are virion-associated enzymes that breach peptidoglycan for genome entry,
  yet KW-0081 maps them to GO:0031640. Both entries carry virus-entry keywords
  that contradict the mapping; gp16 carries no release keyword at all. Recorded as
  `source_defects` on both reviews.

## Plan

- [x] Confirm the GO:0031640 MODIFY rows all target the GO:0044659 subtree,
      and check the 3 REMOVE (ARATH LCR1, T4 gene 5, T7 gene 16) and 4
      TOO_GENERAL rows.
      **21 of 22 do.** The exception, BPT4/rI, correctly targets GO:0039639
      *suppression by virus of host cell lysis in response to superinfection*,
      which is under GO:0016032 viral process and not under any lysis term: rI is
      the T4 antiholin. The 4 TOO_GENERAL rows are all keyword rows on phage
      proteins that already carry an accepted GO:0044659- or GO:0001897-branch
      term. The 3 REMOVE rows are all keyword rows, and two of them (T4 gp5, T7
      gp16) are one defect: entry lysozymes mapped as host-killers. Recorded as
      `source_defects` on both.
- [ ] New reviews for the thread's own example classes:
  - [ ] one E. coli autolysis or same-species killing gene with a GO:0019835
        row in GOA. **Not done.** Characterised from GOA and UniProt instead: all
        28 taxon-562 rows are IEA and the accessions are colicin lysis proteins.
        P05821 (colicin E1 lysis protein) is the obvious candidate, and the review
        should propose the missing bacteriocin-release-by-lysis term.
  - [x] one antimicrobial peptide with a cytolysis row: **human/CAMP** (LL-37)
        carries GO:0019835 by EXP from PMID:9452503, ACCEPT. Two more lytic
        effectors carry GO:0051715: ASPFU/cwhA and human/GBP1.
  - [x] human PRF1 (perforin) as the immune-effector case: **already reviewed, and
        it carries no term in either subtree.** The immune-effector axis runs
        through cell-mediated cytotoxicity instead.
- [x] Find which genes carry GO:0042268, GO:0045918 or GO:0045919 in GOA
      across the repo's organisms. **Only LAMBD/S, on GO:0045918.** No GOA file in
      the corpus contains GO:0042268 or GO:0045919, and GO-wide the three terms
      have 1, 2 and 0 annotations. There is no sample to review: this is the whole
      population.
- [x] Write a short note for the issue owners on NINJ1 and the phage
      evidence: [evidence-note.md](CYTOLYSIS_TERMS/evidence-note.md). Posting it
      is the project lead's decision.
- [ ] Draft a curated rule (`rules/curated/CR-nnnn.yaml`) suppressing the KW-0081
      to GO:0031640 mapping where the entry carries the virus-entry keywords and
      no viral-release keyword. The condition separates entry lysozymes from exit
      endolysins, which is what `rules/curated/README.md` asks of a curated rule.
- [ ] Review one colicin lysis protein and propose the bacteriocin-release term.
      21 of the 28 *E. coli* GO:0019835 annotations are colicin lysis proteins,
      one row each, all IEA; P05821 (colicin E1 lysis protein) is the candidate.
- [ ] Revisit the LAMBD/S GO:0045918 row. It is the one annotation in this corpus
      that the 2017 plan's obsoletion of the regulation terms would strand, and it
      is an accepted core function. Either propose a negative-regulation sibling
      under viral release, which GO does not have, or establish that GO:0048525
      *negative regulation of viral process* is an acceptable home.

## STATUS

- 2026-12-24: audit complete. All 120 rows on 61 gene products re-read, term
  states and GO-wide annotation counts re-checked live. Two reviews corrected
  (`source_defects` added to BPT4/5 and BPT7/16 for the KW-0081 entry-lysozyme
  mis-mapping) and the evidence note written. Nothing posted upstream. Remaining:
  a review of one colicin lysis protein, the curated rule for the keyword mapping,
  and the LAMBD/S GO:0045918 row.
- 2026-11-16: project scoped from the GO tracker backlog. No reviews started.

## NOTES

### 2026-12-24

- The 2026-11-16 footprint (104 rows, 51 genes) is superseded: 120 rows on 61
  gene products. GO:0051715 has gained four rows. The GO_TRACKER_BACKLOG index
  table still shows the old figure and is owned elsewhere.
- The scoping note's suspicion about the keyword mapping is confirmed and
  quantified: 15,505 of GO:0019835's 15,951 direct annotations are assigned by
  UniProt, and 31 of the 39 GO:0031640 rows here are GO_REF:0000043.
- The KW-0081 mapping fails in two opposite directions. Towards GO:0042742
  *defense response to bacterium*, it inverts the interspecies direction for a
  phage endolysin; that is recorded on BPPGK/lysK and BPPRD/XV. Towards
  GO:0031640, it mistakes a virion entry lysozyme for a host-killer; that is now
  recorded on BPT4/5 and BPT7/16.
- ARATH/LCR1's REMOVE row was left without a `source_defects` entry on purpose.
  The row comes from KW-0295 (Fungicide) and the review's grounds are that no
  antimicrobial activity has been *reported* for this defensin. That is not enough
  to tell UniProt its keyword is wrong, so the claim would be a query at best.
- GO:0005677 and the chromatin silencing complex were audited in the same batch;
  see [CHROMATIN_SILENCING_COMPLEX_OBSOLETION](CHROMATIN_SILENCING_COMPLEX_OBSOLETION.md).

### 2026-11-16

- Created from the [GO tracker backlog](GO_TRACKER_BACKLOG.md). Thread read
  in full, including the edited checklist.
- GO:0019835 still carries the KW-0204 (UniProt keyword "Cytolysis")
  definition source. The UniProt keyword mapping may be what keeps feeding
  annotations to the term.
