# RALGAPA2 manual review notes

Deep research was not run separately for this compact side of PTHR10063; review decisions use the RALGAPA2 GOA rows, the UniProt record, the Panther family slice, and the primary literature fetched with the family.

- PMID:19520869 identified the RalGAP1 and RalGAP2 heterodimers, each with a catalytic alpha subunit and a common beta subunit, and established RalA as the biochemical substrate. RALGAPA2 therefore has the same core Ral GAP activity as RALGAPA1 by family-level inference and orthology.
- The Ral-specific PANTHER process row is held as UNDECIDED because the unqualified GAP pathway-term question is deferred to `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md`; RALGAPA2's core function is anchored by an additive regulation of Ral protein signal transduction row inferred from RalGAP1 and AS250/KIAA1219 evidence.
- PMID:16490346 reports human AS250/RALGAPA2 as an adipocyte Akt substrate in a KIAA1219/RALGAPB-containing complex, supporting a cytoplasmic RalGAP-like complex but not a detectable effect on the insulin outputs tested in that paper.
- The nucleus IEA is marked over-annotated for RALGAPA2 because the human UniProt entry records only cytoplasm, while the InterPro2GO nucleus row appears to propagate a family-level nuclear location from RALGAPA1's conditional TCF3/E12-associated nuclear note.
- The tear-fluid proteomics extracellular-region row is treated as over-annotated. The assay detects proteins in pooled tears from breast-cancer patients and controls and does not establish an extracellular RALGAPA2 function.

## Small-GTPase decision follow-up

On 2026-12-03, cmungall chose a practical version of option C for this repository. [Small-GTPase project decision](../../../projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md#decision) Withdraw the local GO:0032485 proposal and retain the RALA and RALB substrate relationships on the GAP activity.

- The mouse PAINT seed (MGI:3036245, UniProtKB:A3KGS3) has an MGI IMP for GO:0032484 from PMID:21148297. Figure 7B shows increased insulin-stimulated glucose uptake after loss of RGC2 in 3T3-L1 adipocytes. Figure 7F also shows increased cell-surface GLUT4 after RGC depletion. This supplies the replacement process and its sign by orthology. The earlier AS250 study reported only a slight effect on GLUT4 translocation (PMID:16490346).
- In human prostate epithelial cells, RALGAPA2 depletion increased migration (PMID:31058283). This separately supports negative regulation of epithelial cell migration. The experiments do not resolve an individual Ral substrate for this phenotype.

### Mouse PAINT seed evidence

The mouse seed MGI:3036245 corresponds to UniProtKB:A3KGS3 (Ralgapa2). QuickGO returned these MGI rows on 2026-12-17. The two GAP activity rows are separate records from the same paper. [QuickGO exact-term query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=A3KGS3&goId=GO%3A0005096%2CGO%3A0032484&goUsage=exact&assignedBy=MGI)

| QuickGO record | Relation | GO term | Evidence | Reference | Annotation date |
| --- | --- | --- | --- | --- | --- |
| UniProtKB:A3KGS3!206090726 | acts_upstream_of_or_within | GO:0032484 | IMP | PMID:21148297 | 2012-06-15 |
| UniProtKB:A3KGS3!206090734 | enables | GO:0005096 | IGI | PMID:21148297 | 2012-06-15 |
| UniProtKB:A3KGS3!206090735 | enables | GO:0005096 | IGI | PMID:21148297 | 2012-06-15 |
