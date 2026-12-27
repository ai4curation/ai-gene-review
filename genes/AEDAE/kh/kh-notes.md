# Aedes aegypti kynurenine 3-monooxygenase

## Chemistry and physiological role

The kh product (Q86PM2, AAEL008879) hydroxylates L-kynurenine to 3-hydroxy-L-kynurenine. Han et al. measured catalytic efficiencies of 149 and 10 min⁻¹ mM⁻¹ with NADPH and NADH, respectively. The latter can donate electrons in vitro. This comparison measures oxidation of a cosubstrate during kynurenine hydroxylation. It gives no evidence of net NAD synthesis from tryptophan. [Han et al., Results, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2629591/)

Figure 1 and the Discussion distinguish the mosquito pathway from the mammalian route through quinolinate. Han et al. report that mosquitoes lack kynureninase. The curated UniProt miscellaneous comment also identifies downstream gaps at HAAO and QPRT. The automatic pathway field in the same record assigns NAD biosynthesis from kynurenine despite those gaps. [Han et al., Figure 1 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2629591/) · [UniProt Q86PM2](https://www.uniprot.org/uniprotkb/Q86PM2/entry)

KMO makes the precursor shared by the xanthurenate and ommochrome branches. Li et al. followed 3-hydroxykynurenine into the compound eye during pupal development and attributed pigment formation there to subsequent oxidation. This separates KMO's precursor-producing step from the terminal oxidation. The fly KMO Cinnabar also has experimental annotations to ommochrome biosynthesis. [Li et al., pigment study](https://pubmed.ncbi.nlm.nih.gov/10333572/) · [Fly KMO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A1Z746&goId=GO%3A0006727)

## Localization and PAINT

The outer mitochondrial membrane annotation is an orthology inference. Rat Kmo (O88867), the named ISS donor, has direct experimental annotations for this location. Han et al. discuss membrane association of mosquito KMO on the basis of hydrophobic sequence and solubility. Their study does not localize native KMO within mosquito mitochondria. Two predicted C-terminal helices support membrane insertion, but sequence alone does not distinguish the inner and outer membranes. [Rat Kmo annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=O88867&goId=GO%3A0005741) · [Mosquito study, Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC2629591/)

The 14 source rows include no IBA. Q86PM2, rat O88867 and human O15229 share PTHR46028:SF2. The PAINT export places KMO activity at PTN001417860 and outer mitochondrial membrane at PTN000350492. A candidate PAINT request is to check whether the Aedes protein descends from each assertion when the species becomes eligible. Neither assertion specifies an NAD biosynthetic pathway. [Family membership](../../../interpro/panther/PTHR46028/PTHR46028-entries.csv) · [PAINT export](../../../interpro/panther/PTHR46028/PTHR46028-paint.tsv)

Cornel et al. linked the white-eye phenotype to mosquito kh and observed rescue, providing direct mutant evidence for participation in ommochrome biosynthesis. [Cornel et al., PMID:9569641](https://pubmed.ncbi.nlm.nih.gov/9569641/)

Han et al. sequenced the mutant transcript and reported an in-frame 54-residue deletion. UniProt maps the matching feature VSP_036237 to residues 379–432 of the reference sequence. This interval contains the predicted 397–420 helix and the predicted substrate-binding residue at 410. The feature overlap is a sequence observation. The study attributed the loss of activity to the deletion without testing either feature separately. [Han et al., PMID:12974953](https://pmc.ncbi.nlm.nih.gov/articles/PMC2629591/) · [UniProt Q86PM2](https://www.uniprot.org/uniprotkb/Q86PM2/entry)

The PTHR46028 family review accepts the ancestral activity and localization assignments. Its description of the downstream NAD pathway needs taxonomic qualification for mosquitoes. [PTHR46028 family review](../../../interpro/panther/PTHR46028/PTHR46028-review.yaml)
