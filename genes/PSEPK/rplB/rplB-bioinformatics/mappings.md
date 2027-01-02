# Mapping provenance for KT2440 uL2

The following records are the mappings for signatures named on Q88QN2 GOA rows. [InterPro2GO export](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR002171 Large ribosomal subunit protein uL2 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002171 Large ribosomal subunit protein uL2 > GO:translation ; GO:0006412
InterPro:IPR002171 Large ribosomal subunit protein uL2 > GO:ribosome ; GO:0005840
InterPro:IPR005880 Large ribosomal subunit protein uL2, bacterial/organellar-type > GO:RNA binding ; GO:0003723
InterPro:IPR005880 Large ribosomal subunit protein uL2, bacterial/organellar-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005880 Large ribosomal subunit protein uL2, bacterial/organellar-type > GO:transferase activity ; GO:0016740
InterPro:IPR005880 Large ribosomal subunit protein uL2, bacterial/organellar-type > GO:translation ; GO:0006412
InterPro:IPR005880 Large ribosomal subunit protein uL2, bacterial/organellar-type > GO:large ribosomal subunit ; GO:0015934
InterPro:IPR022666 Large ribosomal subunit protein uL2, RNA-binding domain > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR022666 Large ribosomal subunit protein uL2, RNA-binding domain > GO:translation ; GO:0006412
InterPro:IPR022666 Large ribosomal subunit protein uL2, RNA-binding domain > GO:ribosome ; GO:0005840
InterPro:IPR022669 Large ribosomal subunit protein uL2, C-terminal > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR022669 Large ribosomal subunit protein uL2, C-terminal > GO:translation ; GO:0006412
InterPro:IPR022669 Large ribosomal subunit protein uL2, C-terminal > GO:ribosome ; GO:0005840
InterPro:IPR022671 Large ribosomal subunit protein uL2, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR022671 Large ribosomal subunit protein uL2, conserved site > GO:translation ; GO:0006412
InterPro:IPR022671 Large ribosomal subunit protein uL2, conserved site > GO:ribosome ; GO:0005840
```

UniRule UR000101764 version 30 includes bacterial MF_01320_B and excludes fragments. It also has separate chloroplast and archaeal conditions. The main rule lists GO:0019843 and GO:0006412. [Repository UniRule](../../../../rules/unirule/UR000101764/UR000101764.json)

The first line is the June 2026 TreeGrafter output for the node named in KT2440 GOA. The next two lines are the process and structural-constituent IBD records at the ancestral node. [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PAINT IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/IBD.gaf)

```text
PTHR13691:AN795	PTHR13691:SF5  GO:0002181;GO:0003735;GO:0022625;  PC00202;	PTN002299690
PANTHER	PTN000343556	PTN000343556		GO:0002181	GO_REF:0000033	IBD	MGI:MGI:1350927|SGD:S000001280|SGD:S000002104|UniProtKB:P62917	P			protein	taxon:	20251219	GO_Central
PANTHER	PTN000343556	PTN000343556		GO:0003735	GO_REF:0000033	IBD	MGI:MGI:1350927|SGD:S000002104|UniProtKB:P62917|FB:FBgn0261602|AGI_LocusCode:AT3G51190|UniProtKB:P60422|AGI_LocusCode:AT2G18020|SGD:S000000776|AGI_LocusCode:AT4G36130|SGD:S000001280|UniProtKB:Q8I3T9	F			protein	taxon:	20250903	GO_Central
```

PANTHER 20 identifies PTN002299690 as the P. aeruginosa PAO1 rplB leaf (PA4260, Q9HWD8, SF5). The June export lists GO:0002181 and GO:0003735 at the graft. It does not list GO:0003723, although GOA names this node alongside IPR005880 on the RNA-binding row. The independently verifiable mapping for that row is IPR005880. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR13691)
