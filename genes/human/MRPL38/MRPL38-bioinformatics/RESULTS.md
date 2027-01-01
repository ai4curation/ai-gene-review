# Human mL38 localization and interaction records

MitoCarta3.0 assigns MRPL38 to the matrix using matrix-directed APEX labeling, among other evidence. MitoCoP group 9113 contains Q96DV4 and Q96DV4-2. The group was detected experimentally and classified as peripheral, with four valid ratios for each extraction method. The measurements do not distinguish the two protein products. [Workbook entries](inventories.tsv)

All 13 Reactome paths connect an annotated event through the 39S particle to the MRPL38 physical entity R-HSA-5368202. QuickGO places that particle within the mitochondrial ribosome, itself part of the matrix. [Participant paths](participants.tsv) · [GO relationships](matrix_location.tsv)

IntAct reports 59 positive experiment records matching the human MRPL38 accession, a partner accession and an annotated publication. These records retain the original interaction identifiers, taxon assignments, methods and complex-expansion flags. [Interaction records](interactions.tsv)

## Reproduction

Run from the repository root, using the original workbooks and the Python packages Requests, xlrd and openpyxl. [MitoCarta3.0 human workbook](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=genes/human/MRPL38/MRPL38-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
python interpro/panther/PTHR11362/interactions.py MRPL38 > "$d/interactions.tsv"
```

The human 39S and intact 55S models each resolve 28 mL38–16S rRNA residue pairs at 4 Å or closer. Six pairs meet that cutoff for structural tRNA-Val in 3J7Y and seven in 3J9M. The phosphate nearest Arg27 belongs to 16S rRNA A2073 (polymer position 403). The one nearest Arg59 belongs to tRNA-Val C1624 (polymer position 24). Model 1 uses author chain 6 for mL38, A for 16S rRNA and B for tRNA-Val. The script checks the protein sequence and reads partner names from PDBe. Each deposited mmCIF hash appears in the output. [Structure measurements](structure.tsv)

```sh
d=genes/human/MRPL38/MRPL38-bioinformatics
python "$d/structure.py" > "$d/structure.tsv"
python "$d/records.py" > "$d/records.tsv"
```
