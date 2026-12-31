# tlcd4b (DICDI) - Research Notes

## Gene Identity

- **UniProt**: Q550S9 (TLC4B_DICDI)
- **Gene**: tlcd4b (synonyms: tmem56b)
- **ORF**: DDB_G0277029
- **Organism**: Dictyostelium discoideum (social amoeba)
- **Product**: TLC domain-containing protein 4 B / Transmembrane protein 56 homolog B

## Domain Architecture

The protein contains a single TLC (TRAM/LAG1/CLN8) domain spanning residues 44-243 (PROSITE PS50922), within the broader TLC domain-containing family signature (IPR050846, residues 10-247). It has six predicted transmembrane helices and is a multi-pass integral membrane protein of 257 amino acids.

Relevant InterPro signatures:
- IPR006634: TRAM/LAG1/CLN8 homology domain (Pfam PF03798: TRAM_LAG1_CLN8)
- IPR050846: TLC domain-containing (family-level)
- PANTHER: PTHR13439 (CT120 protein family)

## Assays and limits of transfer

Sheokand and colleagues expressed TLCD1 in Flp-In T-REx 293 cells and identified acyltransferase activities for TLCD1 and human CLN8. [source: PMID:39970228 "Flp-In T-REx 293 cells with inducible expression of TLCD1 WT or mutant variants were seeded in 15-cm plates in a standard culture medium (for a typical purification, 10 plates were used)."] [source: PMID:39970228 "We demonstrate that TLCD1 is an evolutionarily conserved lysophosphatidylethanolamine acyltransferase, which regulates cellular phospholipid composition and generates previously undescribed fatty acid and thiamine (vitamin B1) esters as its secondary products."] [source: PMID:39970228 "Furthermore, we establish that human TLCD protein CLN8, mutations of which cause fatal neurodegenerative Batten disease, is a lysophosphatidylglycerol acyltransferase."] The tested proteins do not establish an acyltransferase reaction or a phospholipid metabolic process for Dictyostelium Q550S9.

Human TMEM56/TLCD4 (Q96MV1) belongs to PTHR13439:SF1, whereas Q550S9 and the amoebal paralog tlcd4a (Q550T0) belong to SF0 and tlcd4c (Q55BP8) to SF47. TMEM56 is a family comparator and is not a seed on either IBA. These paralogs leave room for different mechanisms within the broad lipid-homeostasis process. HEK293T cells with different expression levels showed changes in hexosylceramides. [source: PMID:42087192 "Based on the assumption that TMEM56 participates in lipid metabolism as other TLC domain-containing proteins do, we analyzed lipid profiles of HEK293T cells with different TMEM56 expression levels."] [source: PMID:42087192 "This migratory phenotype correlated with changes in lipid composition: TMEM56 overexpression increased levels of hexosylated ceramides (HexCer), particularly C20-HexCer species, whereas knockdown reduced them."] An interaction with CerS2 leaves open a regulatory mechanism. [source: PMID:42087192 "Co-immunoprecipitation assays indicate that TMEM56 physically interacts with ceramide synthase 2 (CerS2), suggesting a role in lipid signaling pathways."]

## Compartment evidence

Fission yeast Tlc4 occurs in several compartments. [source: PMID:37078207 "Here, we found that the ceramide synthase (CerS) homolog in the fission yeast Schizosaccharomyces pombe Tlc4 (SPAC17A2.02c) suppressed NE defects in cells lacking the NE proteins Lem2 and Bqt4."] [source: PMID:37078207 "Tlc4 was localized at the NE and endoplasmic reticulum, similar to CerS proteins, and also showed unique additional localization at the cis- and medial-Golgi cisternae."] Mammalian TMEM56 gave a stronger native Golgi signal than ER signal. Tagged constructs likewise localized to the Golgi in HEK293T cells. [source: PMID:42087192 "Strong TMEM56 bands were found in the Golgi fraction and a weaker signal in ER and mitochondrial fractions (Fig. 3b)."] [source: PMID:42087192 "Representative confocal immunofluorescence images of HEK293T cells constitutively expressing C-terminal Flag or GFP-tagged TMEM56."] [source: PMID:42087192 "In line with our western blot results on subcellular fractions, TMEM56 localization in the Golgi apparatus was confirmed for both Flag- and GFP-tagged proteins (Fig. 3c)."] Neither study identifies the site of action of amoebal tlcd4b.

## Dictyostelium evidence

A Europe PMC search on 2026-12-27 for Dictyostelium combined with tlcd4b, tmem56b, DDB_G0277029 or Q550S9 returned no records. The two genome publications linked to Q550S9 describe sequencing and provide no gene-specific functional assay. The accessions are listed in the reviewed Q550S9 record. [source: PMID:12097910 "Here we report the sequence of the largest, chromosome 2, which at 8 megabases (Mb) represents about 25% of the genome."] [source: PMID:15875012 "Here we describe the genome of the best-studied member of this group, Dictyostelium discoideum."] The organism has an experimentally characterized IPC synthase, DdIPCS1. [source: PMID:39286488 "The IPC synthase, DdIPCS1, shares multiple sequence motifs with yeast IPC and human sphingomyelin synthases and localizes to the Golgi apparatus as well as the contractile vacuole of D. discoideum."]

The BioReason report predicts ceramidase activity. The existing OpenScientist assessment found no direct test of Q550S9. Both ceramide hydrolysis and lysophospholipid acyl transfer remain unassigned. The PAINT tree supports the broad lipid-homeostasis process at PTN001412312. PTN000335242 supports a possible ER pool. Q550S9 and all four ER seeds descend from the Unikonts branch PTN000335243 below PTN000335242. The four seeds are the human and mouse TLCD3B and CLN8 pairs. Their deeper common ancestor, PTN002491609, is a metazoan duplication node outside the Q550S9 lineage. See tlcd4b-phylo.yaml.

Fission yeast Tlc4 provides a precedent for a non-catalytic mechanism. [source: PMID:37078207 "Here, we found that the ceramide synthase (CerS) homolog in the fission yeast Schizosaccharomyces pombe Tlc4 (SPAC17A2.02c) suppressed NE defects in cells lacking the NE proteins Lem2 and Bqt4."] [source: PMID:37078207 "Tlc4 possesses a TRAM/LAG1/CLN8 domain that is conserved in CerS proteins and functions through its non-catalytic activity."]

The human TLC family contains 16 members, including six ceramide synthases. [source: PMID:39970228 "Both TLCD1 and FLD-1 belong to the TLCD family of proteins, which contain 16 members in the human genome (Fig. 1A and fig. S1A) (6)."] [source: PMID:39970228 "Six human TLCD proteins have a well-defined function as ceramide synthases (CERSs), catalyzing the incorporation of fatty acyl-coenzyme As (CoAs) onto sphingoid bases (7)."] The CerS2/CerS5 chimera experiment localized acyl-chain specificity to part of the TLC domain. [source: PMID:22144673 "Remarkably, a chimeric CerS5/2 protein containing the first 158 residues and the last 83 residues of CerS2 displayed specificity toward C16-CoA, and a chimeric CerS2/5 protein containing the first 150 residues and the last 79 residues of CerS5 displayed specificity toward C22-CoA, demonstrating that a minimal region of 150 residues is sufficient for retaining CerS specificity."] Lipidomics in Dictyostelium identified phosphoinositol-containing sphingolipids. This provides organismal context rather than a substrate assignment for Q550S9. [source: PMID:39286488 "By combining lipidomics with a bioinformatics-based cloning strategy, we show here that D. discoideum produces phosphoinositol-containing sphingolipids with predominantly phytoceramide backbones."]
