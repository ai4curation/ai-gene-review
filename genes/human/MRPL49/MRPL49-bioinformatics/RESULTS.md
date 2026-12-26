# Human and bovine mL49 in the OXA1L experiment

Haque et al. used a recombinant human OXA1L tail with bovine ribosomal subunits. Two of the four mL49 peptides in Table 1 distinguish the human and bovine canonical sequences. The other two regions have identical sequences. The UniProt extract below compares the sequence intervals independently of the experiment. PDBe assigns the human accession Q13405 to chain g of 3J7Y and 3J9M. [PMID:20601428, Materials and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/#T1) · [UniProt and PDBe records](orthologs.tsv)

MitoCarta assigns Q13405 to the matrix at row 243, with matrix-directed APEX evidence. The MitoCoP group includes four protein identifiers and has an ambiguous extraction profile. Four accepted large-subunit assignments entail the matrix through the mitochondrial ribosome. [Workbook rows and hashes](inventories.tsv) · [QuickGO relationships](matrix_location.tsv)

Run the following commands from the repository root with requests, xlrd and openpyxl. They read the [MitoCarta human workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL49/MRPL49-bioinformatics
python "$d/orthologs.py" > "$d/orthologs.tsv"
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
