# Human MTPAP records

MitoCarta3.0 assigns Q9NVV4 to the matrix and lists APEX_matrix among its evidence. MitoCoP Table S1 identifies Q9NVV4 as the majority accession for protein group 10912. RBPbase records human MTPAP in the HeLa and HEK293 RNA-interactome capture studies. The workbook extracts report the source-file SHA-256, row or cell identifier, and the original values. [Matrix assignment](mitocarta.tsv) · [Protein group](mitocop.tsv) · [Capture studies](rbpbase.tsv)

The database extract records the UniProt subcellular-location and EC mappings, QuickGO cross-references, matched ARBA input conditions, HPA antibody observations, and the Reactome event catalyst and compartment. HPA’s ICC/IF reliability applies to the gene across the reported compartments. [Records](sources.tsv)

Run the following from this directory with Python, requests, openpyxl, and xlrd. The output reflects the source versions available when the tables were generated.

```sh
workbooks=$(mktemp -d)
curl -fsSL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o "$workbooks/mitocarta.xls"
curl -fsSL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o "$workbooks/mitocop.xlsx"
curl -fsSL 'https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx' -o "$workbooks/rbp.xlsx"
python mitocarta.py "$workbooks/mitocarta.xls" | diff -u mitocarta.tsv -
python mitocop.py "$workbooks/mitocop.xlsx" | diff -u mitocop.tsv -
python rbpbase.py "$workbooks/rbp.xlsx" | diff -u rbpbase.tsv -
python sources.py | diff -u sources.tsv -
```
