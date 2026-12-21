# MRPL37 annotation decisions

## Protein forms

In MitoCoP Table S1, groups 744 (A6NHR2 and H0Y4J2) and 12418 (S4R369) are marked identified. Row 657 lists Q9BZE1 as NotID_364. The gene-level summary in row 581 combines all three groups under MRPL37. [Source](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

Unreviewed human S4R369 maps to RefSeq NP_001317531.1 and is 483 residues long. It matches the first 398 residues of the 423-residue reviewed Q9BZE1 and has a different C terminus. The Q9BZE1 record has no alternative-product entry for this form. [Source](https://www.uniprot.org/uniprotkb/S4R369/entry)

Human 7QI4 resolves the displayed Q9BZE1 chain through residue 423. The distinct C terminus of S4R369 is absent from that model. The available structural and proteomic evidence leaves open whether this longer form enters mature ribosomes. [Source](https://www.rcsb.org/structure/7QI4)

## RNA specificity

RBPbase identifies MRPL37 (Q9BZE1, ENSG00000116221) in the Castello HeLa-RIC dataset RBPBASE000000009.1. Row 23352, column F of the human workbook records a positive result. [Source](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx)

In the independent RBDmap Table S1, the RBDpep worksheet identifies MRPL37 peptide DPLPTIASR (234–242) within the RNA-associated fragment 234–249 in row 130. The peptides at 163–172 and 216–223 appear on the candidate worksheet. The experiment does not identify a single crosslinked amino acid. [Source](https://pmc-oa-opendata.s3.amazonaws.com/PMC5003815.1/mmc2.xlsx)

In the human 7QI4 particle the shortest distance from any heavy atom of mL37 to modeled mRNA is 70.76 Å. The RBDmap fragment 234–249 is 93.45 Å from modeled mRNA and 25.94 Å from 16S rRNA. These coordinates leave the cellular context of the mRNA crosslink unresolved. [Source](https://www.rcsb.org/structure/7QI4)

## Mitochondrial locations

Kenmochi et al. deposited GenBank AB051344 for human MRPL37. Its coding sequence for BAB54934.1 is labeled mitochondrial ribosomal protein L37 and matches residues 399–423 of Q9BZE1. This ties the large-subunit protein to the mapping study independently of the historical name L2mt. [Source](https://www.ebi.ac.uk/ena/browser/view/AB051344)

In human 6ZM5 the nearest modeled mL37–OXA1L pair is Lys63 NZ and Leu434 CD2, 5.69 Å apart. The reported binding pocket for the OXA1L C-terminal helix includes bL28m, uL29m and an rRNA element. mL37 is a constituent of this membrane-associated 39S particle. [Source](https://www.rcsb.org/structure/6ZM5)

The 16-residue RBDmap fragment at positions 234–249 of Q9BZE1 also occurs in S4R369, A6NHR2 and H0Y4J2. It establishes an RNA-associated region at gene level. The sequence alone cannot assign the cellular crosslink to one of those four protein forms. The C-terminal coding segment deposited as BAB54934.1 matches residues 399–423 of Q9BZE1. [RBDmap Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5003815.1/mmc2.xlsx) [ENA AB051344](https://www.ebi.ac.uk/ena/browser/view/AB051344)
