# RALGAPA1 manual review notes

Deep research was not run separately for this compact side of PTHR10063; review decisions use the RALGAPA1 GOA rows, the UniProt record, the Panther family slice, and the primary literature fetched with the family.

- PMID:19520869 identified the RalGAP1 and RalGAP2 heterodimers and showed that recombinant RalGAP1 accelerates RalA GTP hydrolysis by 280,000-fold in a beta-subunit-dependent assay. The GAP activity rows are therefore kept as the core RALGAPA1 function.
- The PANTHER small-GTPase signaling row is held as UNDECIDED because the unqualified GAP pathway-term question is deferred to `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md`; the InterPro small-GTPase regulation row remains a broad, non-core process statement for the same GAP activity, and RALGAPA1 additionally carries the more specific regulation of Ral protein signal transduction process.
- UniProt records cytoplasmic and nuclear localization by similarity, with the nucleus dependent on TCF3/E12 association. Both locations were retained; only the cytoplasmic site is core to Ral GAP signaling.
- The MAF1b IPI row from PMID:38141762 is a real Toxoplasma effector interaction with the RALGAPA1 GAP domain, but it is a generic `GO:0005515` row and does not add an informative host molecular function.
