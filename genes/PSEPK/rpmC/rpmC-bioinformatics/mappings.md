# Sources of the four imported KT2440 uL29 annotations

The mappings for the three InterPro signatures follow. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR001854 Large ribosomal subunit protein uL29 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001854 Large ribosomal subunit protein uL29 > GO:translation ; GO:0006412
InterPro:IPR001854 Large ribosomal subunit protein uL29 > GO:ribosome ; GO:0005840
InterPro:IPR018254 Large ribosomal subunit protein uL29, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR018254 Large ribosomal subunit protein uL29, conserved site > GO:translation ; GO:0006412
InterPro:IPR018254 Large ribosomal subunit protein uL29, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR036049 Large ribosomal subunit protein uL29 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036049 Large ribosomal subunit protein uL29 superfamily > GO:translation ; GO:0006412
InterPro:IPR036049 Large ribosomal subunit protein uL29 superfamily > GO:ribosome ; GO:0005840
```

UniRule UR000035355 version 25 includes a bacterial nonfragment MF_00374 condition. Its translation output is shown below. [UniRule](https://rest.uniprot.org/unirule/UR000035355)

```json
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
```

The PAO1 rpmC leaf corresponds to PA4255 and Q9HWE3. Its path is PTN000099513 → PTN000099533 → PTN000099538 → PTN000099541 → PTN002249595. The positive IBD is at the root of this path. [Tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR10916) · [Graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD file](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PTHR10916:AN164	PTHR10916:SF0  GO:0003735;GO:0022625;  PC00202;	PTN002249595
PANTHER	PTN000099513	PTN000099513		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0A7M6	C			protein	taxon:	20170228	GO_Central
```
