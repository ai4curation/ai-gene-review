# RALGAPA2 manual review notes

Deep research was not run separately for this compact side of PTHR10063; review decisions use the RALGAPA2 GOA rows, the UniProt record, the Panther family slice, and the primary literature fetched with the family.

- PMID:19520869 identified the RalGAP1 and RalGAP2 heterodimers, each with a catalytic alpha subunit and a common beta subunit, and established RalA as the biochemical substrate. RALGAPA2 therefore has the same core Ral GAP activity as RALGAPA1 by family-level inference and orthology.
- The Ral-specific PANTHER process row is held as UNDECIDED because the unqualified GAP pathway-term question is deferred to `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md`; RALGAPA2's core function is anchored by an additive regulation of Ral protein signal transduction row inferred from RalGAP1 and AS250/KIAA1219 evidence.
- PMID:16490346 reports human AS250/RALGAPA2 as an adipocyte Akt substrate in a KIAA1219/RALGAPB-containing complex, supporting a cytoplasmic RalGAP-like complex but not a detectable effect on the insulin outputs tested in that paper.
- The nucleus IEA is marked over-annotated for RALGAPA2 because the human UniProt entry records only cytoplasm, while the InterPro2GO nucleus row appears to propagate a family-level nuclear location from RALGAPA1's conditional TCF3/E12-associated nuclear note.
- The tear-fluid proteomics extracellular-region row is treated as over-annotated. The assay detects proteins in pooled tears from breast-cancer patients and controls and does not establish an extracellular RALGAPA2 function.
