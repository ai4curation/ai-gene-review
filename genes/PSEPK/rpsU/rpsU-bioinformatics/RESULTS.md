# RpsU sequence and proteomic evidence

KT2440 bS21 (P0A165) and E. coli K-12 bS21 (P68679) match at 57 of 71 positions over their complete, ungapped sequences.

Run `python compare_bs21.py` in this directory to compare the committed KT2440 UniProt sequence with entry version 178 of the K-12 protein. P02379, the accession in the cytosolic proteome, is a secondary accession of P68679. [Archived K-12 record](https://rest.uniprot.org/unisave/P68679?format=txt&versions=178)

The extract from Weimer et al. preserves columns A–D and G–I of rows 3 and 335 of worksheet `Add. File_2_Tab1`. The identifiers and three control log2 LFQ values are evidence for detection of RpsU in KT2440. Whole-cell abundances do not resolve protein localization or measure initiation. [Weimer et al., Additional file 3, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11389600.1/12934_2024_2509_MOESM3_ESM.xlsx) · [Extract](PMID_39261865-Table-S1.tsv)

The extract from Ishihama et al. preserves columns A–C of rows 1 and 366 of Sheet1 in Additional file 2, Table S2. It identifies RS21_ECOLI in the MC4100 cytosolic fraction. [Ishihama et al., Additional file 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [Extract](PMID_18304323-Table-S2.tsv)
