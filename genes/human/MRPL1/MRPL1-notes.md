# MRPL1 annotation decisions

## RNA specificity

In human 7QI5, MRPL1 chain z makes three residue-pair contacts within 4 Å of the E/E-site tRNA. Arg211 NH2 lies 3.18 Å from the OP2 phosphate oxygen of A21 and Leu221 CD2 lies 3.23 Å from A57 C2. The structural valine tRNA in the central protuberance lies 58.90 Å away. The direct ligand here is the exiting tRNA. [Source](https://www.rcsb.org/structure/7QI5)

In the 7QI6 hybrid state, the uL1m chain makes three residue-pair contacts within 4 Å of P/E-tRNA, including Lys212 NZ at 2.25 Å from A17 OP2. The nearest mRNA heavy atoms are 30.46 Å from uL1m in 7QI6 and 39.32 Å in 7QI5. These models resolve the exit-tRNA interface and leave the substrate of the cellular mRNA-capture assays unidentified. [Source](https://www.rcsb.org/structure/7QI6)

Human 7QI5 contains 29 residue-pair contacts within 4 Å between chain z of uL1m and mitochondrial 16S rRNA. Arg292 NH2 is 2.71 Å from the ribose O2′ of A2784. The protein also contacts uL9m across 35 residue pairs. Glu301 OE1 is 2.55 Å from Arg191 NH2 of uL9m. The uL1m positions match canonical Q9BYD6 sequence version 2. [Source](https://www.rcsb.org/structure/7QI5)

RBPbase row 23315 for MRPL1 (ENSG00000169288) is positive in column F, the Castello HeLa poly(A) RNA-capture dataset RBPBASE000000009.1. [Source](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx)

RBPbase row 23315 for MRPL1 (ENSG00000169288) is positive in column D, the Baltz HEK293 poly(A) RNA-capture dataset RBPBASE000000007.1. [Source](https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx)

## Feedback and mitochondrial localization

Free E. coli L1 (rplA, P0A7L0) represses synthesis of L11 and L1 via a site upstream of rplK on their shared mRNA. PMID:6354472 supports the bacterial donor with a direct negative regulation of translation annotation. The gene arrangement and transcript target are part of the feedback mechanism. [Source](https://pubmed.ncbi.nlm.nih.gov/6354472/)

Human MRPL1 is nuclear encoded. The nuclear MRPL1 transcript and mitochondrial translation substrates do not form the bacterial rplK–rplA operon. Poly(A)-RNA crosslinking supports physical association but does not show a feedback effect on translation of any human transcript. [Source](https://www.uniprot.org/uniprotkb/Q9BYD6/entry)

MitoCoP Table S1 lists Q9BYD6 and H0Y8N7 in protein group 10013 (sheet 2, row 627), with Q9BYD6 and MRPL1 in the gene-level inventory (sheet 3, row 555). The organellar call is supported at gene level. [Source](https://pubmed.ncbi.nlm.nih.gov/34800366/)

## Structural coverage across studies

The 2018 assembly study explicitly identified uL1m as missing from its 3J9M structural model. Later flux measurements place incorporation after precursor LSU formation. The distinct post-translocation 7A5K structure also places human MRPL1 beside tRNA. [Early assembly study](https://pubmed.ncbi.nlm.nih.gov/29444443/) · [Flux analysis](https://pubmed.ncbi.nlm.nih.gov/38992089/) · [Post-translocation structure](https://www.rcsb.org/structure/7A5K)

The HeLa workbook identifies MRPL1 specifically in the crosslinked sample (Table S1, row 681). Figure 1C reports the RNA composition: “As expected, mRNA was the predominant RNA population, followed by a residual pool of rRNA and mitochondrial rRNA (Figure 1C).” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/)

The HEK293 workbook places MRPL1 in class I (Table S1, row 242, NP_064621, Q9BYD6;A0PJ79). In the UV-treated RNA eluate “the rRNA content increased to 36%, likely reflecting crosslinking of ribosomes to mRNA transcripts”. Neither protein list specifies an mRNA sequence in direct contact with MRPL1. The two RNA-binding HDA rows remain distinct. [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/)

In the classical 7QI5 model, Arg211 contacts E/E-tRNA. In the hybrid 7QI6 model, Lys212 contacts P/E-tRNA. A least-squares fit of the two models on 1,553 matched 16S phosphate atoms gives a backbone RMSD of 1.11 Å. The Cα displacements are 12.89 Å for Arg211 and 8.47 Å for the rRNA-contacting Arg292. Refitting the 1,505 phosphates with residuals below 2 Å gives 13.29 and 8.84 Å, respectively. These are differences between deposited states. The comparison does not measure a rate or establish a temporal sequence. The modeled mRNA is 39.32 and 30.46 Å from uL1m in the respective states. [7QI5](https://www.rcsb.org/structure/7QI5) · [7QI6](https://www.rcsb.org/structure/7QI6)
