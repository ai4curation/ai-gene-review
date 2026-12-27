# KT2440 uS2 and the PAO1 30S subunit

KT2440 Q88MI0 and PAO1 O82850 share 212 identities across 245 aligned positions (lengths 245 and 246).

In 7UNU the closest modeled heavy atoms of PAO1 uS2 and 16S Ribosomal RNA (chain A) are 2.3 Å apart. Of 26 uS2 positions within 5 Å, 26 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script checks label chain B against PAO1 O82850, aligns it to KT2440 Q88MI0, and measures its heavy-atom distances to 16S RNA (chain A). [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

## Fraction and whole-cell measurements

Sheet1, row 44: RS2_ECOLI | P02351 | 30S ribosomal protein S2

P02351 is a secondary accession of E. coli K-12 uS2 (P0A7V0). Run `uv run cytosol_table.py` to verify the MC4100 fraction entry. [Ishihama et al., Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls)

Weimer-Table-S1.tsv contains the identifiers and three whole-cell control measurements for Q88MI0 from row 114 of worksheet Add. File_2_Tab1. [Weimer et al., Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx)

## Mapping provenance

PTN000283441 → PTN000283499 → PTN000283510 → PTN000283513 → PTN002288521 [PTHR12534 tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12534)

The August release contains the following graft. The July GOA snapshot also attributes translation to this node. The August graft lists only structural constituent and cytosolic small subunit. [PAINT export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR12534:AN289	PTHR12534:SF0  GO:0003735;GO:0022627;  PC00202;	PTN002288521
```

Translation output of [UR000035388](https://rest.uniprot.org/unirule/UR000035388)

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

QuickGO exact-term queries on 2026-12-27 used the indicated accessions and GO IDs. [Example query](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0A7V0&goId=GO%3A0000028&goUsage=exact)

```text
P0A7V0 GO:0000028: 1 exact annotations. IDA PMID:3297162
P0A7T3 GO:0000028: 1 exact annotations. IDA PMID:19343072
P0A7S9 GO:0000028: 0 exact annotations.
```
