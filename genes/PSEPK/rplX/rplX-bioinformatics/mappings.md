# Imported uL24 annotation mappings

The two uL24 signatures map to the structural role, ribosome and translation. The KOW domain maps to RNA binding. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR003256 Large ribosomal subunit protein uL24 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR003256 Large ribosomal subunit protein uL24 > GO:translation ; GO:0006412
InterPro:IPR003256 Large ribosomal subunit protein uL24 > GO:ribosome ; GO:0005840
InterPro:IPR005825 Large ribosomal subunit protein uL24, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005825 Large ribosomal subunit protein uL24, conserved site > GO:translation ; GO:0006412
InterPro:IPR005825 Large ribosomal subunit protein uL24, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR041988 Large ribosomal subunit protein uL24, KOW domain > GO:RNA binding ; GO:0003723
```

UniRule UR000039431 version 29 accepts bacterial nonfragments matching MF_01326_B. Its main rule names the ligand and assembly role. The bacterial subrule names the 50S subunit and the exit tunnel. [UniRule record](https://rest.uniprot.org/unirule/UR000039431)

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
        "value": "One of two assembly initiator proteins, it binds directly to the 5'-end of the 23S rRNA, where it nucleates assembly of the 50S subunit"
      }
    ],
    "commentType": "FUNCTION"
  },
  {
    "texts": [
      {
        "value": "One of the proteins that surrounds the polypeptide exit tunnel on the outside of the subunit"
      }
    ],
    "commentType": "FUNCTION"
  },
  {
    "texts": [
      {
        "value": "Part of the 50S ribosomal subunit"
      }
    ],
    "commentType": "SUBUNIT"
  }
]
```
