# Evidence records for human MiD49

MitoCoP Table S1 identifies human Q96C03 in protein group 9044 and in the 1,134-gene mitochondrial inventory. The group has a literature-pool flag and an ambiguous submitochondrial category. The inventory supports the mitochondrial assignment. The outer-membrane evidence comes from the localization and DRP1-recruitment studies. [Table S1 records](inventories.tsv) · [MitoCoP paper](https://pubmed.ncbi.nlm.nih.gov/34800366/) · [MiD49 and MiD51 localization](https://pubmed.ncbi.nlm.nih.gov/21508961/)

The source records retain InterPro2GO lines for IPR045909, the UniProt SL-0172 mapping, the conditions of ARBA00087305 matched by Q96C03, and IntAct methods and partner accessions. In QuickGO, human MiD51, MSTO1 and PLD6 have experimental annotations to positive regulation of mitochondrial fusion. None of the four human fission receptors queried has the specific protein–mitochondrial outer membrane tethering term. The tethering assessment rests on the published human-protein reconstitution and the DRP1 coassembly structure. [Source records](records.tsv) · [QuickGO queries](comparators.tsv) · [Reconstitution](https://pubmed.ncbi.nlm.nih.gov/23530241/) · [Drp1 structure](https://pubmed.ncbi.nlm.nih.gov/29899447/)

## Reproduction

From the repository root, run the following with the original [MitoCoP Table S1 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx). The extraction reports the SHA-256 digest of the workbook, sheet names, row numbers and source field names.

```sh
d=genes/human/MIEF2/MIEF2-bioinformatics
python "$d/records.py"
python "$d/comparators.py"
python "$d/inventories.py" mmc2.xlsx > "$d/inventories.tsv"
```
