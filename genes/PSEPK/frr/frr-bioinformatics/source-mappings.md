# Frr annotation provenance

PAINT 19.0, release 2026-08-28. The PTHR20982 tree identifies PTN002325653 as PA3653 (O82853) in Pseudomonas aeruginosa PAO1. [TreeGrafter release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR20982)

```text
PTHR20982:AN356	PTHR20982:SF3  GO:0002184;GO:0005829;GO:0006415;GO:0032790;GO:0043023;  PC00225;	PTN002325653
```

QuickGO records for the PAO1 leaf and the experimental E. coli donor. The with/from field identifies the PAINT node and contributing proteins. [PAO1 Frr](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=O82853) · [K-12 Frr](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P0A805)

```jsonl
{"geneProductId":"UniProtKB:O82853","qualifier":"enables","goId":"GO:0043023","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000469808"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A805"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:O82853","qualifier":"involved_in","goId":"GO:0002184","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000469878"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A805"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:O82853","qualifier":"involved_in","goId":"GO:0032790","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000469808"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"O96173"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"Q8IFQ7"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"Q96E11"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:O82853","qualifier":"is_active_in","goId":"GO:0005829","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000469878"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P0A805"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:P0A805","qualifier":"acts_upstream_of_or_within","goId":"GO:0002184","goEvidence":"IDA","reference":"PMID:410018","assignedBy":"EcoCyc"}
{"geneProductId":"UniProtKB:P0A805","qualifier":"enables","goId":"GO:0043023","goEvidence":"IDA","reference":"PMID:11168582","assignedBy":"EcoCyc"}
{"geneProductId":"UniProtKB:P0A805","qualifier":"located_in","goId":"GO:0005829","goEvidence":"IDA","reference":"PMID:18304323","assignedBy":"EcoCyc"}
```

UniRule UR000075851, version 18, selects non-fragment bacterial proteins with HAMAP signature MF_00040. [Rule](https://rest.uniprot.org/unirule/UR000075851.json)

```jsonl
{"annotationType":"ANNOTATION","comment":{"texts":[{"value":"Responsible for the release of ribosomes from messenger RNA at the termination of protein biosynthesis. May increase the efficiency of translation by recycling ribosomes from one round of translation to another"}],"commentType":"FUNCTION"}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0006415","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

UniProt subcellular location crosswalk. [GO mapping file](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```

The GO relation used by the GOC cytosol inference. [QuickGO relation](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0002184/paths/GO:0005829?relations=occurs_in)

```jsonl
{"child":"GO:0002184","parent":"GO:0005829","relationship":"occurs_in"}
```
