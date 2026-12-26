# PfThiM and the thiazole branch of vitamin B1 synthesis

UniProtKB Q8I527 identifies PF3D7_1239600 on chromosome 12 of the 3D7 reference proteome. QuickGO returned seven rows for this accession on 2026-12-26. [UniProt record](ThiM-uniprot.txt) · [QuickGO records](ThiM-goa.tsv)

## Reaction and pathway membership

Wrenger et al. report an apparent Km of 68 µM for the thiazole substrate of recombinant PfThiM. The 12 µM value is for PfThiD with a pyrimidine substrate. The abstract establishes the parasite species but gives no isolate, expression system or boundaries for the PfThiM construct. [PMID:16497163](https://pubmed.ncbi.nlm.nih.gov/16497163/)

> In contrast, bacteria, fungi, plants and, as reported here, Plasmodium falciparum, possess a vitamin B1 biosynthesis pathway. The plasmodial pathway identified consists of the three vitamin B1 biosynthetic enzymes 5-(2-hydroxy-ethyl)-4-methylthiazole (THZ) kinase (ThiM), 4-amino-5-hydroxymethyl-2-methylpyrimidine (HMP)/HMP-P kinase (ThiD) and thiamine phosphate synthase (ThiE). Recombinant PfThiM and PfThiD proteins were biochemically characterised, revealing K(m)app values of 68 microM for THZ and 12 microM for HMP.

The InterPro, EC and Rhea mappings support the kinase activity. UniPathway places the thiazole phosphorylation step within thiamine diphosphate synthesis. The latter annotation describes the fate of the precursor. The immediate product is the phosphorylated thiazole. [External mappings](ThiM-mappings.txt) · [InterPro2GO](../../../rules/arba/_interpro2go.txt)

## GeneDB citation and PAINT coverage

Across the 74 committed PLAF7 GOA files at revision `6bbd0aa8557`, 19 GeneDB ISS rows cite PMID:12368867. They cover 11 distinct protein accessions, all dated 20071001 with empty WITH/FROM. Examples include IspE on chromosome 5, PTPS on 6, ThiM on 12 and DHO on 14. GeneDB used Hall et al. as a shared reference for its annotation method. Both ThiM rows need the original sequence donor to make their inference traceable. The independent recombinant enzyme assay above supports the activity and pathway assignments. [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/)

> During annotation, we assign Gene Ontology terms to the predicted gene products, and observe clustering of some malaria-specific terms to specific chromosomes.

No IBA is exported to Q8I527. A search for Q8I527 and PF3D7_1239600 in all 3,352 lines of the PANTHER 19.0 Plasmodium sequence classification returned no match (SHA-256 `1632107ceb324422bc1414e9ce10dc6971a228ec79b7b494228b1ef1b4dcf120`). UniProt identifies the InterPro family IPR000417 and gives no PANTHER cross-reference. The candidate request is to check PANTHER family membership for the experimentally characterized kinase. Assigning an ancestral PAINT node would require an actual tree placement. [PANTHER 19.0 classification](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/PTHR19.0_plasmodium) · [UniProt record](ThiM-uniprot.txt)
