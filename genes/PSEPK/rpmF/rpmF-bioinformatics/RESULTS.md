# bL32 in the PAO1 ribosome

We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet. [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [PDB 7UNU](https://www.rcsb.org/structure/7UNU), label chain AB is bL32 (Q9HZN4) and chain Y is 23S rRNA.

KT2440 Q88LL9 and PAO1 Q9HZN4 share 54 identities across 60 aligned positions (lengths 60 and 60).

In 7UNU the closest modeled heavy atoms of PAO1 bL32 and 23S Ribosomal RNA (chain Y) are 2.2 Å apart. Of 33 bL32 positions within 5 Å, 32 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. Distances include modeled heavy atoms. The alignment uses the full deposited sequences.

## Proteomics

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) identifies E. coli bL32 in row 386 under P02435, the secondary accession of [P0A7N4](https://www.uniprot.org/uniprotkb/P0A7N4/entry).

“This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1](Weimer-Table-S1.tsv) identifies PP_1911 (Q88LL9) in all three KT2440 control samples at row 375. These samples provide evidence of native protein expression. The fractionation measurement was made in E. coli.

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` on [Ishihama Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) with xlrd and openpyxl.

## UniRule provenance

[UR000036455](https://rest.uniprot.org/unirule/UR000036455.json) selects bacterial matches to HAMAP MF_00340 and excludes fragments. Its translation output is recorded below.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
