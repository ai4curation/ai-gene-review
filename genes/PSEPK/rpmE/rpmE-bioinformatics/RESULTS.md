# KT2440 type A bL31 in the bacterial ribosome

“We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) “The high-resolution and quality of the EM map of structure II-A allowed building several Mg2+ ions and water molecules, as well as the Zn2+ ions in ribosomal proteins bL31 and bL36.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) [7UNU](https://www.rcsb.org/structure/7UNU) contains PAO1 bL31 (label chain ZA, Q9HUD0). To reproduce, run `python check_interfaces.py 7UNU.cif.gz ../rpmE-uniprot.txt` with Biopython and SciPy from this directory. The script reads the [deposited coordinates](https://files.rcsb.org/download/7UNU.cif.gz) and the [E. coli K-12 bL31 sequence](https://rest.uniprot.org/uniprotkb/P0A7M9.fasta). Global alignments use BLOSUM62 and gap opening and extension scores of −10 and −0.5. Distances use modeled heavy atoms. The comparison uses reviewed Q88CU3 because UniProt flags erroneous initiation in the original AAN70652.1 translation.

KT2440 Q88CU3 and PAO1 Q9HUD0 share 46 identities across 71 aligned residue pairs.

E. coli P0A7M9 and KT2440 Q88CU3 share 38 identities across 70 aligned residue pairs; conserved cysteines (E. coli/KT2440) are 16/16, 18/18, 37/37, 40/40.

PAO1 bL31 lies 18.4 Å from 16S Ribosomal RNA (chain A); 0 bL31 positions are within 5 Å and 0 are identical in KT2440.

PAO1 bL31 lies 10.9 Å from 23S Ribosomal RNA (chain Y); 0 bL31 positions are within 5 Å and 0 are identical in KT2440.

PAO1 bL31 lies 2.6 Å from 5S Ribosomal RNA (chain Z); 4 bL31 positions are within 5 Å and 4 are identical in KT2440.

PAO1 bL31 C16 SG is 2.33 Å from the modeled zinc and aligns to KT2440 C16.

PAO1 bL31 C18 SG is 2.32 Å from the modeled zinc and aligns to KT2440 C18.

PAO1 bL31 C37 SG is 2.32 Å from the modeled zinc and aligns to KT2440 C37.

PAO1 bL31 C40 SG is 2.33 Å from the modeled zinc and aligns to KT2440 C40.

## Proteomic records

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) lists RL31_ECOLI under P02432, a secondary accession of P0A7M9. “This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1](Weimer-Table-S1.tsv) identifies rpmE in all three KT2440 whole-cell controls. Reproduce these extracts with `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` using xlrd and openpyxl on the [Ishihama supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and the [Weimer supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Translation mapping

[UR000103188](https://rest.uniprot.org/unirule/UR000103188) applies MF_00501 to nonfragment bacterial proteins lacking MF_00502. A separate condition covers chloroplasts. The main rule emits the following GO cross-reference.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
