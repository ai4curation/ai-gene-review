# Human L2HGDH localization and annotation sources

MitoCoP identifies Q9H9P8 in protein group 10478 and lists it in the final human mitochondrial inventory. The group contains several accessions and does not distinguish separate isoform functions. [MitoCoP Table S1 rows](mitocop.tsv)

The human MitoCarta3.0 inventory assigns L2HGDH to the mitochondrial inner membrane. Matrix-directed APEX is among its evidence channels. A membrane-associated enzyme exposed to matrix can satisfy both observations. These data do not distinguish peripheral attachment from membrane integration. [MitoCarta3.0 row 270](mitocarta.tsv)

Human Protein Atlas antibodies HPA065409 and HPA069708 both stain mitochondria in MCF-7 and U2OS cells. The gene-level ICC/IF grade is Enhanced. In Reactome, R-HSA-880050 has a single-protein Q9H9P8 catalyst at the inner membrane and matrix L-2HG and 2-oxoglutarate participants. The extraction also records the separate Rhea and EC mappings, the UniProt organelle vocabulary mapping, the Ensembl mouse identity and the family-based inputs matched by the ARBA rule. [Source records](sources.tsv)

## Reproduction

Run these commands from this directory with Python, requests, xlrd and openpyxl available.

```bash
python sources.py > sources.tsv
python mitocarta.py human.mitocarta3.0.xls > mitocarta.tsv
python mitocop.py mmc2.xlsx > mitocop.tsv
```

Download the original workbooks for the last two commands. Each extractor reports the SHA-256 digest of its input. [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1 workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
