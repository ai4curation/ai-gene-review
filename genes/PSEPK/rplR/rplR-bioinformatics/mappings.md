# Electronic annotation sources for uL18

The [InterPro2GO records](../../../../rules/arba/_interpro2go.txt) distinguish the bacterial-type signature from the more broadly distributed family.

```text
InterPro:IPR004389 Large ribosomal subunit protein uL18, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR004389 Large ribosomal subunit protein uL18, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR004389 Large ribosomal subunit protein uL18, bacterial-type > GO:ribosome ; GO:0005840
InterPro:IPR005484 Large ribosomal subunit protein uL18, bacterial/plantae/animalia > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005484 Large ribosomal subunit protein uL18, bacterial/plantae/animalia > GO:translation ; GO:0006412
InterPro:IPR005484 Large ribosomal subunit protein uL18, bacterial/plantae/animalia > GO:ribosome ; GO:0005840
```

[UniRule UR000039440](https://rest.uniprot.org/unirule/UR000039440), version 21, matches bacterial nonfragments with MF_01337_B.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts": [{"value": "Part of the 50S ribosomal subunit; part of the 5S rRNA/L5/L18/L25 subcomplex. Contacts the 5S and 23S rRNAs"}], "commentType": "SUBUNIT"}
```

[ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) matches the bacterial uL18 FunFam on Q88QL9.

```json
{"conditions":[{"conditionValues":[{"value":"3.30.420.100:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```

The [PAINT 19.0 graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) labels PTN002293063 as SF3. The [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR12899) labels the same PAO1 leaf (PA4247, Q9HWF1) as SF22. Its path is PTN000307352 → PTN008543881 → PTN000984992 → PTN000984995 → PTN002293063. The 5S-binding IBD is at the family root. The cytosolic-large-subunit IBD is on the bacterial branch. [IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PTHR12899:AN897	PTHR12899:SF3  GO:0008097;GO:0022625;  PC00202;	PTN002293063
PANTHER	PTN000307352	PTN000307352		GO:0008097	GO_REF:0000033	IBD	UniProtKB:P0C018|UniProtKB:Q9H0U6	F			protein	taxon:	20170228	GO_Central
PANTHER	PTN008543881	PTN008543881		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0C018	C			protein	taxon:2	20170228	GO_Central
```
