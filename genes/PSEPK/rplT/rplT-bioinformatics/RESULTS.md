# KT2440 bL20 and its 23S rRNA interface

“70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In the [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz), chain PA is PAO1 bL20 (Q9I0A2, entity 42) and chain Y is 23S rRNA. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy to compare the deposited sequence with KT2440 and map heavy-atom contacts within 5 Å.

KT2440 Q88K24 and PAO1 Q9I0A2 share 112 identities across 118 aligned positions (lengths 118 and 118).

In 7UNU the closest modeled heavy atoms of PAO1 bL20 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 64 bL20 positions within 5 Å, 62 are identical in KT2440.

## Native expression and ortholog fractionation

“This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) The [Table S1 extract](Weimer-Table-S1.tsv) identifies Q88K24 in three KT2440 whole-cell controls. “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Table S2](Ishihama-Table-S2.tsv) identifies E. coli bL20 as RL20_ECOLI (P02421). The first dataset supports expression in KT2440. The second supplies the cytosolic fraction evidence used in the compartment inference.

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with openpyxl and xlrd on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Rule provenance

GO outputs in the [UR000036481 record](https://rest.uniprot.org/unirule/UR000036481)

```json
{"database":"GO","id":"GO:0000027","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
