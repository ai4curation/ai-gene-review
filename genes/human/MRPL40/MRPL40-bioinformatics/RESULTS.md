# Direct RNA contacts of human MRPL40

PDBe maps Q9NQ50 to author chain 8 in four human mitoribosome deposits. The contact measurements distinguish mRNAs, small-subunit 12S rRNA, translating tRNAs and the structural tRNA occupying the mitochondrial large-subunit central protuberance.

| Structure | RNA | Closest protein and RNA atoms (author numbering) | Distance | Residue pairs within 4 Å |
| --- | --- | --- | ---: | ---: |
| 6ZSG | A-site tRNA | Lys69 NZ and Y5P17 OP1 | 3.22 Å | 3 |
| 6ZSG | P-site tRNA | Lys77 NZ and P5P52 OP1 | 2.57 Å | 9 |
| 3J7Y | Structural mt-tRNA(Val) | Ser78 OG and C1628 O4′ | 2.80 Å | 13 |
| 7QI4 | Structural mt-tRNA(Val) | Ser122 O and C28 O2′ | 2.92 Å | 15 |
| 7QI4 | 12S rRNA | Arg51 NH2 and C1561 OP2 | 2.92 Å | 2 |
| 6ZM5 | 12S rRNA | Arg51 NH2 and C1561 OP2 | 2.84 Å | 2 |
| 7QI4 | mRNA | Ser47 N and G7 OP2 | 2.99 Å | 4 |
| 6ZM5 | mRNA | Ser47 N and C19 OP2 | 2.63 Å | 4 |

The mRNA and 12S rRNA contacts involve different atoms of mL40. In 6ZM5 the nearest mL40 and OXA1L heavy atoms are 112.75 Å apart. The membrane-tethered particle therefore places mL40 in the translation machinery without demonstrating direct binding to OXA1L. [6ZSG](https://www.rcsb.org/structure/6ZSG) · [3J7Y](https://www.rcsb.org/structure/3J7Y) · [7QI4](https://www.rcsb.org/structure/7QI4) · [6ZM5](https://www.rcsb.org/structure/6ZM5)

## Reproduce the measurements

Run the following from the repository root in the project environment.

```bash
dir=genes/human/MRPL40/MRPL40-bioinformatics
python "$dir/structure.py" > /tmp/mrpl40-structure.tsv
diff -u "$dir/structure.tsv" /tmp/mrpl40-structure.tsv
python "$dir/chains.py" > /tmp/mrpl40-chains.tsv
diff -u "$dir/chains.tsv" /tmp/mrpl40-chains.tsv
```

The calculation uses wwPDB mmCIF model 1, polymer heavy atoms, and unlabelled or A alternate conformers. It reports the closest atom pair and counts the unique author residue pairs with a heavy-atom separation at most 4 Å. SHA-256 digests identify the mmCIF inputs. PDBe supplies polymer names, chains and UniProt mappings, and RCSB supplies the primary citation for each deposit.
