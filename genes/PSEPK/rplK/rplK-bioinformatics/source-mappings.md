# Provenance of the six imported annotations

The PANTHER 20 family tree identifies PTN002268372 as the PAO1 rplK leaf, PA4274/Q9HWC5. The January and June PAINT 19 releases assign the five terms to AN781 in SF1. The December PAINT 20 export retains the terms at the same persistent node under AN669 in SF49. The July 2026 KT2440 GOA rows name the persistent node. These are release-specific graft identifiers. [PTHR11661 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11661) · [PAINT releases](https://data.pantherdb.org/ftp/downloads/paint/)

```text
PAINT 19.0 2026-01-05	PTHR11661:AN781	PTHR11661:SF1  GO:0003735;GO:0006412;GO:0015934;GO:0022625;GO:0070180;  PC00202;	PTN002268372
PAINT 19.0 2026-06-02	PTHR11661:AN781	PTHR11661:SF1  GO:0003735;GO:0006412;GO:0015934;GO:0022625;GO:0070180;  PC00202;	PTN002268372
PAINT 20.0 2026-12-15	PTHR11661:AN669	PTHR11661:SF49  GO:0003735;GO:0006412;GO:0015934;GO:0022625;GO:0070180;  PC00202;	PTN002268372
```

Each line above is the record ending in PTN002268372 in `PAINT_TreeGrafter_Annotations_TOTAL.txt.gz` under the indicated version and date.

The translation and 23S RNA-binding rows also cite UniRule UR000034385. Its non-fragment bacterial branch requires HAMAP MF_00736. The rule's GO identifiers are `"id": "GO:0006412"` and `"id": "GO:0070180"`. [UniRule](../../../../rules/unirule/UR000034385/UR000034385.json)

The following InterPro2GO statements account for the InterPro inputs to the structural, ribosome and translation rows. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000911 Ribosomal protein uL11 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000911 Ribosomal protein uL11 > GO:translation ; GO:0006412
InterPro:IPR000911 Ribosomal protein uL11 > GO:ribosome ; GO:0005840
InterPro:IPR006519 Large ribosomal subunit protein uL11, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR006519 Large ribosomal subunit protein uL11, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR006519 Large ribosomal subunit protein uL11, bacterial-type > GO:ribosome ; GO:0005840
InterPro:IPR020783 Large ribosomal subunit protein uL11, C-terminal > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020783 Large ribosomal subunit protein uL11, C-terminal > GO:translation ; GO:0006412
InterPro:IPR020783 Large ribosomal subunit protein uL11, C-terminal > GO:ribosome ; GO:0005840
InterPro:IPR020785 Large ribosomal subunit protein uL11, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020785 Large ribosomal subunit protein uL11, conserved site > GO:translation ; GO:0006412
InterPro:IPR020785 Large ribosomal subunit protein uL11, conserved site > GO:ribosome ; GO:0005840
```
