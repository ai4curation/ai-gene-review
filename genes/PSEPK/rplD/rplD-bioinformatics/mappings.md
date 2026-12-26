# Annotation sources for KT2440 uL4

InterPro2GO maps two signatures identifying the large-subunit uL4 family and domain. [Repository InterPro2GO mapping](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR002136 Large ribosomal subunit protein uL4 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002136 Large ribosomal subunit protein uL4 > GO:translation ; GO:0006412
InterPro:IPR002136 Large ribosomal subunit protein uL4 > GO:ribosome ; GO:0005840
InterPro:IPR023574 Large ribosomal subunit protein uL4 domain superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR023574 Large ribosomal subunit protein uL4 domain superfamily > GO:translation ; GO:0006412
InterPro:IPR023574 Large ribosomal subunit protein uL4 domain superfamily > GO:ribosome ; GO:0005840
```

UniRule UR000040407 version 34 associates the bacterial HAMAP MF_01328_B profile with nonfragment bacterial sequences. The main rule emits GO:0019843 and GO:0006412. The reviewed KT2440 record identifies the ligand as 23S RNA and the complex as the 50S subunit. [Repository UniRule](../../../../rules/unirule/UR000040407/UR000040407.json) · [KT2440 record](../rplD-uniprot.txt)

The June 2026 PAINT 19 export records the structural assignment on graft PTN002243262. PANTHER 20 identifies the graft as the PAO1 rplD leaf (PA4262, Q9HWD6). The July 2026 KT2440 annotation export includes the graft in the combined structural-constituent row. Of the four terms in the historical graft entry, this is the only one attributed to that graft in the four KT2440 rows. [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PAINT IBDs](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/IBD.gaf) · [Family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR10746)

```text
PTHR10746:AN383	PTHR10746:SF6  GO:0003735;GO:0005840;GO:0006417;GO:0022625;  PC00202;	PTN002243262
PANTHER	PTN000078778	PTN000078778		GO:0003735	GO_REF:0000033	IBD	SGD:S000004487	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN000078778	PTN000078778		GO:0006417	GO_REF:0000033	IBD	UniProtKB:P60723	P			protein	taxon:	20251105	GO_Central
```
