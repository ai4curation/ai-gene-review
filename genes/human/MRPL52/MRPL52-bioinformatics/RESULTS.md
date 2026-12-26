# MRPL52 subcompartment evidence

MitoCarta assigns Q86TS9 to the matrix and records matrix-directed APEX labeling. MitoCoP Table S1A group 7661 has five protein identifiers and is classified as peripheral; the gene summary lists Q86TS9. The group measurement cannot distinguish the canonical chain from the other members. [Inventory rows](inventories.tsv)

All 13 Reactome events with inner-membrane annotations contain Q86TS9 through a 39S complex with that compartment. The accepted large-subunit term entails the matrix through the mitochondrial ribosome. [Reaction-to-protein paths](participants.tsv) · [QuickGO relations](matrix_location.tsv)

Run these commands from the repository root with requests, openpyxl and xlrd. Supply the [human MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL52/MRPL52-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
