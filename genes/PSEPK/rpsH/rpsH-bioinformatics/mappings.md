# Sources of the electronic uS8 annotations

[InterPro2GO](../../../../rules/arba/_interpro2go.txt) maps two signatures to the same three terms.

```text
InterPro:IPR000630 Small ribosomal subunit protein uS8 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000630 Small ribosomal subunit protein uS8 > GO:translation ; GO:0006412
InterPro:IPR000630 Small ribosomal subunit protein uS8 > GO:ribosome ; GO:0005840
InterPro:IPR035987 Small ribosomal subunit protein uS8 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR035987 Small ribosomal subunit protein uS8 superfamily > GO:translation ; GO:0006412
InterPro:IPR035987 Small ribosomal subunit protein uS8 superfamily > GO:ribosome ; GO:0005840
```

[UniRule UR000009915](https://rest.uniprot.org/unirule/UR000009915), version 29, includes a nonfragment bacterial branch that matches MF_01302_B.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts": [{"value": "One of the primary rRNA binding proteins, it binds directly to 16S rRNA central domain where it helps coordinate assembly of the platform of the 30S subunit"}], "commentType": "FUNCTION"}
```

The bacterial condition in [ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) matches a FunFam on Q88QM1.

```json
{"conditions":[{"conditionValues":[{"value":"3.30.1490.10:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```
