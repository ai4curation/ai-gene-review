# Imported uL14 annotation mappings

The InterPro signatures differ in the specificity of their cellular component assignments. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000218 Large ribosomal subunit protein uL14 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000218 Large ribosomal subunit protein uL14 > GO:translation ; GO:0006412
InterPro:IPR000218 Large ribosomal subunit protein uL14 > GO:ribosome ; GO:0005840
InterPro:IPR005745 Large ribosomal subunit protein uL14, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005745 Large ribosomal subunit protein uL14, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005745 Large ribosomal subunit protein uL14, bacterial-type > GO:large ribosomal subunit ; GO:0015934
InterPro:IPR036853 Large ribosomal subunit protein uL14 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036853 Large ribosomal subunit protein uL14 superfamily > GO:translation ; GO:0006412
InterPro:IPR036853 Large ribosomal subunit protein uL14 superfamily > GO:ribosome ; GO:0005840
```

UniRule UR000102029 version 23 includes bacterial nonfragments matching MF_01367. Its main-rule GO outputs and bacterial function and subunit statements are shown below. [UniRule](https://rest.uniprot.org/unirule/UR000102029)

```json
[
  {
    "database": "GO",
    "id": "GO:0006412",
    "properties": [
      {
        "key": "GoTerm",
        "value": "-"
      },
      {
        "key": "GoEvidenceType",
        "value": ":-"
      }
    ]
  },
  {
    "database": "GO",
    "id": "GO:0019843",
    "properties": [
      {
        "key": "GoTerm",
        "value": "-"
      },
      {
        "key": "GoEvidenceType",
        "value": ":-"
      }
    ]
  },
  {
    "texts": [
      {
        "value": "Binds to 23S rRNA. Forms part of two intersubunit bridges in the 70S ribosome"
      }
    ],
    "commentType": "FUNCTION"
  },
  {
    "texts": [
      {
        "value": "Part of the 50S ribosomal subunit. Forms a cluster with proteins L3 and L19. In the 70S ribosome, L14 and L19 interact and together make contacts with the 16S rRNA in bridges B5 and B8"
      }
    ],
    "commentType": "SUBUNIT"
  }
]
```

The rplN leaf of PAO1 (PA4253, Q9HWE5) lies on the path PTN000205184 → PTN009261105 → PTN000205319 → PTN000205322 → PTN002272507. The first three IBD rows are reproduced from the family PAINT table. The 23S-binding row has an E. coli seed, whereas the structural-constituent row has eukaryotic seeds. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11761) · [Graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PAINT table](../../../../interpro/panther/PTHR11761/PTHR11761-paint.tsv)

```text
PTHR11761:AN658	PTHR11761:SF3  GO:0003735;GO:0022625;GO:0070180;  PC00202;	PTN002272507
PTHR11761	PTN000205184	GO:0022625	C	IBD	false	MGI:MGI:1929455|PomBase:SPCC1322.11|RGD:62067|SGD:S000000183|SGD:S000000919|UniProtKB:P0ADY3|UniProtKB:P62829	taxon:	20250411
PTHR11761	PTN000205184	GO:0003735	F	IBD	false	AGI_LocusCode:AT1G04480|FB:FBgn0010078|MGI:MGI:1929455|SGD:S000001653|UniProtKB:P62829	taxon:	20250902
PTHR11761	PTN000205184	GO:0070180	F	IBD	false	UniProtKB:P0ADY3	taxon:	20170228
```
