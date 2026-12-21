# MRPS21 structure, family and source records

In the deposited human structures, bS21m contacts mitochondrial 12S rRNA through 38 residue pairs in 3J9M and 44 in 7QI4 at a 4 Å heavy-atom cutoff. In 3J9M Lys47 NZ is 2.75 Å from C1589 OP2, and Arg52 NH2 is 2.84 Å from C1591 OP1. Both human particles have Arg50 relative to the canonical P82921 Cys50. PDBe assigns 7QI4 chain AQ to an orangutan database sequence but identifies its sample as human. [Human structure](https://pubmed.ncbi.nlm.nih.gov/25838379/) · [7QI4](https://www.rcsb.org/structure/7QI4) · [Calculated contacts](structure.txt) · [Chain assignments](mappings.tsv)

Spinach P82024 in 5MMM makes 24 residue pairs with plastid 16S rRNA at the same cutoff. Of the 165 PANTHER 19.0 reference sequences, 66 retain the aligned Lys47. At Arg52, 78 have arginine and 68 have lysine. These observations support a conserved rRNA interface while leaving the importance of each individual contact open. [Spinach structure](https://pubmed.ncbi.nlm.nih.gov/28007896/) · [Alignment columns and subfamilies](family.txt)

The HEK293 oligo(dT)-capture workbook lists MRPS21 in row 490 of “identified proteins.” The MitoCoP workbook independently assigns P82921 to protein group 5474. [Original HEK293 supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) · [MitoCoP supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx) · [Extracted rows](tables.tsv)

Run the commands from the repository root with the project runtime, Biopython, SciPy, openpyxl and xlrd. The family step uses the pinned PANTHER 19.0 SQLite database. The structure script selects model 1, polymer heavy atoms and the primary alternate conformer. Counts refer to distinct residue pairs. The structure output includes hashes of the uncompressed mmCIF files.

```sh
b=genes/human/MRPS21/MRPS21-bioinformatics
python "$b/structure.py" > "$b/structure.txt"
python "$b/family.py" > "$b/family.txt"
python "$b/records.py" tables > "$b/tables.tsv"
python "$b/records.py" mappings > "$b/mappings.tsv"
python "$b/records.py" participants > "$b/participants.tsv"
```

If the publisher requires a browser to download the HEK293 workbook, pass the downloaded file to `records.py tables --baltz PATH`. The Table S1 workbook used here has SHA-256 `9a41f6a82fb688fa3bd3437030c9ea6be460e2eafb85b532babb331fe577553e`. The participant lookup follows each annotated human Reactome reaction to its 28S complex and then to the P82921 reference entity.
