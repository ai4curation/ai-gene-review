# LARS2 reaction mappings and compartment evidence

The MitoCoP workbook identifies Q15031 in human protein group 6215, including row 468 of the final mitochondrial inventory. The human MitoCarta3.0 workbook lists LARS2 in the matrix in row 72 and records matrix-directed APEX evidence. Reactome assigns Q15031 to the matrix leucyl-tRNA charging reaction within R-HSA-379726. The InterPro signatures for CP1 still map to a post-transfer deacylase activity, and GO links this activity to aminoacyl-tRNA metabolism involved in translational fidelity. The primary human CP1 assays are assessed in the gene review.

Run these commands in this directory with Requests, xlrd and openpyxl. Each workbook extractor prints the digest of its unmodified input.

```sh
python records.py > records.tsv
python mitocarta.py human.mitocarta3.0.xls > mitocarta.tsv
python mitocop.py mmc2.xlsx > mitocop.tsv
```

The workbook inputs are the [human MitoCarta3.0 supplement](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).
