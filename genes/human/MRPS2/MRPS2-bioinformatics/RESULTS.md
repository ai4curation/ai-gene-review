# Human uS2m in three mitochondrial small-subunit structures

| Human deposition | uS2m–12S rRNA residue pairs within 4 Å | Nearest Asn201/rRNA atom pair, author numbering | Nearest modeled mRNA atom to uS2m |
|---|---:|---|---:|
| 3J9M | 30 | Asn201 ND2 to A1294 OP1, 2.70 Å | No modeled mRNA |
| 7QI4 | 33 | Asn201 ND2 to A1294 OP1, 2.36 Å | 24.37 Å |
| 6ZM5 | 31 | Asn201 N to A1295 OP1, 2.87 Å | 28.97 Å |

PDBe identifies Q9Y399 as author chain AB and names the 12S rRNA in chain AA. RNA A1294 has polymer index 647 in 3J9M and 646 in 7QI4. The 6ZM5 A1295 has polymer index 647. Human Arg110, Asp114 and Arg138 all lie beyond 4 Å of 12S rRNA in the three modeled wild-type particles. The distance threshold counts unique residue pairs with one or more heavy-atom contacts in model 1, primary conformers. [Chain records](chains.tsv) · [Coordinates, molecule names and hashes](contacts.tsv)

MitoCarta3.0 assigns matrix to MRPS2 with matrix-targeted APEX among the reported inputs. MitoCoP identifies MRPS2 as group 11825. Reactome provides a matrix MRPS2 entry in a LONP1 substrate set and a separate inner-membrane-tagged entry in the 28S complex. [MitoCarta row](mitocarta.tsv) · [MitoCoP entries](mitocop.tsv) · [Reactome event paths](participants.tsv)

## Reproduction

Run in the repository environment. The workbook readers use xlrd and openpyxl. The coordinate script uses Biopython, SciPy, PDBe’s molecule and UniProt mappings, and RCSB’s deposited mmCIFs. It hashes decompressed coordinate files and accepts `--cif-dir` for previously downloaded lowercase PDBID.cif.gz files.

```sh
b=genes/human/MRPS2/MRPS2-bioinformatics
curl -fL 'https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls' -o mitocarta.xls
curl -fL 'https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx' -o mitocop-s1.xlsx
python "$b/mitocarta.py" mitocarta.xls > "$b/mitocarta.tsv"
python "$b/mitocop.py" mitocop-s1.xlsx > "$b/mitocop.tsv"
python "$b/chains.py" > "$b/chains.tsv"
python "$b/contacts.py" > "$b/contacts.tsv"
python "$b/participants.py" > "$b/participants.tsv"
python "$b/sources.py" > "$b/sources.tsv"
```

The source table records the original InterPro2GO and UniProt subcellular-location mappings, the ARBA conditions matched against the human sequence record, gene-level HPA reliability and cell-line results, and the independent protein identification references for the bovine comparison protein P82923. [Source records](sources.tsv)
