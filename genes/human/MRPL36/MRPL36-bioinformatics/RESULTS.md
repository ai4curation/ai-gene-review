# Zinc and RNA contacts in mitochondrial bL36m

The deposited human 7QI4 structure places three cysteine sulfurs (Cys76, Cys79 and Cys92) and His98 ND1 around the same zinc ion at distances of 2.03–2.32 Å. The assembly intermediate 5OOL and fungal 3J6B independently model the same coordination pattern. The shortest modeled metal distances in these two lower-resolution entries are 1.53 and 1.57 Å. Their geometry supports the site assignment without establishing precise bond lengths. Human Trp88 approaches 16S A2160 (author numbering, polymer A490) at 2.290 Å in 7QI4. Human Arg85 approaches 16S C3187 (polymer C1517) at 2.341 Å in 5OOL. In yeast the corresponding protein is Rtc6, on chain 0. Yeast Mrpl36, on chain V, is a different protein. [Coordinate measurements](structure.tsv)

The calculation selects the target chain by UniProt accession and identifies the RNA and zinc entities by their deposited PDBe molecule names. For model 1 it checks the target author numbering against the canonical sequence and uses nonhydrogen atoms with unambiguous or primary alternate conformations. The RNA measurement gives the closest heavy-atom pair for each protein and the specified human contact atom. The zinc measurements use the three cysteine sulfurs and the histidine nitrogen, checking that all four approach the same ion.

MitoCarta places human MRPL36 in the matrix. MitoCoP includes the protein from prior literature. Its experimental-identification and extraction-ratio fields are empty. The matrix follows from the accepted large-subunit membership through the two QuickGO part_of edges. All 13 Reactome events connect MRPL36 to a membrane-associated 39S particle. [Inventories](inventories.tsv) · [Ontology relationships](matrix_location.tsv) · [Reactome event paths](participants.tsv)

## Reproduction

Use the project Python environment, the PANTHER 19.0 SQLite release cache, and the two published workbooks. [MitoCarta3.0](https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

```sh
d=genes/human/MRPL36/MRPL36-bioinformatics
python "$d/records.py" > "$d/records.tsv"
python "$d/interactions.py" > "$d/interactions.tsv"
python "$d/participants.py" > "$d/participants.tsv"
python "$d/matrix_location.py" > "$d/matrix_location.tsv"
python "$d/inventories.py" human.mitocarta3.0.xls mmc2.xlsx > "$d/inventories.tsv"
OPENBLAS_NUM_THREADS=1 python "$d/structure.py" > "$d/structure.tsv"
python interpro/panther/PTHR46909/family.py > interpro/panther/PTHR46909/family.tsv
```
