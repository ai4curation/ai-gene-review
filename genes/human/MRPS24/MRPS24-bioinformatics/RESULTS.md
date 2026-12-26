# Human uS3m and RNA

The two primary screening workbooks identify the MRPS24 locus. Castello Table S1, HeLa mRNA interactome row 53, records ENSG00000062582 in the crosslinked sample and reports no identification in the control. Baltz Table S1, row 565, gives a three-accession protein group. A4D1U9 now redirects to Q96EL2. UniSave version 27 assigns the deleted entry A6NI76 to the same human MRPS24 gene and Ensembl locus. This identifies the gene but does not assign a transcript to its protein. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1) · [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) · [Archived A6NI76 record](https://rest.uniprot.org/unisave/A6NI76?format=txt&versions=27)

Four human structures resolve direct uS3m contacts with 12S rRNA. Minimum heavy-atom distances between uS3m and modeled mRNA are 4.70 Å in 7QI4, 15.22 Å in 6ZM5 and 4.42 Å in 8ANY. Each lies outside the 4 Å counting cutoff. In 3J9M the analysis found no modeled canonical mRNA nucleotide. These distances are specific to the deposited structures. [Contact counts and atom identities](structure.txt)

Run from this directory, supplying the downloaded workbooks in the order shown. The table reader uses xlrd 2.0 or later. The structure calculation uses Biopython, SciPy, NumPy and requests. It selects model 1 heavy atoms in the primary conformer and uses canonical RNA residues and author residue numbering.

```sh
python screen_tables.py castello-mmc1.xls baltz-mmc1.xls > screen-tables.tsv
python structure.py > structure.txt
```
