# KT2440 Tsf annotation sources

PANTHER 20 identifies PTN002271929 as PA3655 (O82851), the PAO1 EF-Ts leaf. PTN000201459 is ancestral to this leaf. [Family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11741)

```text
PTN000201459 → PTN000201516 → PTN000201527 → PTN000201530 → PTN002271929
```

PAINT 19.0, released 2026-08-28. The row lists all terms on the graft. [TreeGrafter release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```text
PTHR11741:AN345	PTHR11741:SF0  GO:0003746;GO:0005829;GO:0006414;  PC00222;	PTN002271929
```

The PAO1 IBA records identify the ancestral donors for the two elongation terms. The E. coli experimental records concern cytosol and nucleotide exchange. [PAO1 QuickGO records](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=O82851) · [K-12 QuickGO records](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P0A6P1)

```text
{"geneProductId":"UniProtKB:O82851","qualifier":"enables","goId":"GO:0003746","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000201459"}]},{"connectedXrefs":[{"db":"PomBase","id":"SPBC800.07c"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:O82851","qualifier":"involved_in","goId":"GO:0006414","goEvidence":"IBA","reference":"GO_REF:0000033","withFrom":[{"connectedXrefs":[{"db":"PANTHER","id":"PTN000201459"}]},{"connectedXrefs":[{"db":"PomBase","id":"SPBC800.07c"}]},{"connectedXrefs":[{"db":"UniProtKB","id":"P43897"}]}],"assignedBy":"GO_Central"}
{"geneProductId":"UniProtKB:P0A6P1","qualifier":"enables","goId":"GO:0005085","goEvidence":"IDA","reference":"PMID:11772013","assignedBy":"EcoCyc"}
{"geneProductId":"UniProtKB:P0A6P1","qualifier":"located_in","goId":"GO:0005829","goEvidence":"IDA","reference":"PMID:18304323","assignedBy":"EcoCyc"}
```

UniRule UR000075861 version 24 selects bacterial EF-Ts through the MF_00050 HAMAP signature. The two elongation terms occur on the main rule and cytoplasm on the nonchloroplast branch. [UniRule](https://rest.uniprot.org/unirule/UR000075861.json)

```text
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0003746","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0006414","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

The UniProt subcellular location crosswalk maps cytoplasm as follows. [GO crosswalk](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```

QuickGO defines the target of GO:0005085 in the first sentence of its definition. [GO:0005085](https://www.ebi.ac.uk/QuickGO/term/GO:0005085)

Stimulates the exchange of GDP to GTP on a signaling GTPase, changing its conformation to its active form.
