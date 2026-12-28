# bL35 in the bacterial large ribosomal subunit

## Protein identity and the 23S rRNA interface

“70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) In [PDB 7UNU](https://www.rcsb.org/structure/7UNU), chain DB (label asym ID, entity 56) is PAO1 bL35, Q9I0A1. Chain Y is 23S rRNA. Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy to align the full sequences and compare modeled heavy atoms. The KT2440 sequence is the reviewed 64-residue Q88K25 record. Its UniProt sequence caution applies to the translation start in AAN68079.1.

KT2440 Q88K25 and PAO1 Q9I0A1 share 53 identities across 64 aligned positions (lengths 64 and 64).

In 7UNU the closest modeled heavy atoms of PAO1 bL35 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 46 bL35 positions within 5 Å, 38 are identical in KT2440.

## Native expression and ortholog fractionation

Weimer Table S1, row 849, identifies KT2440 bL35 as `rpmI	PP_2467	Q88K25	50S ribosomal protein L35	1.450208783	1.096935034	1.09381783` under the gene, locus, accession, protein name and three control columns. The authors report “For analysis of the total proteome, a shotgun approach was applied.” The control detections establish expression. [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Table S1 extract](Weimer-Table-S1.tsv). The extract retains the workbook’s LFQ(log2) control headers. The authors log2-transformed the data and normalized by mean subtraction before comparing conditions. The control values here are used only to identify detection. [Proteome analysis, PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/).

“Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Ishihama Table S2](Ishihama-Table-S2.tsv), row 938, identifies RL35_ECOLI under P07085 (secondary accession of [P0A7Q1](https://www.uniprot.org/uniprotkb/P0A7Q1/entry)). This fractionation supplies the compartment evidence for the ortholog inference.

Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Mapping provenance

The [PANTHER PTHR33343 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR33343) identifies the PA2742/Q9I0A1 leaf at PTN002119257 → PTN009366912 → PTN002119324 → PTN002119327 → PTN002433186. Its entry in the [PAINT v19 TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) reads

```text
PTHR33343:AN162	PTHR33343:SF1  GO:0003735;GO:0006412;GO:0015934;GO:0022625;  PC00202;	PTN002433186
```

In [IBD.gaf from the same release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf), PTN002119257 has IBD rows for GO:0003735 and GO:0015934 with UniProtKB:P0A7Q1 and SGD:S000005066. The path contains no direct IBD for GO:0022625. The cytosolic placement here rests on bacterial experiments.

[UniRule UR000031204](https://rest.uniprot.org/unirule/UR000031204.json) includes a condition set for non-fragment bacterial MF_00514 proteins. Its translation output reads

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```
