# Mapping provenance for KT2440 uL3

The two InterPro signatures name the large subunit. IPR019927 spans bacterial and organellar homologs. These are the InterPro2GO entries used on the structural, translation and ribosome rows. [Repository mapping](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000597 Large ribosomal subunit protein uL3 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000597 Large ribosomal subunit protein uL3 > GO:translation ; GO:0006412
InterPro:IPR000597 Large ribosomal subunit protein uL3 > GO:ribosome ; GO:0005840
InterPro:IPR019927 Large ribosomal subunit protein uL3, bacterial/organelle-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR019927 Large ribosomal subunit protein uL3, bacterial/organelle-type > GO:translation ; GO:0006412
InterPro:IPR019927 Large ribosomal subunit protein uL3, bacterial/organelle-type > GO:ribosome ; GO:0005840
```

The repository copy of UniRule UR000101781 (version 34) includes HAMAP MF_01325_B with a Bacteria condition and separately handles chloroplast and archaeal proteins. Its FUNCTION statement reads “One of the primary rRNA binding proteins, it binds directly near the 3'-end of the 23S rRNA, where it nucleates assembly of the 50S subunit”. The GO outputs for the KT2440 rRNA-binding and translation rows are GO:0019843 and GO:0006412. [Versioned repository rule](../../../../rules/unirule/UR000101781/UR000101781.json)

The June 2026 PAINT 19 export places both structural activity and cytosolic large-subunit membership on PTN002257724. The following records identify the graft and its ancestral IBD assertions. [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD records](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/IBD.gaf)

```text
PTHR11229:AN375	PTHR11229:SF16  GO:0003735;GO:0022625;  PC00202;	PTN002257724
PANTHER	PTN000132422	PTN000132422		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P60438|SGD:S000003452	F			protein	taxon:	20181024	GO_Central
PANTHER	PTN000132497	PTN000132497		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P60438	C			protein	taxon:2	20181024	GO_Central
```

PANTHER 20 identifies PTN002257724 as the Pseudomonas aeruginosa PA4263 leaf (Q9HWD5). The tree service displays GO:0022625 as negative at this leaf, although the June 2026 TreeGrafter line is positive. The functional judgment uses the PAO1 particle structure. The PANTHER 19 bacterial IBD at PTN000132497 cites E. coli P60438. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11229) · [PAO1 structural record](https://www.rcsb.org/structure/7UNU)
