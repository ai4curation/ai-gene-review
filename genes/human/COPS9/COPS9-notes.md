# Human COPS9

## Two protein products

The reviewed Q8WXC6 entry names the displayed 57-residue protein CSNAP (isoform 1, Q8WXC6-2). MYEOV2-L (isoform 2, Q8WXC6-1) is the longer splice product. Use the product names alongside the accessions because the isoform numbers and accession suffixes run in opposite order.

Rozen and colleagues purified the short protein with human CSN, measured its stoichiometry, and compared CSNAP and MYEOV2-L directly. Figure 4A of PMID:26456823 separates the cytoplasmic, soluble nuclear and chromatin-associated fractions of HeLa cells. After UV exposure the short CSNAP band increases in the nucleoplasmic and chromatin fractions. The long product does not show this redistribution. Figure 4B and the accompanying text report mobility measurements of fluorescent CSNAP in the cytosol and nucleus of living HEK293 cells. These measurements resolve a soluble cytosolic pool independently of the name of the cytoplasmic fraction. The UV result demonstrates recruitment, without establishing that CSNAP repairs DNA. The tracked publication cache holds the abstract; these figure observations come from the full paper (PMC5724754).

The knockout phenotype and the complex chemistry answer different questions. Loss of CSNAP reduces proliferation (PMID:26456823). PMID:31367012 distinguishes CSNAP-dependent CRL binding from cullin deneddylation, which persists without CSNAP. Cryo-EM places the short protein in the CSN3–CSN8 groove in contact with CSN1 (Fig. 1c), and kinetic measurements show lower affinity for CUL1/RBX1 in the presence of CSNAP (PMID:41577659). The cullin-RING ligase cycle module describes this regulatory contribution alongside CSN5-mediated catalysis. The production GO-CAM activity index has no hit for Q8WXC6 or either splice product.

Ebina and colleagues studied the long product in PMID:23776465. Figures 2 and 3 show reduced L11 neddylation and increased nucleoplasmic L11 upon expression of Myeov2. Knockdown did not increase basal L11 neddylation. Figure 1E recovered COPS5, CUL1 and CUL3 with tagged Myeov2. FD-region deletion impaired the association, mapped by Swiss-Prot to isoform 2 residues 60–89. These co-precipitations do not establish direct cullin binding. In the later native gel-filtration comparison (PMID:26456823, Figure 2C), MYEOV2-L eluted separately from CSN. The human Swiss-Prot entry records both co-association and the subsequent isoform comparison.

## Annotation scope

The canonical QuickGO export contains 14 rows, including three distinct binding partners. PMID:23776465 accounts for one COPS9 row, on nucleoplasm. The human QuickGO reference-wide query independently recovered this row; the two explicit isoform-accession queries returned no records. Swiss-Prot lists GO:1904750 and GO:2000435 as IMP:UniProtKB. Neither appears in the 14-row canonical GOA export. Both describe the long-form gain-of-expression results. The accession queries do not establish why the exports differ. These claims are recorded under MYEOV2-L without duplicating them as new gene-wide proposals. Neither the paper nor the PANTHER tree makes the endogenous basal contribution of this splice product clear. No production GO-CAM activity for COPS9 was found. Evidence was reviewed manually after the Falcon research provider was unavailable.

An exact QuickGO search for GO:0005829 on human Q8WXC6, mouse Q3U898 and bovine Q32PD7 returned zero rows. Human Figure 4B supplies separate evidence for cytosol. The compartment is part of cytoplasm; both original cytoplasm rows remain in the review.
The same exact-term query for human COPS9 and nucleoplasm returned three rows, providing a positive control for the comparator search.

Human COP9 subunits COPS3 (Q9UNS2) and COPS8 (Q99627) each have an exact cytosol IDA from GO_REF:0000052. COPS6 (Q7L5N1) has three cytosol TAS annotations from Reactome. All three comparators were checked in human QuickGO on 2026-12-23 with goUsage=exact for GO:0005829. The proposed COPS9 location is supported independently by the human short-product imaging experiment.

## Family evidence and molecular function

In the release-19 IBD.gaf dated 2026-08-28, the lookup matched GAF column 2 (persistent PTN identifier) and column 7 (IBD). All 55 persistent node IDs of PTHR28562 returned zero IBD rows. The identical query over the 80 PTHR31954 node IDs recovered three IBD rows: GO:0036064 and GO:0008017 at PTN001277489 and GO:0007288 at PTN002841493.

The exact QuickGO query for Q7JVR7 and GO:0008180 returned one ISS row from UniProt citing GO_REF:0000024, with human Q8WXC6 as its donor. The 67-residue Drosophila protein is CG17059. This transfer supplies no independent fly stoichiometry measurement. The release tree includes single mouse, zebrafish and fly leaves. Eighteen of the 23 represented species have a single leaf. Extra leaves occur in chimpanzee, gorilla, cat, dog and Xenopus laevis. Copy number alone does not establish functional divergence.

The CSN affinity experiments measure a complex property. A QuickGO molecular-function search covered protein binding regulators, ubiquitin ligase binding and molecular adaptors. GO:0031625 would assert binding to the ligase by CSNAP itself. GO:0060090 would assert a bridging role. Neither is established by comparing complexes with and without CSNAP. The existing CSN interaction rows do not give an informative replacement for this subunit-specific regulatory effect.

The release-19 PTHR28562 tree contains 55 persistent nodes and 28 leaves from 23 species. The leaf assignments are SF1 (23), SF2 (2) and SF3 (3). Human Q8WXC6 is AN14, PTN002523891, in SF3. To reproduce these counts, load the family with `PantherRelease().tree("PTHR28562")`, select nodes with a nonempty `long_id`, group by `subfamily_of` and count distinct species prefixes of the leaf identifiers. The human leaf identifier is `HUMAN|HGNC=21314|UniProtKB=Q8WXC6`. The PAINT-specific extractor emits no node file for this family without a PAINT slice.
