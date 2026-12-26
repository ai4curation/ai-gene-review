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

## Direct contacts and annotation sources

For structures 7QI4 and 6ZM5, the coordinate script identifies mL48 and mL40 from PDBe accession mappings. It checks each ordered residue against the canonical sequence and verifies the identity of each RNA molecule from the PDBe record. The table lists author and polymer numbering. Counts use unique protein-residue and RNA-nucleotide pairs within 4 Å. The minimum heavy-atom distance for mL48 to OXA1L in the bound structure is 104.40 Å between the modeled chains. It gives no distance to the membrane. [Coordinates and file hashes](structure.tsv)

The human mL48 chain contacts 16S rRNA and the built-in structural tRNA in both structures. In the same particles, mL40 makes direct contacts to the transiting A-site and P-site tRNAs. Tyr109 of mL48 lies within 2.5 Å of Glu132 of mL40 in both models. [Contact pairs](structure.tsv)

The Reactome program verifies each parent–child link from the annotated reaction to MRPL48. The mapping program verifies the ARBA condition sets against Q96GC5 domain assignments and the human taxonomic lineage. [Participant paths](participants.tsv) · [Rule conditions and mapping lines](rules.tsv)

Run from the repository root with requests, Biopython, NumPy and SciPy.

```sh
d=genes/human/MRPL48/MRPL48-bioinformatics
for name in participants rules structure; do
    python "$d/$name.py" > "$d/$name.tsv"
done
```
