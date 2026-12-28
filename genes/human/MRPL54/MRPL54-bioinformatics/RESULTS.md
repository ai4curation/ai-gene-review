# Human mL54 and PTHR28595 evidence

## Stalk and RNA contacts

Run `python structures.py > structures.tsv` with requests, Biopython, NumPy and SciPy. The script reads wwPDB mmCIF coordinates, resolves mL54 by SIFTS and identifies the RNA by its deposited molecule record. The fungal 6YWS model has a single polyribonucleotide, recorded as RNA (2820-MER); the plant 9EVS record specifically identifies 26S rRNA. Coordinates use model 1, heavy atoms, and the primary alternate conformer. The output includes file hashes, author and polymer residue numbers, minimum heavy-atom distances and distinct residue pairs within 4 Å. All modeled human mL54 residue identities are checked against UniProt. Nonhuman contact numbers describe the deposited polymer and its author numbering.

PDB 7QI4 contains 72 mL54–uL11m and 25 mL54–16S rRNA residue pairs at that cutoff. Human mL54 positions 72–90 contribute 26 pairs to the protein interface. Both assembly intermediates, 5OOL and 5OOM, model only mL54 residues 114–136, and each has one modeled contact pair with uL11m. Interface formation cannot be timed from a missing loop. Human 6ZM5 has 61 mL54–uL11m pairs and 20 mL54–16S rRNA pairs. Fungal and cauliflower particles have 33 and 16 RNA-contact pairs, respectively. [Human reference](https://www.rcsb.org/structure/7QI4) · [Neurospora](https://www.rcsb.org/structure/6YWS) · [Cauliflower](https://www.rcsb.org/structure/9EVS)

## Human cell evidence

Run `python mrna_capture.py mmc1.xls > mrna_capture.tsv` with xlrd and the original workbook. It checks the source SHA-256 hash before extracting the MRPL54 row from the identified-proteins worksheet. Table S1 classifies Q6P161 as class I with mean log2 fold change 2.982. It does not map an RNA fragment to this protein. [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)

Run `python inventories.py human.mitocarta3.0.xls mmc2.xlsx > inventories.tsv` with xlrd and openpyxl. Human MitoCarta3.0 row 457 assigns MRPL54 to the matrix and lists matrix-directed APEX. Both MitoCoP sheets identify protein group 7178. [Human MitoCarta3.0](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls) · [MitoCoP Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

## Classification and database records

Run `python family.py > family.tsv` in the repository environment with the pinned PANTHER 19.0 database. The report identifies the root and two child clades, lists each leaf and counts amino acids at the four human interface positions. The member-line residue columns correspond to canonical human positions 58, 77, 78 and 122.

Run `python sources.py > sources.tsv` for the external2go mapping line, UniProt locus records and SIFTS chain mappings. Run `python matrix_location.py > matrix_location.tsv` for the QuickGO part-of path from GO:0005762 through GO:0005761 to GO:0005759. Run `python interactions.py > interactions.tsv` for human binary records for Q6P161 and Q9Y3B7. Run `python participants.py > participants.tsv` for one verified participant path per Reactome event. Every path reaches MRPL54 through its 39S particle.
