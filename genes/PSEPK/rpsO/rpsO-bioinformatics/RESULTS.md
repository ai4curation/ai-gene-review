# KT2440 uS15 at the ribosomal subunit interface

“70 S ribosomes were purified from P. aeruginosa PAO1 as previously reported44 with some modifications.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) “We report cryo-EM structures of the Pseudomonas aeruginosa 70S-IC bound to IF2, mRNA, and initiator fMet-tRNAifMet.” [PMID:35697706](https://pubmed.ncbi.nlm.nih.gov/35697706/) Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy on the [deposited coordinates](https://files.rcsb.org/download/7UNU.cif.gz). The script compares PAO1 chain O (Q9HV58) with KT2440 Q88DV9, counts positions within 5 Å of the indicated RNA chain using modeled heavy atoms, and aligns KT2440 with the included [E. coli K-12 donor sequence](P0ADZ4.fasta). Each alignment is global (BLOSUM62, gap open −10, extension −0.5). AAN70282.1 has an initiation-site caution in the target UniProt record, so the input is the reviewed 89-residue Q88DV9 sequence.

KT2440 Q88DV9 and PAO1 Q9HV58 share 80 identities across 89 aligned positions (lengths 89 and 89).

In 7UNU the closest modeled heavy atoms of PAO1 uS15 and 16S Ribosomal RNA (chain A) are 2.4 Å apart. Of 34 uS15 positions within 5 Å, 34 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uS15 and 23S Ribosomal RNA (chain Y) are 2.6 Å apart. Of 10 uS15 positions within 5 Å, 10 are identical in KT2440.

KT2440 Q88DV9 and E. coli P0ADZ4 share 63 identities across 89 aligned residue pairs (lengths 89 and 89).

## Native expression and donor fractionation

“This work delivers the first comprehensive systems biology insight into the electrogenic phenotype of P. putida KT2440 through carefully conducted transcriptomic, proteomic, and metabolomic analyses.” [PMID:39261865](https://pubmed.ncbi.nlm.nih.gov/39261865/) [Weimer Table S1](Weimer-Table-S1.tsv) identifies Q88DV9 in the three KT2440 whole-cell controls. “Using a combination of LC-MS/MS approaches with protein and peptide fractionation steps we identified 1103 proteins from the cytosolic fraction of the Escherichia coli strain MC4100.” [PMID:18304323](https://pubmed.ncbi.nlm.nih.gov/18304323/) [Ishihama Table S2](Ishihama-Table-S2.tsv) lists RS15_ECOLI under P02371 (secondary accession of [P0ADZ4](https://www.uniprot.org/uniprotkb/P0ADZ4/entry)). Run `python extract_tables.py Ishihama-S2.xls Weimer-S1.xlsx` with xlrd and openpyxl on the [Ishihama workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) and the [Weimer workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx).

## Mapping provenance and assembly comparators

The PTHR23321 path to the PAO1 rpsO leaf is PTN000594898 → PTN000594971 → PTN000594982 → PTN000594985 → PTN002359976. GO:0022627 was gained at the bacterial ancestor PTN000594971 with E. coli P0ADZ4 as the IBD source. [PANTHER tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR23321) · [PAINT 19.0 IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR23321:AN195	PTHR23321:SF26  GO:0003735;GO:0006412;GO:0022627;  PC00202;	PTN002359976
PANTHER	PTN000594971	PTN000594971		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P0ADZ4	C			protein	taxon:2	20170228	GO_Central
```

[UniRule UR000039448](https://rest.uniprot.org/unirule/UR000039448) emits translation in the main rule and rRNA binding in the bacterial condition.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

QuickGO exact-term queries on 2026-12-28 used each accession below with GO:0000028. [Query for the E. coli uS15 donor](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0ADZ4&goId=GO%3A0000028&goUsage=exact)

```text
P0ADZ4 GO:0000028 exact hits: 1 IDA PMID:3297162
P0A7T3 GO:0000028 exact hits: 1 IDA PMID:19343072
P0A7S9 GO:0000028 exact hits: 0
```
