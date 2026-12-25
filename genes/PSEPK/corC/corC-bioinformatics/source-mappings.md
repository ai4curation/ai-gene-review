# Membrane annotation sources for PP_4789

The released TreeGrafter rows for the ancestral node and the PA3983 leaf are reproduced below. [PANTHER 19.0, 28 August 2026](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR22777:AN121	PTHR22777:SF17  GO:0005886;  	PTN000512581
PTHR22777:AN175	PTHR22777:SF27  GO:0005886;  	PTN002334352
```

The PA3983 IBA record gives the ancestral node and the source accessions. [QuickGO](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ9HX36&goId=GO%3A0005886)

```json
{"geneProductId":"UniProtKB:Q9HX36","qualifier":"is_active_in","goId":"GO:0005886","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000512581"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0AE45"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P37908"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P76389"}]}],"assignedBy":"GO_Central"}
```

The matching condition set and conclusion are excerpts from the main rule. [UniProt ARBA00028763](https://rest.uniprot.org/arba/ARBA00028763.json)

```json
{"conditions":[{"conditionValues":[{"value":"IPR005170"}],"type":"InterPro id","isNegative":false},{"conditionValues":[{"value":"IPR036318"}],"type":"InterPro id","isNegative":false}]}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0016020","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```
