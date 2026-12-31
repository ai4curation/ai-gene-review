# Electronic annotation sources for rpsE

[InterPro2GO](../../../../rules/arba/_interpro2go.txt) supplies the family and domain mappings.

```text
InterPro:IPR000851 Small ribosomal subunit protein uS5 > GO:RNA binding ; GO:0003723
InterPro:IPR000851 Small ribosomal subunit protein uS5 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000851 Small ribosomal subunit protein uS5 > GO:translation ; GO:0006412
InterPro:IPR000851 Small ribosomal subunit protein uS5 > GO:ribosome ; GO:0005840
InterPro:IPR005324 Small ribosomal subunit protein uS5, C-terminal > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005324 Small ribosomal subunit protein uS5, C-terminal > GO:translation ; GO:0006412
InterPro:IPR005324 Small ribosomal subunit protein uS5, C-terminal > GO:ribosome ; GO:0005840
InterPro:IPR005712 Small ribosomal subunit protein uS5, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005712 Small ribosomal subunit protein uS5, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005712 Small ribosomal subunit protein uS5, bacterial-type > GO:small ribosomal subunit ; GO:0015935
InterPro:IPR013810 Small ribosomal subunit protein uS5, N-terminal > GO:RNA binding ; GO:0003723
InterPro:IPR013810 Small ribosomal subunit protein uS5, N-terminal > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR013810 Small ribosomal subunit protein uS5, N-terminal > GO:translation ; GO:0006412
InterPro:IPR013810 Small ribosomal subunit protein uS5, N-terminal > GO:ribosome ; GO:0005840
```

[UniRule UR000068720](https://rest.uniprot.org/unirule/UR000068720), version 33, matches nonfragment bacterial proteins with MF_01307_B.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

[ARBA00027100](https://rest.uniprot.org/arba/ARBA00027100) has this input condition on Q88QL8.

```json
{"conditions":[{"conditionValues":[{"value":"3.30.160.20:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"3.30.230.10:FF:000002"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```

[ARBA00026817](https://rest.uniprot.org/arba/ARBA00026817) has this input condition on Q88QL8.

```json
{"conditions":[{"conditionValues":[{"value":"3.30.160.20:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"3.30.230.10:FF:000002"}],"type":"FunFam id","isNegative":false}]}
```

[ARBA00026971](https://rest.uniprot.org/arba/ARBA00026971) has this input condition on Q88QL8.

```json
{"conditions":[{"conditionValues":[{"value":"3.30.230.10:FF:000002"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"}],"type":"taxon","isNegative":false}]}
```
