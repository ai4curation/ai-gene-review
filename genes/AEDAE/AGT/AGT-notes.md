# Aedes aegypti alanine:glyoxylate aminotransferase

## Reaction and substrate specificity

Han and colleagues compared AeAGT (Q3LSM4, AAEL010480) with other aminotransferases. Purified AeAGT transferred the amino group of alanine to glyoxylate. Table 1 gives a turnover number of 117 s⁻¹ for alanine. The products are glycine and pyruvate. The authors detected AeAGT protein in pupae and adults. A contribution to glyoxylate disposal follows directly from the reaction. The source of the glyoxylate in the intact mosquito remains uncertain. [PMID:16681462, Results and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC1533304/)

The Results report specific activities of 0.50 for alanine with glyoxylate and 0.02 for serine with pyruvate, in µmol per second per mg of protein. Figure 5 uses glyoxylate as acceptor for serine, so the figure by itself cannot substantiate the serine:pyruvate reaction. The Results and Figure 5 disagree on the acceptor. UniProt follows the figure, so the reported rate cannot be assigned unambiguously to the serine:pyruvate reaction. The study provides no evidence that serine turnover is a physiological role for AeAGT. AeAGT and its mosquito paralog HKT also differ in their substrate profiles. [PMID:16681462, Results and Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1533304/)

Crystallography identified a dimer with active-site pyridoxal phosphate. Separate structures contain bound glyoxylate and alanine. These data support the cofactor assignment and complement the enzyme assay. [PMID:16990263, “The PLP co-factor is covalently bound to the active site in the crystal structure, and its binding site is similar to those of other AGTs.”](https://pubmed.ncbi.nlm.nih.gov/16990263/) · [Glyoxylate complex, PDB 2HUI](https://www.rcsb.org/structure/2HUI) · [Alanine complex, PDB 2HUU](https://www.rcsb.org/structure/2HUU)

## Peroxisome assignment

The ISS donor, human AGXT (P21549), has experimental peroxisome annotations. Han et al. predicted peroxisomal targeting from sequence. The mosquito sequence ends in GKM. Their immunoblots establish tissue and developmental expression, but do not resolve subcellular location. The organelle assignment remains a non-core prediction. [Human donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P21549&goId=GO%3A0005777) · [PMID:16681462, Figure 3 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC1533304/)

## Candidate PAINT request

All eight Aedes GOA rows lack IBA evidence. AeAGT and human AGXT are both classified in PTHR21152:SF40. PTN000475663 carries ancestral annotations for alanine:glyoxylate transamination and glyoxylate catabolism, with loss calls at PTN002326790. Peroxisome is gained at PTN000475539. Ask PAINT to verify the mosquito placement for those functions when Aedes is included. The disputed serine:pyruvate assignment merits separate scrutiny before propagating the family’s GO:0004760 annotation. [Family members](../../../interpro/panther/PTHR21152/PTHR21152-entries.csv) · [PAINT annotations and losses](../../../interpro/panther/PTHR21152/PTHR21152-paint.tsv)


The Results name pyruvate as the acceptor for the low serine activity. The Figure 5 caption says “Glyoxylate was used as the amino group acceptor for all amino acids, except for glycine.” UniProt Q3LSM4 assigns glyoxylate to serine in its FUNCTION comment. The paralog’s curated reactions cannot settle what was measured for AeAGT. [Results and Figure 5, PMID:16681462](https://pmc.ncbi.nlm.nih.gov/articles/PMC1533304/#fig5)

The family review assesses the ancestral glycine biosynthetic process as sound and serine:pyruvate transamination as unresolved. Both mosquito paralogs belong to SF40. [PTHR21152 family review](../../../interpro/panther/PTHR21152/PTHR21152-review.yaml) · [Subfamily assignments](../../../interpro/panther/PTHR21152/PTHR21152-entries.csv)
