# 15a-1 in the Aedes aegypti eggshell proteome

Marinotti et al. identified Q16KE2 (AAEL013027-PA, vitelline membrane protein 15a-1) in gel slices A, B, C and D from isolated eggshells. Additional file 1 records these identifications in Excel rows 6, 13, 20 and 29. The authors group 15a-1 with the known proteins of the inner vitelline membrane in the Results section. The dissection and mass spectrometry resolve the whole eggshell. The layer assignment also draws on the identity of the protein family. [Primary paper, Results and Additional file 1](https://doi.org/10.1186/1471-213X-14-15)

The adjacent `eggshell_rows.tsv` gives the original row number, gel slice, accession and reported protein description. To reproduce it, read worksheet “Sheet1 - Table 1” of the published `1471-213X-14-15-S1.xls`, select the exact accession Q16KE2 in column B and read the preceding slice heading in column A. The script checks the workbook SHA-256 and performs this selection with xlrd 2.0.2.

```sh
python eggshell_rows.py 1471-213X-14-15-S1.xls > eggshell_rows.tsv
```
