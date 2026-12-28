# MARS2 annotation sources

MitoCoP Table S1 identifies human Q96GW9 in group 9228 and lists it in the final mitochondrial inventory. The MitoCarta3.0 human workbook lists Q96GW9 as a matrix protein and includes matrix-directed APEX evidence. The individual Reactome matrix catalyst in reaction R-HSA-380157 maps to Q96GW9. R-HSA-379726 contains that reaction.

The mapping table retains the current lines from InterPro2GO, Rhea2GO, EC2GO and the UniProt subcellular vocabulary. Two InterPro2GO lines still reference GO:0006431; the included QuickGO obsoletion comment explains its retirement. The ARBA row lists the matching FunFam and taxon conditions. Those conditions identify the source of the location assignment, while the proteome workbooks independently test the location.

From this directory, regenerate the tables with Python and the packages `requests`, `xlrd` and `openpyxl`. The workbook extractors report their SHA-256 digests.

```bash
python sources.py > sources.tsv
python mitocarta.py human.mitocarta3.0.xls > mitocarta.tsv
python mitocop.py mmc2.xlsx > mitocop.tsv
```

The second command uses the [human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls). The third uses the [MitoCoP Table S1 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).
