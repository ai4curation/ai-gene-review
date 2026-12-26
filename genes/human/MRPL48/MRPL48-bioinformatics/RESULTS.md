# Species assignment and mitochondrial localization of mL48

The three peptides assigned to bovine mL48 in the OXA1L cross-linking experiment match Q2YDI5. The 131–143 peptide differs from human Q96GC5 at two positions. The other two peptide sequences are shared. PDBe independently maps human Q96GC5 to chain f in the isolated large subunit and intact mitoribosome. [PMID:20601428, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/#T1) · [Sequence and structure assignments](orthologs.tsv)

MitoCarta assigns Q96GC5 to the matrix. MitoCoP reports a group that includes multiple protein forms. The assignment of mL48 to the mitochondrial large subunit entails the matrix through the mitochondrial ribosome. [Inventory records](inventories.tsv) · [QuickGO relations](matrix_location.tsv)

Run from the repository root with requests, openpyxl and xlrd. Supply the [human MitoCarta workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL48/MRPL48-bioinformatics
python "$d/orthologs.py" > "$d/orthologs.tsv"
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
