# PTHR21037 membership and human mitochondrial protein inventories

The PANTHER 19.0 tree has 32 uL14m leaves in SF3 and 22 DUF5522-like leaves in SF2. The human and sea-anemone pairs carry distinct Pfam signatures. The published species classifications independently place their two proteins in the corresponding subfamilies. Of the 32 SF3 alignment sequences, all retain the residue corresponding to human MRPL14 Tyr61 and 31 retain Arg118. The current UniProt domain query covers the accessions in the pinned tree and marks missing records explicitly. [PANTHER 19.0 classifications](https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/)

MitoCarta3.0 assigns human MRPL14 to the matrix. MitoCoP Table S1 identifies Q6P1L8 in group 7187 and calls its membrane association peripheral. For C1orf53, group 6964 includes Q5VUE5 and H7C0U6, carries immunoblot validation and has zero valid carbonate or sonication ratios. The gene worksheet assigns C1orf53 to the unknown function category. The extract records the sheet, row, columns and input workbook hashes. [MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

Run from the repository root with the project Python environment, a local PANTHER 19.0 release database and the two original workbooks. Reading the legacy XLS workbook requires xlrd.

```sh
d=interpro/panther/PTHR21037
python "$d/family.py" > "$d/family.tsv"
python "$d/classification.py" > "$d/classification.tsv"
python "$d/sources.py" > "$d/sources.tsv"
python "$d/inventories.py" /path/to/human.mitocarta3.0.xls /path/to/mmc2.xlsx > "$d/inventories.tsv"
```

The source table records Pfam and InterPro assignments, the original InterPro2GO and UniProt location mapping lines, and the ARBA input condition set matched by MRPL14. The structural and RNA capture analyses are in the human gene folder. [MRPL14 evidence](../../../genes/human/MRPL14/MRPL14-bioinformatics/RESULTS.md)

The HPA export for C1orf53 preserves gene-level IF reliability and the individual HPA065352 cell-line observations. Reproduce it from the repository root with the same XML reader used for MRPL14.

```sh
python genes/human/MRPL14/MRPL14-bioinformatics/localization.py ENSG00000203724 > genes/human/C1orf53/C1orf53-bioinformatics/C1orf53-HPA.tsv
```
