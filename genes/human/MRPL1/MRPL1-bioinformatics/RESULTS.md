# MRPL1 evidence

## Human RNA-capture experiments

Both original Table S1 workbooks identify MRPL1 (RefSeq NP_064621). Castello et al. detected MRPL1 in the HeLa crosslinked sample and did not detect it in the control. Baltz et al. placed the HEK293 protein group containing Q9BYD6 in class I, with a mean log2 fold change of 4.07. Both experiments identified protein from an RNA-enriched pool. Neither workbook assigns a particular RNA sequence to MRPL1. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls) · [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

Run `python mrna_capture.py castello-table-s1.xls baltz-table-s1.xls > mrna_capture.tsv` with Python and xlrd. The script verifies the SHA-256 of each original workbook and locates MRPL1 by its symbol.
