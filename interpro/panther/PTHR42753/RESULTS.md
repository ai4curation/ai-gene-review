# Two functions within PTHR42753

PANTHER 19.0 separates mL39 (33 SF9 sequences) from two ProRS clades. SF2 has 57 sequences, including bacterial ProS and yeast AIM10. SF10 has 29 sequences, including human PARS2 and its Drosophila ortholog. The bilaterian loss node for both charging terms contains all 33 SF9 sequences. Human mL39 Lys64 aligns at column 94. E. coli ProS Cys443 aligns at column 293. The two sites are indexed against their own protein sequences. Neither site alone establishes or excludes enzymatic activity.

## Reproduce the family and mapping tables

Run from the repository root with the project Python environment. The family analysis reads the pinned PANTHER 19.0 SQLite release. The cytosol script requires xlrd and reports the downloaded worksheet hash, with the accession-specific result from Ishihama et al., Table S2. The mappings script retrieves GO external2go tables, ARBA input conditions, UniProt citation assignments and the current GO obsoletion comment.

```sh
f=interpro/panther/PTHR42753
python "$f/family.py" > "$f/family.tsv"
python "$f/mappings.py" > "$f/mappings.tsv"
python "$f/cytosol.py" > "$f/cytosol.tsv"
```

## Human structural and proteomic evidence

3J7Y, 7QI4 and 6ZM5 place human mL39 Lys64 at the mL45 interface. The rRNA and protein partners are selected by deposited molecule name and the mL39 chain by SIFTS accession. Distances use model-1 heavy atoms with primary or absent alternative labels. The minimum distances to 16S rRNA exceed 4 Å in all three models. The HeLa capture and atomic coordinates answer different questions about RNA association.

The MitoCoP protein groups 11046 and 7482 identify mL39 and PARS2, respectively. Both classify as peripheral by extraction. MitoCarta reports the matrix for both. The human protein inventory evidence and the assembled mL39–mL45 interface distinguish a ribosome component from the membrane attachment of the full particle.

Supply the [human MitoCarta3.0 workbook](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.xls) and [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx). The inventory script requires xlrd and openpyxl. The structure script uses the project NumPy, SciPy, Biopython and Requests packages.

```sh
d=genes/human/MRPL39/MRPL39-bioinformatics
p=genes/human/PARS2/PARS2-bioinformatics
python "$f/inventories.py" Q9NYK5 human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
python "$f/inventories.py" Q7L3T8 human.mitocarta3.0.xls mmc2.xlsx > "$p/inventories.tsv"
OPENBLAS_NUM_THREADS=1 python "$d/structure.py" > "$d/structure.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/rbpbase.py" > "$d/rbpbase.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
```
