# Human VWA3A

## Which form is predicted to be secreted?

The reviewed human entry A6NCI4 assigns a signal peptide to residues 1–24 of the canonical 1,184-residue protein. Its two VWA domains occupy residues 511–708 and 959–1131. All three alternative isoforms remove at least part of the canonical signal peptide. The tracheal cDNA sequences establish expression of splice variants, without testing their export. [UniProtKB A6NCI4](https://www.uniprot.org/uniprotkb/A6NCI4/entry)

## What does the matrix evidence establish?

Shao et al. define the core matrisome to include ECM glycoproteins. In the human master list, the VWA3A entry explicitly includes A6NCI4. The local TSV contains the original header and that row from the Hs_Matrisome_Masterlist sheet, downloaded on 1 January 2027. This is a predicted human matrix classification. Neither the classification nor the aggregate peptide detection rate reported for the database establishes biochemical activity. In Table 2 of the independent nerve proteomics comparison, VWA3A appears in the porcine-only column. The human nerve samples in that comparison provide no VWA3A detection. [MatrisomeDB 2.0](https://pubmed.ncbi.nlm.nih.gov/36399478/) · [Human matrisome master list](https://sites.google.com/uic.edu/matrisome/matrisome-annotations/homo-sapiens) · [Comparative nerve matrix proteomics](https://pubmed.ncbi.nlm.nih.gov/38283091/)

## What does the cilia evidence establish?

Patir et al. identify VWA3A in the human motile-cilia coexpression signature and among the candidates with a corresponding tissue immunostaining pattern. Mouse in situ hybridisation detects expression in ventricular ciliated cells. Chicken choroid plexus did not show the corresponding VWA3A signal at the examined stage. These observations identify cells expressing the gene. [source: PMID:32616903 "In support of our observations, ISH data from the Allen brain atlas for the selected genes showed positive staining of ciliated cells lining the ventricles of the mouse brain."] They do not resolve the position of the protein relative to the ciliary membrane or measure a role in beating or assembly. [Patir et al.](https://pubmed.ncbi.nlm.nih.gov/32616903/)

## Is there a candidate binding partner?

A PSICQUIC query for A6NCI4 returned one IntAct interaction, EBI-20922158, with histone H1.4 (P10412). The local MITAB file contains that source row. The study used crosslinking mass spectrometry in human nuclei. [source: PMID:30021884 "Here we use crosslinking mass spectrometry (XL-MS) to chart the protein-protein interactions in intact human nuclei."] A crosslink establishes proximity in that preparation, without identifying the isoform or demonstrating a histone-directed activity for secreted VWA3A. [Fasci et al.](https://pubmed.ncbi.nlm.nih.gov/30021884/) · [IntAct interaction](https://www.ebi.ac.uk/intact/interaction/EBI-20922158)

## Family scope

PANTHER release 19 assigns 22 leaves to PTHR46478:SF1. The family TSV preserves UniProtKB REST output for those accessions using accession, gene_primary, organism_name, protein_name, length, ft_signal, xref_panther and xref_interpro. Twenty animal records carry IPR002035. M3W5K9 is deleted. The Monosiga brevicollis protein A9V5C5 instead carries IPR000504 (RNA recognition motif). PAINT has no node annotation among the 43 tree nodes, and the production GO-CAM index has no A6NCI4 activity. Human and porcine matrix evidence does not justify assigning this location to the entire subfamily. [Human VWA3A](https://www.uniprot.org/uniprotkb/A6NCI4/entry) · [Monosiga protein](https://www.uniprot.org/uniprotkb/A9V5C5/entry)

## Scope of the MatrisomeDB import

A QuickGO search by reference (PMID:36399478, all taxa, 1 January 2027) reproduced the ADIPOQ reference audit: 285 rows, 274 distinct entities and 272 distinct entities with GO:0140149. GO_Central assigned all 272, including human VWA3A and ZP1–ZP4. Of these rows, 270 are TAS and two are IDA. The master-list category does not itself identify an interstitial compartment. Individual proteins may have independent localization evidence. ADIPOQ already has a separate matrix HDA row, whereas the VWA3A TAS row carries the matrix classification here. A human VWA3A peptide and tissue could not be verified through the MatrisomeDB site. The human assignment rests on the predicted master-list entry. [source: PMID:36399478 "Using de-novo sequence analysis, we predicted that there are 1,027 genes in the human genome encoding ECM and ECM-associated proteins (15,17)."]

Of 20 VWA-positive members, only A6NCI4 and F6RRG2 have a signal-peptide feature. The pig record illustrates the limitation of an empty feature field because Table 2 reports porcine VWA3A in matrix. A9V5C5 is a probable family misassignment given its RRM architecture and absence of a VWA signature. The release 19 tree rooted at PTN002470129 has 43 nodes and 22 leaves. The PAINT lookup returned zero annotated nodes, so the family-tree generator emitted no annotated-node file.
