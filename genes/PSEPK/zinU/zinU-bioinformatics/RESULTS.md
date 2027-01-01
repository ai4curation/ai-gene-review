# KT2440 ZinU and experimentally characterized YjiA homologs

KT2440 ZinU (PP_4639, Q88E29) and both assayed enterobacterial proteins match the YjiA-specific NCBIfam NF008578. The alignment covers 316 paired residues in each comparison. E. coli K-12 P24203 shares 169 identities with Q88E29 and Salmonella SL1344 A0A0H3NQ07 shares 163. Each donor is 318 residues long and Q88E29 is 323.

The Walker A loop GFLGAGKTT at positions 11–19 of both donors aligns exactly to Q88E29 residues 10–18. Donor CICC at 64–67 aligns to target CVCC at 63–66.

The deposited E. coli K-12 YjiA structure 4IXM identifies P24203 as its polymer and BL21(DE3) as the expression host. In chain A, Glu37 OE1, Glu42 OE2 and Cys66 SG contact zinc 401 at 2.131, 2.129 and 2.320 Å, respectively. All three ligands align to the same residue type in KT2440 ZinU (Glu36, Glu41 and Cys65). Other crystal metal sites were excluded from this comparison. This tests conservation of a Zn-binding site without assigning the metal occupying native ZinU.

Run `python compare_yjia.py INPUT_DIRECTORY` with [P24203 entry 171](https://rest.uniprot.org/unisave/P24203?versions=171&format=txt) as P24203.txt, [A0A0H3NQ07 entry 45](https://rest.uniprot.org/unisave/A0A0H3NQ07?versions=45&format=txt) as A0A0H3NQ07.txt and [4IXM.cif](https://files.rcsb.org/download/4IXM.cif). The script uses the tracked Q88E29 sequence, Biopython global alignment with BLOSUM62 and gap penalties of 10 for opening and 0.5 for extension, and the deposited metal contacts.

## Phylogenetic placement and localization

PTN002300961 is the PA4604 (Q9HVI5) leaf AN19 in PANTHER 19.0. Its lineage is AN0 → AN14 → AN15 → AN16 → AN18 → AN19. The E. coli YjiA leaf AN22 shares AN18 with the PAO1 graft, whereas yeast Zng1p (AN90) branches off at AN16 and E. coli YeiR (AN446) at AN14. Q88E29 has no reference leaf in this release. To reproduce, use PantherRelease.locate_node for the imported TreeGrafter identifier and tree("PTHR13748").lineage for each reference leaf. The KT2440 export has no IBA rows.

AN14 (PTN000348904) has four positive IBD records. Cytoplasm has an E. coli YjiA seed and three Arabidopsis seeds. Zinc binding has E. coli YeiR as its seed. Zinc chaperone activity and protein maturation are seeded by eukaryotic client studies. All four propagate to PA4604, but the KT2440 export contains only cytoplasm. The closely related bacterial YjiA experiments establish nucleotide hydrolysis and metal binding. Their measured outputs do not establish transfer to an acceptor. [PAINT table](../../../../interpro/panther/PTHR13748/PTHR13748-paint.tsv)

Ishihama Table S2 identifies P24203 in the E. coli MC4100 cytosolic fraction with two parent ions. The first four columns for that protein are reproduced in Ishihama-Table-S2.tsv. [Published Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

## Native protein and translation evidence

Weimer-Table-S1.tsv contains columns A–C and G–I, header row 3 and data row 640 of worksheet Add. File_2_Tab1. Q88E29 has reported log2 LFQ values in all three KT2440 total-proteome controls. These values identify the protein without localizing it or measuring its activity. [Published supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

RS-counts.csv contains the header and complete PP_4639 row from the authors' [ribosome-profiling dataset](https://github.com/jdtibochab/pputidame/blob/8a02709511296499fee154285661ac27ad8c9c62/datasets/omics/RS-counts.csv). The PP_RS24170 row identifies translation of the locus independently of proteomics.
