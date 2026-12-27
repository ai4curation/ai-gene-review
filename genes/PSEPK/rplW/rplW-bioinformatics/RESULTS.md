# RNA and partner contacts of KT2440 uL23

KT2440 uL23 and PAO1 Q9HWD7 (7UNU chain SA) share 82 identities over 99 aligned residue pairs (sequence lengths 99 and 99). KT2440 uL23 and E. coli K-12 P0ADZ0 share 56 identities over 99 aligned residue pairs (sequence lengths 99 and 100). In the PAO1 model, the closest uL23 and 23S rRNA heavy atoms are LYS44 NZ (chain SA) and A141 OP1 (chain Y), 2.3 Å apart. The distance refers to modeled heavy atoms. “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” “70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID 35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) · [PAO1 structure](https://www.rcsb.org/structure/7UNU)

E. coli uL23 Glu18 aligns to E17 in KT2440 Q88QN3. The reviewed donor record identifies this position in the MUTAGEN feature at residue 18. The experimental paper reports the effect of changing the exposed glutamate. “Mutation of an exposed glutamate in L23 prevents Trigger Factor from interacting with ribosomes and nascent chains, and causes protein aggregation and conditional lethality in cells that lack the protein repair function of the DnaK chaperone.” [PMID 12226666](https://pubmed.ncbi.nlm.nih.gov/12226666/) · [Donor record](https://www.uniprot.org/uniprotkb/P0ADZ0/entry)

Six of the eight uL23 residues within 5.0 Å of Ffh in E. coli 5GAF have identical aligned residues in KT2440. The E. coli structure contains a ribosome stalled on a modified PhoA signal sequence. “The interaction areas of the NG domain with the RNC approach the mean resolution of the complex (4.3 Å) and are established through NG loops 1 and 2, which clamp the N-terminal helix of uL29 and contact the C-terminal tail of uL23 (Fig. 2d–e).” This comparison establishes the positions in the donor model and their sequence correspondence. KT2440 binding affinities have yet to be measured. [PMID 26804923](https://pubmed.ncbi.nlm.nih.gov/26804923/) · [RNC–SRP structure](https://www.rcsb.org/structure/5GAF)

| 5GAF uL23, E. coli reference | KT2440 Q88QN3 |
|---|---|
| E18 | E17 |
| L50 | L49 |
| F51 | F50 |
| E52 | N51 |
| V53 | V52 |
| D94 | D93 |
| F95 | F94 |
| V96 | S95 |

Run `python check_structure.py 7UNU.cif.gz P0ADZ0.txt 5GAF.cif.gz` in this directory. The script globally aligns the reference sequences with BLOSUM62. In 5GAF, it selects uL23 heavy atoms (label chain W) within 5.0 Å of an Ffh heavy atom (IA), then maps model positions to E. coli and KT2440. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz) · [Donor sequence, version 1](https://rest.uniprot.org/uniprotkb/P0ADZ0.txt) · [5GAF coordinates](https://files.rcsb.org/download/5GAF.cif.gz)

The KT2440 inventory identifies Tig (PP_2299) and Ffh (PP_1461). The TSV contains the symbols, accessions, loci and protein names for these two rows. [Inventory](../../../../projects/P_PUTIDA/data/psepk_gene_list.tsv) · [Partner records](partners.tsv)

Weimer et al. Table S1, worksheet Add. File_2_Tab1, row 228 lists “rplW”, “PP_0456”, “Q88QN3” and “50S ribosomal protein L23”. The extract reproduces columns A–D and G–I, including the three control intensities. [PMID 39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) · [Workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) · [Extract](Weimer-Table-S1.tsv)
