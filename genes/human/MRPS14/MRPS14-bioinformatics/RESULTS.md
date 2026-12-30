# Human uS14m in the mitochondrial small subunit

| Human structure | uS14m–12S rRNA residue pairs within 4 Å | Arg108 NE to A1228 OP2 | Nearest modeled mRNA atom to uS14m |
|---|---:|---:|---:|
| 3J9M | 75 | 3.31 Å | No mRNA entity |
| 7QI4 | 76 | 2.87 Å | 26.65 Å |
| 6ZM5 | 76 | 3.17 Å | 30.24 Å |

PDBe maps O60783 to author chain AK in all three depositions. The RNA molecule names identify 12S rRNA (chain AA) and, in the latter two structures, messenger RNA. The A1228 author number corresponds to polymer index 581 in 3J9M and 580 in 7QI4 and 6ZM5. The coordinate analysis uses model 1, primary conformers and heavy atoms. Each counted pair has at least one atom-to-atom distance at or below 4 Å. [Coordinates, molecule names and hashes](contacts.tsv) · [Accession assignments and paper identifiers](chains.tsv)

Baltz et al. Table S1 lists MRPS14 among proteins identified in the human HEK cell survey. Row 724 contains IPI00005050, NP_071383 and O60783. The RBPbase inventory registers a positive HEK293 capture in the corresponding study. [Primary study entry](baltz.tsv) · [RBPbase entries](rbpbase.tsv)

MitoCarta3.0 lists human MRPS14 in the matrix, with matrix-targeted APEX among its inputs. MitoCoP identifies group 3049 with majority accession O60783. The Reactome physical-entity hierarchy connects 11 events to an inner-membrane-labeled 28S complex and MRPS14 entity. [MitoCarta](mitocarta.tsv) · [MitoCoP](mitocop.tsv) · [Reactome paths](participants.tsv)

## Reproduction

From the repository root, download the four original workbooks to a working directory. The extracts include SHA-256 hashes of the workbooks. The remaining scripts retrieve public records from PDBe, RCSB, QuickGO, GO external2go, HPA, IntAct and Reactome. The workbook readers use openpyxl and xlrd; the coordinate analysis uses Biopython and SciPy.

```sh
b=genes/human/MRPS14/MRPS14-bioinformatics
curl -fL 'https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1' -o baltz-s1.xls
curl -fL 'https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx' -o rbpbase.xlsx
curl -fL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o mitocop-s1.xlsx
curl -fL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o mitocarta.xls
python "$b/baltz.py" baltz-s1.xls > "$b/baltz.tsv"
python "$b/rbpbase.py" rbpbase.xlsx > "$b/rbpbase.tsv"
python "$b/mitocop.py" mitocop-s1.xlsx > "$b/mitocop.tsv"
python "$b/mitocarta.py" mitocarta.xls > "$b/mitocarta.tsv"
python "$b/chains.py" > "$b/chains.tsv"
python "$b/contacts.py" > "$b/contacts.tsv"
python "$b/participants.py" > "$b/participants.tsv"
python "$b/sources.py" > "$b/sources.tsv"
python "$b/go_edges.py" > "$b/go_edges.tsv"
```

To reuse downloaded coordinate files, pass `--cif-dir` with a directory containing lowercase names such as `7qi4.cif.gz`. The script hashes decompressed mmCIF content and checks the target accession through PDBe.
