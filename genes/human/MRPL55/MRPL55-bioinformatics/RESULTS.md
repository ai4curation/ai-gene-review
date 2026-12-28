# Human mL55 in mitochondrial large subunits

PDBe maps Q7Z7F7 to chain m in 3J9M, both native large-subunit intermediates, and the high-resolution particles. The preceding 3J7Y model lacks this accession. The 2014 and 2015 papers explicitly discuss the bL31/bL31m assignment. Their verified excerpts accompany the gene review.

In 7QI4, mL55 Arg42 contacts polymer nucleotide 29 of the structural tRNA-Val. The author nucleotide identifier varies between depositions. Author residue U1397 in the 12S RNA is polymer nucleotide 749. The coordinate analysis uses the deposited molecule names, SIFTS chain assignment and model-1 nonhydrogen atoms. Each contact line reports its closest atom pair, minimum distance and number of distinct residue pairs within 4 Å. The mL55 author residue numbers were checked against canonical human Q7Z7F7.

MitoCarta3.0 assigns MRPL55 to the matrix with matrix-directed APEX evidence. MitoCoP group 7619 is soluble on extraction. It contains multiple protein identifiers including both MRPL55 isoforms. Sheet B assigns the accession and gene to mitochondrial ribosomes. The 13 Reactome event paths inherit the compartment of the membrane-associated 39S particle. The QuickGO part_of path from the large subunit through the mitoribosome entails the matrix location.

## Reproduction

Use the project Python environment and run each script from the repository root. The coordinate script uses NumPy, SciPy, Biopython and Requests. The inventory script uses xlrd and openpyxl. Supply the original [human MitoCarta3.0 workbook](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx).

```sh
d=genes/human/MRPL55/MRPL55-bioinformatics
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
OPENBLAS_NUM_THREADS=1 python "$d/structure.py" > "$d/structure.tsv"
python interpro/panther/PTHR34095/family.py > interpro/panther/PTHR34095/family.tsv
```

The family script uses the project's PANTHER 19.0 SQLite release cache. The protein-ordered overlap is measured over human residues 34–125. Site counts include every aligned family leaf and report the alignment column separately from human residue numbering.
