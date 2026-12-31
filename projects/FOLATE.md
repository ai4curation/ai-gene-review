---
title: "Folate: folic acid vs folate class terms in GO"
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN, OBSOLETION]
index_group: CROSS_CUTTING
description: Should GO terms name folic acid (one synthetic molecule) or the folate class? Granularity analysis, gene and family reviews, GO-CAM and module checks.
species: [human, ECOLI, yeast, SCHPO, ARATH]
genes: [FOLR1, FOLR2, SLC19A1, SLC46A1, SLC25A32, FPGS, GGH, DHFR, MTHFD1, SHMT1, ALDH1L1, MTHFR, folA, folB, folC, folK, folP, abgA, abgB, abgT, AT2G32040, FLX1, RMA1, ade9, mtd1, shm2]
---

# Folate: folic acid vs folate class terms in GO

**Bottom line:** GO's folic acid terms (GO:0046655/6/7 metabolism, biosynthesis
and catabolism; folic acid binding, transport and receptor activity) are defined
on one molecule, folic acid, but used for the whole folate class. Folic acid is a
synthetic, oxidised vitamer that cells do not make, do not degrade as such and
mostly do not prefer; the in vivo folates are reduced, one-carbon-substituted
and often polyglutamylated. Proteins do discriminate between folates, but along
other axes (oxidation and one-carbon state for enzymes, mono- vs polyglutamate
for transport and retention, stereochemistry for receptors), none of which is
"folic acid vs the rest". We therefore recommend moving the process, binding,
transport and receptor terms to the class (merge GO:0046655 and GO:0046656 into
the class terms, obsolete GO:0046657, rename the rest), keeping molecule-level
terms only where the reaction really is on folic acid (folate reductase). About
38,000 molecule-level process annotations move, almost all from three
propagation sources: one PAINT node in the DHFR family, one in the AbgB/PM20D2
family, and two InterPro2GO mappings.

## Background

Val Wood asked on go-ontology issue 33117 whether GO should have folic acid
terms at all. ChEBI separates folic acid (CHEBI:27470; its dianion folate(2-),
CHEBI:62501) from the class of folic acids (CHEBI:37445; conjugate base
folates, CHEBI:67011). The molecule-level GO terms carry logical definitions on
CHEBI:62501, the class-level terms on CHEBI:37445. Chris Mungall's working
principle: annotating to the compound used in an experiment (synthetic folic
acid) is an antipattern, because GO describes in vivo biology; the open question
was whether rolling up to the class loses real specificity.

## Deliverables

| Deliverable | Where | Status |
|---|---|---|
| Granularity analysis, per function class, with proposals and annotation impact | [FOLATE/GRANULARITY_ANALYSIS.md](FOLATE/GRANULARITY_ANALYSIS.md) | done |
| Annotation counts snapshot (QuickGO, 2026-12-14) | [FOLATE/annotation_counts.yaml](FOLATE/annotation_counts.yaml) | done |
| GO-CAM check | [FOLATE/GOCAM_CHECK.md](FOLATE/GOCAM_CHECK.md) | done |
| Draft reply for go-ontology issue 33117 (not posted) | [FOLATE/DRAFT_REPLY_33117.md](FOLATE/DRAFT_REPLY_33117.md) | done, for Chris to post |
| Gene reviews, module and family reviews for folate uptake and transport | separate PR | in progress |
| Gene reviews and module for the folate cycle (one-carbon metabolism) | separate PR | in progress |
| Gene reviews, module and family reviews for biosynthesis, polyglutamylation, salvage and catabolism | separate PR | in progress |

## Key findings

1. **Text, logic and use disagree.** GO:0098838 "folate transmembrane
   transport" has a class-level text definition and a molecule-level logical
   definition. GO:0009397, the class-level catabolic term, has no annotations,
   while the molecule-level GO:0046657 has 9,748.
2. **The molecule-level annotations are almost all propagated.** GO:0046655:
   18,787 TreeGrafter rows from the DHFR PAINT node PTN000167322 plus 3,128 from
   one ARBA rule; GO:0046656: 5,681 InterPro2GO rows from aminodeoxychorismate
   lyase and dihydroneopterin triphosphate pyrophosphatase signatures;
   GO:0046657: 9,602 TreeGrafter rows from PTHR30575. Experimental rows are 13,
   19 and 6 respectively.
3. **The reduced folate carrier is the clearest case.** SLC19A1 has very low
   affinity for folic acid (Ki about 150-200 µM) against an influx Km of 3-7 µM for reduced
   folates, yet 600 TreeGrafter rows give the SLC19A1 clade "folic acid
   binding".
4. **The "folic acid catabolic" enzyme does not act on folic acid.** The
   PTHR30575 root node gives GO:0046657 to *E. coli* AbgAB and, by TreeGrafter,
   to 9,602 proteins; AbgAB is a p-aminobenzoyl-glutamate hydrolase for which
   [source: PMID:20190044 "Folic acid and a variety of dipeptides served as poor substrates"]. The same root node also carries a dipeptidase IBD seeded only
   by mammalian PM20D2 (a β-alanyl-lysine dipeptidase), which descends to AbgAB;
   PAINT already blocks the folate terms in opisthokonts with an IKR, so animal
   PM20D2 carries NOT rows. Even the *E. coli* "growth on folic acid" that led to
   the abg genes was growth on p-aminobenzoyl-glutamate contaminating commercial
   folic acid (PMID:9829935).
5. **This repo disagrees with itself.** Human reviews mostly ACCEPT or keep
   GO:0046655, yeast reviews MODIFY it to GO:0035999 or GO:0046654 (counts in
   the analysis), and the committed PTHR48069 family review assesses the DHFR
   GO:0046655 IBD as SOUND while this analysis proposes retiring it (revised in
   the biosynthesis content PR). This project's reviews follow the class reading
   consistently.

## Plan

- Gene reviews (all species), family reviews and modules are delivered in three
  content PRs, one per module area, each branched from `main`. This page will
  be updated in a separate status PR once they merge.
- Already reviewed before this project and in scope: human FOLR1, SLC46A1,
  SLC25A32, FPGS, DHFR, MTHFD1, SHMT1, MTHFR; yeast and *S. pombe* folate
  biosynthesis and one-carbon genes (FOL1-3, ABZ1-2, DFR1, MET7, SHM1-2, MIS1,
  ADE3, MTD1, MET12-13, FAU1; *S. pombe* fol1, fol3, dfr1, met7, met9, met11 and
  others). Human MTHFS is reviewed in a separate open PR.
- Upstream: the draft reply is for Chris to post. Nothing has been posted to any
  go-ontology issue from this project.
