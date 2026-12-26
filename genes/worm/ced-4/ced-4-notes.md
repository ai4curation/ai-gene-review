# ced-4 notes

## 2026-09-30 APOPTOSIS manual review

CED-4 is the C. elegans Apaf-1-like adaptor for the canonical EGL-1/CED-9/CED-4/CED-3
apoptotic pathway. Its direct activity is to become an ATP/Mg-bound oligomeric
apoptosome that binds CED-3 and stimulates CED-3 autocatalytic maturation, not
to execute the death program itself [PMID:24065769, "CED-4 forms an octameric
apoptosome, which binds the CED-3 zymogen and facilitates its autocatalytic
maturation"]. Broad `GO:0006915 apoptotic process`, `GO:0043065 positive
regulation of apoptotic process`, `positive regulation of protein processing`,
and generic peptidase-activator rows were therefore narrowed to apoptotic
signaling or apoptotic cysteine-type endopeptidase activator activity.

- ATP/Mg and oligomerization are core CED-4 biochemistry. CED-4 preferentially
  binds ATP [PMID:11779177, "CED-4 exhibited a marked preference for ATP over
  dATP"], is held by CED-9 as an asymmetric dimer, and after EGL-1-dependent
  release further oligomerizes to stimulate CED-3 autoactivation
  [PMID:16208361, "The released CED-4 dimer further dimerizes to form a
  tetramer"].
- CED-3 binding is the informative interaction. Generic `protein binding`
  rows to CED-3 were narrowed to `GO:0089720 caspase binding` using both early
  two-hybrid work [PMID:9109415, "CED-4 was found to interact with CED-3"] and
  the later apoptosome/CED-3 structural study [PMID:24065769, "how CED-4
  recognizes CED-3"].
- CED-9 binding is real but the existing CED-4-side GO term is too generic.
  The structural and reconstitution evidence shows that CED-9 restrains CED-4
  until EGL-1 triggers CED-4 release [PMID:16208361, "This specific interaction
  prevents CED-4 from activating CED-3"], but `GO:0005515 protein binding` does
  not express that mechanism and no precise CED-9-binding MF term was available.
- CED-4 localization changes are part of pathway control. Endogenous CED-4 is
  mitochondrial with CED-9 in wild-type embryos, then becomes perinuclear or
  nuclear-envelope associated in cells induced to die [PMID:10688797,
  "Endogenous CED-9 and CED-4 proteins localized to mitochondria"; PMID:16938876,
  "matefin/SUN-1 is the NE receptor for CED-4"].
- The adenoviral E1B 19K paper supports a real viral BH-domain/CED-4
  interaction and CED-4-dependent FLICE activation in mammalian cells, but this
  is not the core worm function [PMID:9742122, "CED-4 interacts independently
  with two regions of E1B 19K: BH3 and the central conserved region"].
- CED-4 has two full-text-supported non-core outputs that should be kept
  separate from whole-cell apoptosis: a caspase-independent cell-size control
  phenotype in growth-regulator mutants [PMID:18635357, "CED-4 opposes the
  cell size regulatory action of TFG-1"] and a local CED-pathway role in
  eliminating transient presynaptic material in RME neurons [PMID:26074078, "the
  conserved apoptotic cell death (CED) pathway and axonal mitochondria are
  required for the elimination of transiently formed clusters of presynaptic
  components"].
- Several organismal endpoints were intentionally left conservative. Autophagy
  synthetic embryogenesis rows, a DRE-1/CED-9 F-box row, the BET-1/SUMO muscle
  homeostasis row, and the CED-3/miRNA heterochronic row are all biologically
  plausible tails of ced-4 biology, but their cached abstracts do not establish
  the exact CED-4 assertion.

## Session 2026-12-26 (claude-code): re-check of the REMOVE and over-annotated rows

Scope: every non-`protein binding` row that this review rejected, checked against the GOA row, the
way the resource annotated the whole paper (QuickGO by reference), and the paper itself.

Changed:
- GO:1902742 apoptotic process involved in development: over-annotated -> KEEP_AS_NON_CORE. CED-4 is core machinery of developmental apoptosis, and the ced-3 and egl-1 rows from the same paper were already kept.
- GO:0050829 defense response to Gram-negative bacterium: over-annotated -> KEEP_AS_NON_CORE. [PMID:11226309 "consistent with the conclusion that CED-3 and CED-4 are involved in a C. elegans defense response to S. typhimurium but not to P. aeruginosa"]. Changed in ced-3 and egl-1 too; ced-9 stays over-annotated.
- GO:0048598 embryonic morphogenesis: over-annotated -> KEEP_AS_NON_CORE, matching the atg-18 side of the same interaction. PMID:21285529 is abstract-only.
- GO:1900118 negative regulation of execution phase of apoptosis: REMOVE -> MARK_AS_OVER_ANNOTATED. The old reason, "CED-4 is not a negative regulator", is not true of every product of the gene.

Added:
- CED-4L (isoform b, P30429-1) has the opposite effect to CED-4S [PMID:8706125 "the minor transcript can act oppositely and prevent programmed cell death"] [PMID:9651369 "functions as a dominant negative inhibitor of CED-3 processing and attenuates cell death"]. Recorded in `functional_isoforms`, in the description, and as a NEW isoform-specific GO:0043066 row. Both papers are abstract-only.

Upheld: GO:0030155 regulation of cell adhesion (adhesion proteins are lost from ced-4 shed cells too) and the ARBA GO:0160108 row.
