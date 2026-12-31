# MRPL1 evidence

## Human RNA-capture experiments

Both original Table S1 workbooks identify MRPL1 (RefSeq NP_064621). Castello et al. detected MRPL1 in the HeLa crosslinked sample and did not detect it in the control. Baltz et al. placed the HEK293 protein group containing Q9BYD6 in class I, with a mean log2 fold change of 4.07. Both experiments identified protein from an RNA-enriched pool. Neither workbook assigns a particular RNA sequence to MRPL1. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls) · [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

Run `python mrna_capture.py castello-table-s1.xls baltz-table-s1.xls > mrna_capture.tsv` with Python and xlrd. The script verifies the SHA-256 of each original workbook and locates MRPL1 by its symbol.

## Human uL1m coordinates

Run `python structures.py > structures.tsv` with Biopython, NumPy, SciPy and requests. The script reads the deposited mmCIF files for 7QI5, 7QI6 and 7A5K, selects model 1 polymer heavy atoms, and uses SIFTS to identify the Q9BYD6 chain. Each contact row reports the closest atom pair, its distance in Å and the number of distinct residue pairs within 4 Å. Author residue numbers precede polymer sequence positions in parentheses. Mitochondrial 16S nucleotide A2784 in 7QI5 is polymer nucleotide 1114. For the three named residue checks the final count is restricted to the selected atom pair.

Both classical and hybrid particles have three uL1m–exit-tRNA residue pairs within 4 Å. The tRNA at the central protuberance and the modeled mRNA lie outside this interface. In 7A5K chain FE also contacts uL1m. OXA1L lies 129.32 Å from uL1m in that particle. This distance measures separation from the insertase only. A least-squares fit using 1,558 matched 16S phosphate atoms yields a 1.112 Å RMSD and 12.89 Å movement of the Arg211 Cα between 7QI6 and 7QI5. Refitting the 1,510 phosphates with initial residuals below 2 Å gives 0.313 Å and 13.29 Å, respectively. [7QI5](https://www.rcsb.org/structure/7QI5) · [7QI6](https://www.rcsb.org/structure/7QI6) · [7A5K](https://www.rcsb.org/structure/7A5K)

## Family assignments and functional evidence

Run `python family.py > family.tsv` from the repository environment with the pinned PANTHER 19.0 database available. The output identifies each representative, enumerates descendants of the five relevant branches, and counts all aligned residues at the two human contact positions. Run `python plant_capture.py > plant_capture.tsv` to recover the two Arabidopsis loci from the original leaf RNA-interactome workbook. [Plant RNA capture, Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7226388/)

Run `python sources.py > sources.tsv` for the GO mapping lines, UniProt locus records and PDBe chain mappings. Run `python interactions.py > interactions.tsv` for the human IntAct records matching each annotated publication and partner, including the SPAG16 splice product. Run `python participants.py > participants.tsv` for one verified route from each of the 13 Reactome events to the MRPL1 reference entity. Every adjacent pair is checked against the participant or complex record.

Run `python inventories.py human.mitocarta3.0.xls mmc2.xlsx > inventories.tsv` with xlrd and openpyxl. The worksheet, row and source file hashes identify the original records. The MitoCarta row reports chromosome 4, matrix and matrix-directed APEX. MitoCoP reports protein group 10013 in the protein and gene inventories. [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)
