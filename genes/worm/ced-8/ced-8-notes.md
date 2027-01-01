# ced-8 notes

## Substitution context

ced-4 and ced-9 (the originally assigned apoptosis pair) are already reviewed
on main, as are egl-1, ced-3, ced-13, ced-6 and ced-7, and
`modules/c_elegans_core_apoptosis.yaml` already models the
EGL-1 -| CED-9 -| CED-4 -> CED-3 cascade with CED-3 cleavage of CED-8 as the
hand-off to engulfment. ced-8 was therefore curated as the closest unreviewed
apoptosis relative: the execution-phase scramblase that the core module
already names but had no gene review for. ced-10 (engulfing-cell Rac) is the
paired review in the same PR.

## Mechanism

- CED-8 is the sole worm XK/Xkr-family protein
  [source: PMID:23845944 "CED-8, the only Caenorhabditis elegans Xk-family homolog, also promoted apoptotic PtdSer exposure and cell-corpse engulfment"].
- It acts in the dying cell, downstream of CED-9/CED-3. CED-3 cleavage after
  the N-terminal segment activates it
  [source: PMID:24225442 "Cleavage of CED-8 by CED-3 activates its proapoptotic function"]. Deleting residues 1-22 causes
  constitutive surface phosphatidylserine (UniProt mutagenesis), so the
  N terminus is autoinhibitory in cells.
- Direct activity: purified full-length CED-8 and the processed construct
  scramble lipids in proteoliposomes at similar rates
  [source: PMID:40781244 "Unexpectedly, we found that full-length hXkr4 and CED-8 scramble lipids"].
  So cleavage is not required for intrinsic in vitro activity; in vivo it
  presumably relieves autoinhibition / membrane-composition gating. This is
  the main open mechanistic question and is recorded as a suggested
  experiment, not resolved by assertion.
- The 2025 reconstitution paper describes its processed construct as
  residues 22-420, while the reviewed UniProt entry O17386 is 458 aa. Not
  treated as a gene-model issue: the difference is in the construct/isoform
  used, and no annotation in this review depends on the C-terminal length.

## Curation decisions

- Core: phospholipid scramblase activity (GO:0017128), phosphatidylserine
  exposure (GO:0070782), execution phase of apoptosis (GO:0097194), plasma
  membrane (GO:0005886). The MF row has direct reconstitution evidence, not
  only downstream phosphatidylserine phenotypes.
- Engulfment of apoptotic cell (IBA + IMP) is KEEP_AS_NON_CORE, not ACCEPT:
  CED-8 exposes the eat-me signal in the dying cell; engulfment is executed
  by the neighbour. Alternative considered: MARK_AS_OVER_ANNOTATED, by
  symmetry with ced-6's programmed-cell-death row. Kept non-core because the
  IMP phenotype (failed corpse clearance) is a real contribution to the
  engulfment process, and the IBA transfer agrees with it.
- Programmed cell death (GO:0012501, 3 IMP rows) is TOO_GENERAL: execution
  phase + phosphatidylserine exposure are asserted. The germline row
  (PMID:9927601) is abstract-only in cache and the abstract does not name
  ced-8; UniProt records CED-8 as not required for germ cell corpse
  engulfment from that study. The verdict judges the term, not that evidence.
- No NEW terms: scramblase activity, phosphatidylserine exposure, execution
  phase and plasma membrane already cover the mechanism. A positive
  regulation of engulfment term was considered and rejected as redundant
  with the engulfment row plus phosphatidylserine exposure.
- IBA rows (plasma membrane, engulfment, phosphatidylserine exposure,
  apoptotic process involved in development) all agree with direct worm
  rows and none is removed/downgraded. `just phylo worm ced-8` could not run:
  the PANTHER 19.0 release cache is absent in this checkout
  (.cache/panther_release/PANTHER19.0.sqlite not found). Phylo is a
  follow-up, not a blocker, since no verdict disputes a transfer.
- The WormBase description
  [source: file:worm/ced-8/ced-8-deep-research-wormbase.md "a homolog of the human putative membrane transporter XK; ced-8 is required for apoptosis to occur with normal speed"]
  is correct but pre-scramblase; assessed in the reference_review and
  descriptions file.
