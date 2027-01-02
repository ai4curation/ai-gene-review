# uS14 mapping provenance

The uS14 InterPro signature maps to structural constituent, ribosome and translation. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR001209 Small ribosomal subunit protein uS14 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001209 Small ribosomal subunit protein uS14 > GO:translation ; GO:0006412
InterPro:IPR001209 Small ribosomal subunit protein uS14 > GO:ribosome ; GO:0005840
```

The PAINT 19.0 export lists the four terms below for the graft. In the PANTHER tree, this is the PAO1 Q9HWE8 leaf on the path PTN000457003 → PTN000457072 → PTN000457082 → PTN000457069 → PTN002323299. The family root carries IBD for the three imported terms. The bacterial ancestor has a separate IBD for cytosolic small subunit. The graft export labels the subfamily SF19, while the current tree lists prop_sf_id SF32 for the leaf. The persistent node, accession and bacterial lineage identify the donor across releases. [PAINT grafts](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [Family tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR19836) · [IBD rows](../../../../interpro/panther/PTHR19836/PTHR19836-paint.tsv)

```text
PTHR19836:AN296	PTHR19836:SF19  GO:0003735;GO:0006412;GO:0015935;GO:0022627;  PC00202;	PTN002323299
PTHR19836	PTN000457003	GO:0015935	C	IBD	false	SGD:S000006370|UniProtKB:O60783|UniProtKB:P0AG59	taxon:	20200808
PTHR19836	PTN000457003	GO:0003735	F	IBD	false	SGD:S000006370|UniProtKB:P0AG59	taxon:	20200808
PTHR19836	PTN000457003	GO:0006412	P	IBD	false	UniProtKB:O60783	taxon:	20170228
PTHR19836	PTN000457072	GO:0022627	C	IBD	false	UniProtKB:P0AG59	taxon:2	20260224
```

The bacterial branch of UniRule UR000028587 (version 20) names 16S RNA in its function statement. [UniRule](https://rest.uniprot.org/unirule/UR000028587)

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts": [{"value": "Binds 16S rRNA, required for the assembly of 30S particles and may also be responsible for determining the conformation of the 16S rRNA at the A site"}], "commentType": "FUNCTION"}
```
