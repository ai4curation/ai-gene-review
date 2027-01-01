# Human bS6m in the mitochondrial small subunit

Human bS6m contacts 12S rRNA through 28 distinct residue pairs within 4.0 Å in 3J9M, 27 in 7QI4 and 26 in 6ZM5. In the 7QI4 human structure the Lys121 side-chain nitrogen is 2.58 Å from a phosphate oxygen of 12S rRNA A1124 (author numbering). In 3J9M and 6ZM5 the backbone oxygen of Ile93 contacts the ribose of U1033. These contacts place bS6m at the small-subunit rRNA interface. Side-chain contributions to binding affinity have not been measured by this analysis.

The same bS6m chain contacts bS18m through 36, 37 and 30 residue pairs in 3J9M, 7QI4 and 6ZM5, respectively. The closest modeled mRNA atom is 26.53 Å away in 7QI4 and 27.62 Å away in 6ZM5. 3J9M contains no modeled mRNA entity.

The sulfur of bS6m Cys105 on chain AE lies 2.29 Å from FE1 of FES201 on chain AP in 7QI4 and 2.21 Å from the corresponding iron in 6ZM5. In each model, bS18m Cys65, Cys68 and Cys100 provide the other three cysteine ligands. The earlier 3J9M deposit has no modeled FES entity.

Run `python contacts.py` to retrieve the three deposited structures and reproduce `contacts.tsv`. The script identifies P82932 by PDBe’s UniProt mapping, reads partner names and author chain IDs from the deposit, and counts distinct residue pairs that have at least one heavy-atom pair within 4.0 Å in model 1. The output supplies the structure checksum, atom names, author residue numbers and deposited polymer positions.

## Mitochondrial proteome inventories

Run `python mitocarta.py human.mitocarta3.0.xls` and `python mitocop.py mmc2.xlsx` to reproduce the accession-level extracts and their input workbook checksums. In MitoCarta3.0, the human MitoCarta worksheet lists MRPS6 with a matrix assignment. MitoCoP Table S1 reports mitochondrial inventory membership. The tab-separated values after the row locator on sheet B come directly from the four consecutive worksheet cells for protein group, accession, gene and inclusion flag. [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
