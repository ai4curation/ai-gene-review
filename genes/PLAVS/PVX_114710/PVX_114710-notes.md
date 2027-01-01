# Sal-1 adenylosuccinate synthetase (PVX_114710)

## Reaction and evidence

Sal-1 UniProtKB A5K2F3 is a reviewed member of PTHR11846:SF0. Its record assigns EC 6.3.4.4 and RHEA:15753 by HAMAP. The product is adenylosuccinate. Adenylosuccinate lyase performs the subsequent cleavage to AMP. The GO definition for the AMP pathway starts at IMP, so salvage of the purine ring is compatible with GO:0044208. [UniProtKB](https://www.uniprot.org/uniprotkb/A5K2F3/entry) · [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0044208)

Jayalakshmi et al. identify the ortholog and the assayed construct. “We have cloned the Plasmodium falciparum adenylosuccinate synthetase gene.” “The gene was shown to code for a functionally active protein by functional complementation in a purA mutant strain of Escherichia coli, H1238.” The authors place this reaction downstream of salvage. “In the parasite, adenylosuccinate synthetase is involved in the synthesis of AMP from IMP formed during the salvage of the purine base, hypoxanthine.” [PMID:12071700](https://pubmed.ncbi.nlm.nih.gov/12071700/)

The kinetic evidence identifies the ligands in the ortholog. “We present here kinetic evidence that unlike all other AdSS, Plasmodium falciparum AdSS (PfAdSS) has ordered substrate binding.” “Inhibition studies show that binding of GTP requires IMP binding while aspartate binds to the enzyme-IMP-GTP complex.” The Sal-1 inference concerns the ligands. The binding order remains specific to the experiment. [PMID:15500910](https://pubmed.ncbi.nlm.nih.gov/15500910/)

Magnesium is predicted in the Sal-1 UniProt cofactor record. The ortholog provides structural evidence. “We report here the crystal structure of adenylosuccinate synthetase from the malaria parasite, Plasmodium falciparum, complexed to 6-phosphoryl IMP, GDP, Mg2+ and the aspartate analogue, hadacidin at 2 A resolution.” [PMID:14729341](https://pubmed.ncbi.nlm.nih.gov/14729341/)

## Published Sal-1 locus labels

Crowther et al. pair the entries “Adenylosuccinate lyase (P. vivax)” and “PVX_114710” in Table 1. Their synthetase row names PF13_0287. The table reports melting temperatures. The same authors' subsequent activity study again pairs the P. vivax locus with lyase, this time with EC 4.3.2.2. Both tables were checked in the primary articles. Their protein label and Sal-1 locus identify different reactions, and neither provides a Sal-1 synthetase assay with a sequence-verified construct. [PMID:19470714, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2819745/#T1) · [PMID:20018159, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3270315/#T1)

## Family placement and candidate PAINT request

PANTHER 19.0 has no PTHR11846 leaf for A5K2F3. The Sal-1 TreeGrafter WITH/FROM identifier PTN000932081 resolves to the *P. falciparum* Q8IDF6 leaf, AN175. The August 2026 annotation export lists GO:0004019, GO:0005737, GO:0044208 and GO:0046040 at that leaf. The family PAINT slice records each term as an IBD at the ancestral node PTN000217844. For a future Sal-1 reference leaf, check transmission of the ligase, IMP metabolism and AMP branch annotations from that node. Cytoplasm is a broad prediction. I found no direct localization in the studies cited here. [3D7 donor placement](../../PLAF7/Adss/Adss-phylo.yaml) · [Family PAINT assertions](../../../interpro/panther/PTHR11846/PTHR11846-paint.tsv) · [TreeGrafter download](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

## Evidence limits

HAMAP MF_03125 predicts binding sites for GTP, IMP and magnesium and the acid/base pair at positions 26 and 54 in Sal-1. PAINT's AMP-biosynthesis seeds are mouse, human and fission yeast. Its IMP-metabolism seeds are two rat proteins. The reaction conserved in the parasite ortholog supports both process assignments. [Sal-1 features](PVX_114710-uniprot.txt) · [Family seed list](../../../interpro/panther/PTHR11846/PTHR11846-paint.tsv)

The Falcon and Perplexity research providers lacked credentials in this workspace. The primary papers and database records cited above were checked directly.
