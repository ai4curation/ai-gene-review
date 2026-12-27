# Imported uS17 annotation mappings

The two InterPro signatures map to structural constituent, translation and ribosome. [InterPro2GO snapshot](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR000266 Small ribosomal subunit protein uS17 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000266 Small ribosomal subunit protein uS17 > GO:translation ; GO:0006412
InterPro:IPR000266 Small ribosomal subunit protein uS17 > GO:ribosome ; GO:0005840
InterPro:IPR019984 Small ribosomal subunit protein uS17, bacteria/chloroplast > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR019984 Small ribosomal subunit protein uS17, bacteria/chloroplast > GO:translation ; GO:0006412
InterPro:IPR019984 Small ribosomal subunit protein uS17, bacteria/chloroplast > GO:ribosome ; GO:0005840
```

UniRule UR000040441 version 28 accepts the MF_01345_B match for nonfragment bacterial proteins. Its function statement names 16S rRNA. The mapped terms are shown below. [UniRule record](https://rest.uniprot.org/unirule/UR000040441)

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
  }
]
```

PAO1 PA4254 is Q9HWE4 at PTN002243212. The tree path is PTN000078534 → PTN000078654 → PTN000078667 → PTN000078670 → PTN002243212. The ancestral IBD rows include E. coli P0AG63. [PTHR10744 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR10744) · [PAINT grafts](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD file](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PTHR10744:AN681	PTHR10744:SF1  GO:0003735;GO:0022627;  PC00202;	PTN002243212
PANTHER	PTN000078534	PTN000078534		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P62280|RGD:621026|SGD:S000002432|MGI:MGI:1351329|SGD:S000000252|PomBase:SPAC31G5.03|UniProtKB:P0AG63	C			protein	taxon:	20250411	GO_Central
PANTHER	PTN000078534	PTN000078534		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P0AG63|AGI_LocusCode:AT4G30800|UniProtKB:P62280|SGD:S000004800|AGI_LocusCode:AT3G48930|SGD:S000000252|SGD:S000002432|FB:FBgn0033699|MGI:MGI:1351329	F			protein	taxon:	20250902	GO_Central
```
