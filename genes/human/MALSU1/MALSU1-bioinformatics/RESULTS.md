# Human MALSU1 contacts, PAINT scope and source records

## Coordinates

In PDB 5OOL model 1, MALSU1 Arg119 NH2 is 2.46 Å from the uL14m Val145 backbone oxygen. MALSU1 Gln113 N is 2.44 Å from L0R8F8 Arg68 O. The closest modeled mt-ACP heavy atom is 13.92 Å away. These are distances between deposited coordinates. The authors describe the MALSU1 β-sheet as packing “perpendicularly against the terminal helix of uL14m”. [PMID:28892042](https://pubmed.ncbi.nlm.nih.gov/28892042/) · [Model](https://www.rcsb.org/structure/5OOL) · [Atom pairs](contacts.tsv)

Run the scripts from this directory with the project Python environment. The coordinate script downloads the mmCIF and prints its uncompressed SHA-256 digest to stderr. The model used here had digest `3e1d54a9bfc8b304494997d4f8c8d3479371a8b62ec0de143c69ac6889a1f631`.

```sh
python contacts.py > contacts.tsv
```

## Family alignment and loss boundaries

In the PANTHER 19.0 alignment the canonical human His178 maps to column 151. Of 164 reference sequences, 158 have His, four have Asn and two have gaps. Losses at PTN000471562 and PTN004529980 exclude 83 leaves from the two mitochondrial root gains. The mitochondrial location gain at PTN000471517 reaches the same 81 leaves after the plastid loss. [Alignment and tree counts](family.txt) · [PAINT assertions](../../../../interpro/panther/PTHR21043/PTHR21043-paint.tsv)

Supply the path to the PANTHER 19.0 release database built by the project's PANTHER importer.

```sh
python family.py /path/to/panther19.db > family.txt
```

## Source records

The subcellular mapping is the verbatim external2go line for UniProtKB SL-0170. The records table extracts the MitoCoP accession, Human Protein Atlas location and reliability fields, Reactome participant paths, and QuickGO experimental donor rows. The IntAct table selects the MALSU1 partner and publication pairs present in the gene's GOA input, including isoforms and distinct assay records. Live database results can change over time. [Location mapping](subcell2go.txt) · [Source records](records.tsv) · [IntAct assays](intact.tsv)

```sh
python records.py subcell > subcell2go.txt
python records.py records > records.tsv
python records.py intact > intact.tsv
```

## Arabidopsis and Brassica proteins

Zybailov et al. Table S1, worksheet `suppltable1`, row 558 identifies “AT3G12930.1” as “Iojap-related” and places it in “plastid stroma”. To reproduce this row, run `python chloroplast.py > chloroplast.tsv` with xlrd 2.0.2 available. [PMID:18431481, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC2291561.1/pone.0001994.s002.xls) · [Extracted row](chloroplast.tsv)

The same lookup places Arabidopsis Q9CAF9 at PTN000471561 in SF0, within the 81 retained leaves under PTN000471517 and outside the plastid branch. The PANTHER tree analysis enumerates every SF3 leaf and checks that each descends from PTN004529980. The three reference proteins are BRACM M4F0X1 and BRANA A0A078GE21 and A0A078J6J1. Their plastid assignment is inferred from descent. [Tree results](family.txt)
