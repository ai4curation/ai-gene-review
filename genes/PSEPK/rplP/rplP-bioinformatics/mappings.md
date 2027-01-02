# Imported rplP mapping provenance

The InterPro2GO source lines for the four signatures on Q88QM8 follow. [Mapping file](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000114 Large ribosomal subunit protein uL16, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000114 Large ribosomal subunit protein uL16, bacterial-type > GO:rRNA binding ; GO:0019843
InterPro:IPR000114 Large ribosomal subunit protein uL16, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR016180 Large ribosomal subunit protein uL16 domain > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR016180 Large ribosomal subunit protein uL16 domain > GO:translation ; GO:0006412
InterPro:IPR016180 Large ribosomal subunit protein uL16 domain > GO:ribosome ; GO:0005840
InterPro:IPR020798 Large ribosomal subunit protein uL16, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020798 Large ribosomal subunit protein uL16, conserved site > GO:translation ; GO:0006412
InterPro:IPR020798 Large ribosomal subunit protein uL16, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR036920 Large ribosomal subunit protein uL16 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036920 Large ribosomal subunit protein uL16 superfamily > GO:translation ; GO:0006412
InterPro:IPR036920 Large ribosomal subunit protein uL16 superfamily > GO:ribosome ; GO:0005840
```

UniRule UR000041404, version 24, matches nonfragment bacterial proteins carrying MF_01342. Its main rule emits translation. The bacterial subrule emits rRNA binding and describes the 23S ligand. [UniRule JSON](https://rest.uniprot.org/unirule/UR000041404)

```json
[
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
  }
]
```

PTN002283102 corresponds to PA4256 (PAO1 uL16 Q9HWE2). The path is PTN000259456 → PTN008534822 → PTN000259529 → PTN000259532 → PTN002283102. The first two nodes carry the IBDs below. [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12220) · [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [Family IBDs](../../../../interpro/panther/PTHR12220/PTHR12220-paint.tsv)

```text
PTHR12220:AN312	PTHR12220:SF13  GO:0003735;GO:0019843;GO:0022625;  PC00202;	PTN002283102
family	node	go_id	aspect	evidence	negated	seeds	taxon	date
PTHR12220	PTN000259456	GO:0003735	F	IBD	false	SGD:S000000134|UniProtKB:P0ADY7	taxon:	20170228
PTHR12220	PTN000259456	GO:0019843	F	IBD	false	UniProtKB:P0ADY7	taxon:	20170228
PTHR12220	PTN008534822	GO:0022625	C	IBD	false	UniProtKB:P0ADY7	taxon:2	20170228
```
