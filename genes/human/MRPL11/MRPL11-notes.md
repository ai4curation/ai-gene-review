# MRPL11 annotation decisions

## Large-subunit assignment

Human 3J7Y, 3J9M, 5OOL and 5OOM model MRPL11 residues 18–157. These coordinates include residues missing in isoform 2 and end before the alternative C terminus of isoform 3. The chain in 7QI4 and 6ZM5 extends through residue 192 and matches canonical MRPL11 across both splice-variable segments. [Source](https://www.uniprot.org/uniprotkb/Q9Y3B7/entry)

Human uL11m and mL54 form the ST2 assembly intermediate at the base of the mitochondrial ribosomal stalk. In the mature 7QI4 structure MRPL11 Arg25 NH1 contacts mL54 Asp58 OD1 at 2.37 Å. [Source](https://pubmed.ncbi.nlm.nih.gov/38992089/)

In the human 7QI4 mitochondrial large subunit, MRPL11 chain J Lys124 NZ lies 2.71 Å from the OP2 phosphate oxygen of 16S rRNA U2171 on chain A. [Source](https://www.rcsb.org/structure/7QI4)

## Evidence for annotation refinements

The primary-workbook identification and its assay-specific interpretation are recorded in the [capture table](../../../interpro/panther/PTHR11661/rna_capture.tsv).

The sequence deposited as AB051338 by the authors of PMID:11543634 identifies human MRPL11 as the mitochondrial large-subunit L11 gene. The mapping experiment located its gene and did not measure protein synthesis. [Source](https://www.ebi.ac.uk/ena/browser/view/AB051338)

The deposited genomic fragment AB051338.1 spans parts of two exons. Translation in the deposited reading frame gives BAB54928.1, matching Q9Y3B7 residues 81–141. This identifies the mitochondrial uL11 gene but does not distinguish the three splice products. MitoCoP Table S1 protein group 11838 also contains all three. In contrast, chain J in 7QI4 resolves both splice-variable segments. [ENA AB051338](https://www.ebi.ac.uk/ena/browser/view/AB051338) · [7QI4](https://www.rcsb.org/structure/7QI4) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

## RNA capture and the bound RNA in the human particle

Castello Table S1 row 715 identifies MRPL11 in the crosslinked HeLa sample. [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/) “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.”

Baltz Table S1 row 395 identifies MRPL11 in class I. The enrichment identifies the protein and leaves its crosslinked RNA unspecified. [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “Application to a human embryonic kidney cell line identified close to 800 proteins.”

The 7QI4 coordinates directly resolve MRPL11 against mitochondrial 16S rRNA. [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/) “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” [Atom contacts](../../../interpro/panther/PTHR11661/rna_contacts.tsv)

The four accepted mitochondrial large-subunit rows entail the matrix via GO:0005761. MitoCarta3.0 assigns the protein to the matrix and cites a targeting signal. The two core functions retain the matrix location. [Workbook extraction](MRPL11-bioinformatics/inventories.tsv)
