# Source mappings for the imported rows

The two InterPro2GO entries annotate the universal and bacterial-type uL1 signatures. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR002143 Large ribosomal subunit protein uL1 > GO:RNA binding ; GO:0003723
InterPro:IPR002143 Large ribosomal subunit protein uL1 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002143 Large ribosomal subunit protein uL1 > GO:translation ; GO:0006412
InterPro:IPR002143 Large ribosomal subunit protein uL1 > GO:large ribosomal subunit ; GO:0015934
InterPro:IPR005878 Large ribosomal subunit protein uL1, bacterial-type > GO:RNA binding ; GO:0003723
InterPro:IPR005878 Large ribosomal subunit protein uL1, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005878 Large ribosomal subunit protein uL1, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005878 Large ribosomal subunit protein uL1, bacterial-type > GO:large ribosomal subunit ; GO:0015934
```

The target matches the non-fragment bacterial MF_01318_B condition in UniRule UR000040440, version 35. The mapped identifiers are `"id": "GO:0019843"` and `"id": "GO:0006412"`. The UniRule subunit comment reads “Part of the 50S ribosomal subunit”. The cognate bacterial HAMAP rule also assigns 23S rRNA binding and predicts translational feedback. [UniRule](../../../../rules/unirule/UR000040440/UR000040440.json) · [HAMAP](https://hamap.expasy.org/rule/MF_01318)

The June 2026 PAINT 19 export lists GO:0022625 at PTN002350144, matching the TreeGrafter provenance on the imported July 2026 GOA row. The family tree identifies the persistent node as the P. aeruginosa rplA leaf PA4273 (Q9HWC6). [Dated TreeGrafter annotations](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PTHR36427 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR36427)

```text
PTHR36427:AN348	PTHR36427:SF3  GO:0003729;GO:0003735;GO:0006417;GO:0022625;  PC00202;	PTN002350144
```
