# MRPL11 localization and RNA binding

Run `python inventories.py human.mitocarta3.0.xls mmc2.xlsx > inventories.tsv` with xlrd and openpyxl. MitoCarta3.0 assigns MRPL11 to the matrix and lists a targeting signal. MitoCoP Table S1 assigns the group of Q9Y3B7 and its splice products to MRPL11. The output records the workbook hashes, sheet names and row numbers. [MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

Run `python matrix_location.py > matrix_location.tsv` to retrieve the asserted QuickGO part-of path from the mitochondrial large ribosomal subunit through the mitoribosome to the matrix. Both core functions use this location. Shared RNA measurements are documented with the [PTHR11661 family](../../../../interpro/panther/PTHR11661/RNA-evidence.md).
