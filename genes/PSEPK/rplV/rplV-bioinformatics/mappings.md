# Sources of the six imported uL22 annotations

InterPro2GO lines for the signatures on Q88QN0 follow. [Repository mapping](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR001063 Large ribosomal subunit protein uL22 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001063 Large ribosomal subunit protein uL22 > GO:translation ; GO:0006412
InterPro:IPR001063 Large ribosomal subunit protein uL22 > GO:ribosome ; GO:0005840
InterPro:IPR005727 Large ribosomal subunit protein uL22, bacterial/chloroplast-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005727 Large ribosomal subunit protein uL22, bacterial/chloroplast-type > GO:translation ; GO:0006412
InterPro:IPR005727 Large ribosomal subunit protein uL22, bacterial/chloroplast-type > GO:large ribosomal subunit ; GO:0015934
InterPro:IPR018260 Large ribosomal subunit protein uL22, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR018260 Large ribosomal subunit protein uL22, conserved site > GO:translation ; GO:0006412
InterPro:IPR018260 Large ribosomal subunit protein uL22, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR036394 Ribosomal protein uL22 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036394 Ribosomal protein uL22 superfamily > GO:translation ; GO:0006412
InterPro:IPR036394 Ribosomal protein uL22 superfamily > GO:ribosome ; GO:0005840
InterPro:IPR047867 Large ribosomal subunit protein uL22, bacterial/organelle-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR047867 Large ribosomal subunit protein uL22, bacterial/organelle-type > GO:translation ; GO:0006412
InterPro:IPR047867 Large ribosomal subunit protein uL22, bacterial/organelle-type > GO:large ribosomal subunit ; GO:0015934
```

The nonfragment bacterial condition of UniRule UR000040414 v30 matches KT2440 MF_01331_B. The rule names the 50S subunit and emits GO:0019843 and GO:0006412. [Rule](../../../../rules/unirule/UR000040414/UR000040414.json)

PANTHER 20 places PAO1 rplV, PA4258 (Q9HWE0), at PTN002298348 under PTN000337444 and its bacterial descendant PTN000337498. The August 2026 PAINT 19 TreeGrafter record is shown first, followed by the ancestral IBD rows retained in the repository. The structural IBD has a yeast seed. The PAO1 structure independently supports transfer to the bacterial protein. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR13501) · [Graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD table](../../../../interpro/panther/PTHR13501/PTHR13501-paint.tsv)

```text
PTHR13501:AN381	PTHR13501:SF8  GO:0003735;GO:0006412;GO:0015934;GO:0022625;  PC00202;	PTN002298348
family	node	go_id	aspect	evidence	negated	seeds	taxon	date
PTHR13501	PTN000337444	GO:0015934	C	IBD	false	SGD:S000005121|UniProtKB:P61175|UniProtKB:Q57Y86|UniProtKB:Q9NWU5	taxon:	20230110
PTHR13501	PTN000337444	GO:0003735	F	IBD	false	SGD:S000005121	taxon:	20170228
PTHR13501	PTN000337444	GO:0006412	P	IBD	false	UniProtKB:P61175	taxon:	20230221
PTHR13501	PTN000337498	GO:0022625	C	IBD	false	UniProtKB:P61175	taxon:2	20170228
```
