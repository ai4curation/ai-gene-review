# Kup annotation mappings

## UniRule UR000055575

The rule uses the HAMAP MF_01522 signature. Its version and reference protein are recorded below, followed by the main condition set and the four GO assignments. [UniRule record](https://rest.uniprot.org/unirule/UR000055575.json)

```text
"version":"51"
"uniProtAccessions":["P63183"]
{"conditions":[{"conditionValues":[{"value":"MF_01522"}],"type":"HAMAP id","isNegative":false},{"conditionValues":[{"value":"Bacteria","cvId":"2"},{"value":"Methanomicrobia","cvId":"224756"}],"type":"taxon","isNegative":false},{"type":"fragment","isNegative":true}]}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005886","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0006813","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0015079","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0015293","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

The non-Enterobacterales branch supplies the functional prediction. The two-membrane branch supplies the inner-membrane prediction.

```text
{"conditions":[{"conditionValues":[{"value":"Enterobacterales","cvId":"91347"}],"type":"taxon","isNegative":true}]}
{"annotationType":"ANNOTATION","comment":{"texts":[{"value":"Transport of potassium into the cell. Likely operates as a K(+):H(+) symporter"}],"commentType":"FUNCTION"}}
{"conditions":[{"conditionValues":[{"value":"Membrane=2"}],"type":"proteome property","isNegative":false}]}
{"location":{"value":"Cell inner membrane"},"topology":{"value":"Multi-pass membrane protein"}}
```

## UniProt subcellular location to GO

UniProtKB-SubCell:SL-0037 Cell inner membrane > GO:plasma membrane ; GO:0005886

[UniProt vocabulary crosswalk](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

## PANTHER PTHR30540

The PANTHER 19.0 PAINT snapshot of 2026-08-28 assigns the following terms to the graft. [TreeGrafter annotation table](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR30540:AN1652	PTHR30540:SF79  GO:0005886;GO:0015079;GO:1990573;  PC00227;	PTN002412558
```

The tree service identifies this node as a leaf. [PANTHER tree record](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR30540)

```json
{
  "prop_sf_id": "PTHR30540:SF79",
  "persistent_id": "PTN002412558",
  "organism": "Pseudomonas aeruginosa",
  "gene_symbol": "kup",
  "node_name": "PSEAE|Gene_OrderedLocusName=PA0917|UniProtKB=Q9I540",
  "tree_node_type": "LEAF"
}
```
