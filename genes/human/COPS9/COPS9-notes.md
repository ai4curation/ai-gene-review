# Human COPS9

## Two protein products

The reviewed Q8WXC6 entry names the displayed 57-residue protein CSNAP (isoform 1, Q8WXC6-2). MYEOV2-L (isoform 2, Q8WXC6-1) is the longer splice product. Use the product names alongside the accessions because the isoform numbers and accession suffixes run in opposite order.

Rozen and colleagues purified the short protein with human CSN, measured its stoichiometry, and compared CSNAP and MYEOV2-L directly. Figure 4A of PMID:26456823 separates the cytoplasmic, soluble nuclear and chromatin-associated fractions of HeLa cells. After UV exposure the short CSNAP band increases in the nucleoplasmic and chromatin fractions. The long product does not show this redistribution. Figure 4B and the accompanying text report mobility measurements of fluorescent CSNAP in the cytosol and nucleus of living HEK293 cells. These measurements resolve a soluble cytosolic pool independently of the name of the cytoplasmic fraction. The UV result demonstrates recruitment, without establishing that CSNAP repairs DNA. The tracked publication cache holds the abstract; these figure observations come from the full paper (PMC5724754).

The knockout phenotype and the complex chemistry answer different questions. Loss of CSNAP reduces proliferation (PMID:26456823). PMID:31367012 distinguishes CSNAP-dependent CRL binding from cullin deneddylation, which persists without CSNAP. Cryo-EM places the short protein in the CSN3–CSN8 groove, and kinetic measurements show lower affinity for CUL1/RBX1 in the presence of CSNAP (PMID:41577659). The cullin-RING ligase cycle module describes this regulatory contribution alongside CSN5-mediated catalysis. The production GO-CAM activity index has no hit for Q8WXC6 or either splice product.

Ebina and colleagues studied the long product in PMID:23776465. Figures 2 and 3 show reduced L11 neddylation and increased nucleoplasmic L11 upon expression of Myeov2. Knockdown did not increase basal L11 neddylation. Co-precipitation of tagged Myeov2 with CSN components does not establish incorporation into the stoichiometric complex. The human Swiss-Prot entry records both co-association and the subsequent isoform comparison.

## Annotation scope

The canonical QuickGO export contains 14 rows, including three distinct binding partners. PMID:23776465 accounts for one COPS9 row, on nucleoplasm. The human QuickGO reference-wide query independently recovered this row; the two explicit isoform-accession queries returned no records. Swiss-Prot separately lists GO:1904750 and GO:2000435, consistent with the long-form gain-of-expression results. These claims are recorded under MYEOV2-L without duplicating them as new gene-wide proposals. Neither the paper nor the PANTHER tree makes the endogenous basal contribution of this splice product clear. No production GO-CAM activity for COPS9 was found. Evidence was reviewed manually after the Falcon research provider was unavailable.

An exact QuickGO search for GO:0005829 on human Q8WXC6, mouse Q3U898 and bovine Q32PD7 returned zero rows. Human Figure 4B supplies separate evidence for cytosol. The compartment is part of cytoplasm; both original cytoplasm rows remain in the review.
The same exact-term query for human COPS9 and nucleoplasm returned three rows, providing a positive control for the comparator search.

Human COP9 subunits COPS3 (Q9UNS2) and COPS8 (Q99627) each have an exact cytosol IDA from GO_REF:0000052. COPS6 (Q7L5N1) has three cytosol TAS annotations from Reactome. All three comparators were checked in human QuickGO on 2026-12-23 with goUsage=exact for GO:0005829. The proposed COPS9 location is supported independently by the human short-product imaging experiment.
