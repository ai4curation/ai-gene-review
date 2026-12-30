# Electronic annotation sources for rpmD

[InterPro2GO](../../../../rules/arba/_interpro2go.txt) maps the bacterial uL30 signature.

```text
InterPro:IPR005996 Large ribosomal subunit protein uL30, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005996 Large ribosomal subunit protein uL30, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005996 Large ribosomal subunit protein uL30, bacterial-type > GO:large ribosomal subunit ; GO:0015934
```

[UniRule UR000102047](https://rest.uniprot.org/unirule/UR000102047), version 22, matches nonfragment Pseudomonadota carrying MF_01371_B.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts":[{"value":"Part of the 50S ribosomal subunit"}],"commentType":"SUBUNIT"}
```

[ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) matches these KT2440 inputs.

```json
{"conditions":[{"conditionValues":[{"value":"IPR005996"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR016082"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR036919"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```

The [PAINT 19.0 graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) identifies PTN002312409. The [PTHR15892 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR15892) identifies the leaf as PSEAE|Gene_OrderedLocusName=PA4245|UniProtKB=Q9HWF3. Its path is PTN001439402 → PTN001439435 → PTN001439446 → PTN001814255 → PTN002312409. The [IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) places the cytosolic large subunit annotation at the bacterial ancestor.

```text
PTHR15892:AN248	PTHR15892:SF2  GO:0003735;GO:0006412;GO:0022625;  PC00202;	PTN002312409
PANTHER	PTN001439435	PTN001439435		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0AG51	C			protein	taxon:2	20170228	GO_Central
```
