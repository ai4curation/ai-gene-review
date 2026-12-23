# Identification of 15a-3 in isolated Aedes eggshells

Marinotti et al. identified Q16G12 (AAEL014561-PA, vitelline membrane protein 15a-3) in gel slices A, B, C and D from isolated eggshells. The accession identifies 15a-3 separately from the other vitelline membrane proteins listed in the same preparation. The starting material establishes the eggshell location. The authors assign 15a-3 to the vitelline membrane family in the Results section. [Primary paper and Additional file 1](https://doi.org/10.1186/1471-213X-14-15)

| Excel row | Gel slice | Accession |
| ---: | --- | --- |
| 7 | A | Q16G12 |
| 14 | B | Q16G12 |
| 21 | C | Q16G12 |
| 30 | D | Q16G12 |

`eggshell_rows.py` reads worksheet “Sheet1 - Table 1” from the published workbook `1471-213X-14-15-S1.xls` (SHA-256 `6aec432f8d96869907b21b59f05561d5b3a4943916fc92dfb4d036d69c41d828`). It selects the exact accession in column B and takes the slice letter from the preceding section heading. Excel row numbers start at one. With the dependency in `pyproject.toml` available, the following command reproduces the extract.

```sh
python eggshell_rows.py 1471-213X-14-15-S1.xls > eggshell_rows.tsv
```
