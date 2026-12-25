# TrkH annotation mappings

The GO subcellular-location crosswalk maps both UniProt locations to the bacterial plasma membrane. The mapping file is dated 2026-07-06. [GO crosswalk](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0037 Cell inner membrane > GO:plasma membrane ; GO:0005886
UniProtKB-SubCell:SL-0039 Cell membrane > GO:plasma membrane ; GO:0005886
```

## ARBA00028072

Matching condition set and annotation from the UniProt rule. [Rule record](https://rest.uniprot.org/arba/ARBA00028072.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR003445"}],"type":"InterPro id","isNegative":false}]}
```

```json
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0030001","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

## ARBA00026633

Matching condition set and annotation from the UniProt rule. [Rule record](https://rest.uniprot.org/arba/ARBA00026633.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR003445"}],"type":"InterPro id","isNegative":false}]}
```

```json
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0098655","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

## ARBA00004651

Matching condition set and annotation from the UniProt rule. [Rule record](https://rest.uniprot.org/arba/ARBA00004651.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR003445"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"PTHR32024"}],"type":"PANTHER id","isNegative":false}]}
```

```json
{"annotationType":"ANNOTATION","comment":{"commentType":"SUBCELLULAR LOCATION","subcellularLocations":[{"location":{"value":"Cell membrane"},"topology":{"value":"Multi-pass membrane protein"}}]}}
```

## InterPro family scope

This family consists of various potassium transport proteins (Trk) and V-type sodium ATP synthase subunit J or translocating ATPase J

[IPR003445 family description](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR003445/)
