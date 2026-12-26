# Human mL50 localization

MitoCarta row 516 assigns accession Q8N5N7 to the matrix with matrix-directed APEX evidence. MitoCoP protein group 8174 identifies the same accession and marks the extraction category ambiguous, with four valid carbonate and four valid sonication ratios. The accepted mitochondrial large-subunit assignments entail the matrix location through the mitochondrial ribosome. [Workbook rows](inventories.tsv) · [QuickGO path](matrix_location.tsv)

From the repository root, run the extracts with requests, xlrd and openpyxl. The output includes SHA-256 hashes of both input workbooks. [Human MitoCarta workbook, PMID:33174596](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1, PMID:34800366](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=genes/human/MRPL50/MRPL50-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
