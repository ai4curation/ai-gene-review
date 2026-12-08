# MTOR review notes

Falcon deep research was attempted after `just fetch-gene human MTOR`, but the
local deep-research client reported that provider `falcon` was unavailable in
this runtime. This file therefore records the manual evidence synthesis used for
the review.

## Core model

- MTOR is the catalytic kinase subunit shared by mTORC1 and mTORC2. UniProt
  summarizes the two-complex split and records serine, threonine and putative
  tyrosine phosphotransferase reactions, with serine/threonine kinase activity
  as the overwhelming physiological activity.
- mTORC1 contains MTOR, RPTOR and MLST8, is recruited to the lysosomal membrane
  by amino-acid signaling, is activated by RHEB, and phosphorylates regulators
  of translation, autophagy, lysosome biogenesis and anabolic metabolism. The
  existing `mtor_complex_signaling` module and the production mTORC1 GO-CAMs
  model this as MTOR protein serine/threonine kinase activity in TORC1 signaling
  at the lysosomal membrane.
- mTORC2 contains MTOR, RICTOR, MAPKAP1, MLST8 and PRR5-family subunits, and
  phosphorylates AGC-family kinases including AKT, SGK1 and PKC. The existing
  mTORC2 GO-CAM models this as MTOR protein serine/threonine kinase activity in
  TORC2 signaling at the plasma membrane.
- The mTORC1/mTORC2 membership rows are kept, as are the exact TORC1 and TORC2
  process rows. The broad kinase rows are retained only where they name MTOR's
  serine/threonine or secondary tyrosine phosphorylation chemistry; generic
  `kinase activity` and `protein kinase activity` rows are too general beside
  those exact terms.

## Non-core and over-annotated calls

- The three RNA polymerase III promoter sequence-specific DNA-binding rows from
  PMID:20233713 come from mTORC1 occupancy at Pol III templates. PMID:20543138
  explains MTOR's presence at tRNA and 5S rRNA genes by TFIIIC binding DNA and
  by MTOR associating with TFIIIC, so those rows over-interpret chromatin
  occupancy as direct sequence-specific DNA binding by MTOR. The TFIIIC-binding
  row and the positive regulation of Pol III transcription row are retained as
  non-core nuclear outputs.
- Nuclear-envelope MTOR associated with RanBP2, the phagosome pool, the Golgi,
  endoplasmic-reticulum and mitochondrial-outer-membrane pools, and structural
  inositol hexakisphosphate binding are kept as context-specific, non-core
  biology.
- Bare `GO:0005515` protein-binding rows are removed under the local protein
  binding policy. Specific binding terms such as identical protein binding,
  TFIIIC-class transcription factor complex binding and ribosome binding are
  retained when the evidence supports them.
- Cytoplasm is treated under `projects/CYTOPLASM.md`: cytoplasm rows are too
  general once the review asserts lysosomal membrane, endoplasmic reticulum
  membrane, Golgi membrane, mitochondrial outer membrane, plasma membrane and
  nuclear-envelope locations. Generic endomembrane-system and membrane rows are
  also too general.
- Several propagated mouse claims, including PML body, dendrite, pain,
  circadian/locomotor and osteoclast rows, are not rejected on title-level
  evidence; they are left undecided unless this review could see human,
  row-local evidence for the exact assertion.

## Mechanobiology context

MTOR is downstream of mechanical inputs in multiple settings rather than a
primary sensor. The laminar-shear Reactome row places mTORC2 downstream of
PIEZO1/PECAM1-CDH5-KDR/P2RY2 signaling to AKT; that is a supported endothelial
mechanotransduction context, but it remains peripheral to MTOR's core kinase
function. ACTN4, YAP1/WWTR1, Rho/ROCK and the ECM/integrin batches cover the
more direct mechanobiology layers.
