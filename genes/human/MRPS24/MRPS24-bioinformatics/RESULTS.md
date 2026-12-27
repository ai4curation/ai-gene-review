# Human uS3m and RNA

The two primary screening workbooks identify the MRPS24 locus. Castello Table S1, HeLa mRNA interactome row 53, records ENSG00000062582 in the crosslinked sample and reports no identification in the control. Baltz Table S1, row 565, gives a three-accession protein group. A4D1U9 now redirects to Q96EL2. UniSave version 27 assigns the deleted entry A6NI76 to the same human MRPS24 gene and Ensembl locus. This identifies the gene but does not assign a transcript to its protein. [Castello Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1) · [Baltz Table S1](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1) · [Archived A6NI76 record](https://rest.uniprot.org/unisave/A6NI76?format=txt&versions=27)

Four human structures resolve direct uS3m contacts with 12S rRNA. Minimum heavy-atom distances between uS3m and modeled mRNA are 4.70 Å in 7QI4, 15.22 Å in 6ZM5 and 4.42 Å in 8ANY. Each lies outside the 4 Å counting cutoff. In 3J9M the analysis found no modeled canonical mRNA nucleotide. These distances are specific to the deposited structures. [Contact counts and atom identities](structure.txt)

The 3J9M chain also contacts uS14m (43 distinct residue pairs within 4 Å) and mS39 (46 pairs). These protein contacts and the 12S interface document how uS3m fits into the head of the small subunit. [Atom pairs](structure.txt)

PANTHER 19.0 places 40 leaves from 30 species in SF1. Six are *Pristionchus pacificus* predictions. Two cover only 47 and 62 jointly aligned positions with human uS3m. In a third, A0A2A6BTV2, InterPro maps an acyltransferase-family signature to residues 16–96 and the uS3m signature to residues 89–259. These results leave the composition and ribosome incorporation of the predicted proteins open. [Leaf-by-leaf comparison](family.txt) · [InterPro signature coordinates](sources.tsv)

All eleven human Reactome events include the 28S subunit R-HSA-5368239 and its Q96EL2 component R-HSA-5368211. Each output row gives the path through the event participants. The source extract also records the bovine ISS donor rows, the mitochondrial IEA mapping lines, MitoCoP Table S1 group 9142 and the protein-to-PDB chain assignments. [Reactome participant paths](participants.tsv) · [Source records](sources.tsv)

## Reproduction

Run from the repository root with the project Python environment and its PANTHER 19.0 release cache available. Download the two linked publisher workbooks as `castello-mmc1.xls` and `baltz-mmc1.xls`. The workbook reader requires xlrd 2 or later. Source data for the remaining commands come from the URLs in their scripts and from the pinned family alignment. Source records from live endpoints can change. The workbook and structure outputs include input hashes.

```sh
b=genes/human/MRPS24/MRPS24-bioinformatics
python "$b/screen_tables.py" castello-mmc1.xls baltz-mmc1.xls > screen-tables.tsv
python "$b/structure.py" > structure.txt
python "$b/family.py" > family.txt
python "$b/sources.py" > sources.tsv
python "$b/participants.py" > participants.tsv
```

The structure calculation uses model 1, non-hydrogen atoms in the primary conformer, canonical RNA residues and author residue numbering. Distances are atom-to-atom minima. The 4 Å counts include each residue-pair identity once per model.

7QI4 and 8ANY independently give 2.48 Å (rounded to two decimal places) for the uS3m Lys165 NZ to 12S rRNA C1302 OP1 distance. The calculation reads each deposited model separately. Their distinct input hashes and atom identifiers are recorded in [structure.txt](structure.txt).

The human MitoCarta3.0 workbook assigns Q96EL2 to the matrix and lists matrix-directed APEX labeling among its evidence. To reproduce [the MRPS24 row](mitocarta.tsv), run `python genes/human/MRPS24/MRPS24-bioinformatics/mitocarta.py human.mitocarta3.0.xls` from the repository root using xlrd. [Human MitoCarta3.0 workbook](https://sites.broadinstitute.org/files/mitocarta/files/documents/human.mitocarta3.0.xls)
