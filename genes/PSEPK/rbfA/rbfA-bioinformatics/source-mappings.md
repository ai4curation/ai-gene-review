# Mapping records for RbfA and RimP

PAINT 19.0 TreeGrafter annotations, released 2026-08-28. Each row names the family node, the subfamily and GO terms, and the persistent node ID. [Release file](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR33515:AN0	PTHR33515:SF1  GO:0042254;GO:0043024;  	PTN002127897
PTHR33515:AN81	PTHR33515:SF1  GO:0005829;GO:0042254;GO:0043024;  	PTN002127916
PTHR33515:AN123	PTHR33515:SF1  GO:0005829;GO:0042254;GO:0043024;  	PTN002434393
PTHR33867:AN2	PTHR33867:SF1  GO:0000028;GO:0005829;GO:0006412;  	PTN002140370
PTHR33867:AN39	PTHR33867:SF1  GO:0000028;GO:0005829;GO:0006412;  	PTN002435898
```

The two target proteins receive their annotation through the PAO1 leaves. The corresponding IBA records identify the ancestral node and donors. [PA4743](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9HV56) · [PA4746](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q9HV53)

```jsonl
{"geneProductId":"UniProtKB:Q9HV56","qualifier":"enables","goId":"GO:0043024","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN002127897"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A7G2"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:Q9HV56","qualifier":"involved_in","goId":"GO:0042254","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"AGI_LocusCode","id":"AT4G34730"}]},{"connectedXrefs":[{"db":"PANTHER","id":"PTN002127897"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A7G2"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:Q9HV56","qualifier":"is_active_in","goId":"GO:0005829","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN002127916"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A7G2"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:Q9HV53","qualifier":"involved_in","goId":"GO:0000028","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN002140370"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A8A8"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:Q9HV53","qualifier":"involved_in","goId":"GO:0006412","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN002140370"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A8A8"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:Q9HV53","qualifier":"is_active_in","goId":"GO:0005829","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN002140370"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A8A8"}]}],"assignedBy":"GO_Central"}
```

UniRule GO mapping entries for [UR000001238](https://rest.uniprot.org/unirule/UR000001238.json) and [UR000001430](https://rest.uniprot.org/unirule/UR000001430.json).

rbfA

```jsonl
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0030490","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

rimP

```jsonl
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0042274","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

[UniProt subcellular-location crosswalk](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```

The [IPR000238 family description](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR000238/) identifies the substrate. “It is essential for efficient processing of 16S rRNA.”

The two donor IMP records use the broader process relation. [E. coli RimP annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P0A8A8)

```jsonl
{"geneProductId":"UniProtKB:P0A8A8","qualifier":"acts_upstream_of_or_within","goId":"GO:0000028","goEvidence":"IMP","reference":"PMID:19150615","assignedBy":"EcoCyc"}
{"geneProductId":"UniProtKB:P0A8A8","qualifier":"acts_upstream_of_or_within","goId":"GO:0006412","goEvidence":"IMP","reference":"PMID:19150615","assignedBy":"EcoliWiki"}
```
