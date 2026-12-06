# CLPB review notes

## 2026-12-06

Reviewed human CLPB in PTHR11638, the ClpA/ClpB AAA+ unfoldase and Hsp100 family. The only human family member is Q9H078/CLPB in PANTHER subfamily SF93, MITOCHONDRIAL DISAGGREGASE.

Core function: CLPB is the metazoan mitochondrial AAA+ disaggregase Skd3. The UniProt entry places it in the mitochondrial intermembrane space based on PMID:25597510, PMID:31522117, PMID:32866687 and PMID:34115842. Direct primary literature supports ATP hydrolysis and ATP-dependent protein-disaggregase activity:

- PMID:25597510 identified pathogenic CLPB alleles and used an in vitro assay to measure ATPase activity; the R408G disease variant abolished ATPase function.
- PMID:32573439 reconstituted Skd3/CLPB disaggregation of luciferase aggregates and showed Walker A, Walker B and pore-loop mutations impair ATP hydrolysis and disaggregase activity.
- PMID:35247700 measured robust ATPase activity of the mature IMS form, residues 127-707.
- PMID:36170828 measured PARL-cleaved Skd3 ATPase kinetics and solved a substrate-bound complex.
- PMID:36745679 characterized apo and substrate-bound CLPB and showed the CLPB-N127 complex is competent for ATPase and disaggregase activity.

Reviewed row decisions:

- Removed all bare GO:0005515 protein-binding rows. The PHB/MAVS/AKAP1/ATAD3A contacts from PMID:31522117 have a biological signaling interpretation, but their informative GO rows are the RIG-I and antiviral innate immune response process rows; the generic protein-binding row still falls under the bare-protein-binding removal policy.
- Accepted the IEA and experimental ATP binding / ATP hydrolysis / ATP-dependent protein disaggregase rows because the AAA+ domain binds ATP and multiple purified-protein studies directly measured ATP hydrolysis and protein-disaggregation activity.
- Marked the PANTHER root GO:0005737 cytoplasm IBA as TOO_GENERAL for human CLPB because direct evidence resolves it to the mitochondrial intermembrane space.
- Accepted both mitochondrial and mitochondrial intermembrane-space rows. The organelle root is useful and should coexist with the IMS row under `projects/ORGANELLES.md`.
- Kept PMID:31522117 RIG-I signaling pathway and antiviral innate immune response as non-core. The paper showed a stimulus-dependent bridge between PHB complexes and MAVS, but this is a signaling-scaffold role for a subset of CLPB rather than the conserved IMS disaggregase activity.
- Marked the PMID:34115842 granulocyte differentiation row as over-annotated: the paper directly showed impaired granulocytic differentiation after genetic loss of CLPB or expression of CLPB variants, but the mechanism runs through mitochondrial proteostasis and apoptosis rather than a differentiation step directly executed by CLPB.
- Left the PMID:34140661 granulocyte differentiation row UNDECIDED because the cached record is abstract-only and reports CLPB variants, dominant-negative refoldase defects and neutropenia but not the exact differentiation assay behind the IMP row.

Heat-response handling:

- UniProt has a direct human CLPB GO:0034605 cellular response to heat row citing PMID:2745427. The cached abstract of PMID:2745427 is a 1989 study of heat-shock gene expression in IMR-90 fibroblasts, listing induced proteins by apparent molecular weight and hsp70 promoter activity; it does not identify CLPB/SKD3. I recorded a probable `WRONG_REFERENCE` source defect asking UniProt to check the row.
- PAINT also seeds the PTHR11638 root GO:0034605 IBD with UniProtKB:Q9H078. The family review previously left the metazoan CLPB/SF93 branch in the supported heat-response scope; this CLPB review adds an `ADD_IRD` request at PTN000909021 to prune the metazoan mitochondrial disaggregase branch.

No module or GO-CAM was added. Human CLPB has a real but single-gene mitochondrial disaggregation function, and the one pathway-like role in RIG-I/MAVS signaling is stimulus-specific and already outside the conserved core function. Production RIG-I GO-CAMs cover MAVS-centered signaling, but CLPB is not indexed in `gocams/index.tsv`, so this PR only records the non-core CLPB row.
