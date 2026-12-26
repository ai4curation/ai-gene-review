# Human bL27m in the mitochondrial matrix

MitoCarta 3.0 lists Q9P0M9 (MRPL27) in the matrix, with matrix-directed APEX among its evidence. MitoCoP Table S1 identifies the same accession in protein group 11142. It reports a peripheral extraction profile, with four valid carbonate ratios and four valid sonication ratios. These measurements describe extraction of the protein group from mitochondrial membranes. They do not resolve its contact with a particular membrane. The extraction uses the accession because other proteins in the workbook have overlapping gene aliases. [MitoCarta workbook, PMID:33174596](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1, PMID:34800366](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

QuickGO places the mitochondrial large ribosomal subunit (GO:0005762) within the mitochondrial ribosome (GO:0005761), which is part of the mitochondrial matrix (GO:0005759). The output below records both edges. [QuickGO part-of path](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0005762/paths/GO:0005759?relations=part_of)

Run from the repository root with Python, requests, xlrd and openpyxl. The workbook output includes both input hashes and the matched worksheet rows.

```sh
d=genes/human/MRPL27/MRPL27-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
