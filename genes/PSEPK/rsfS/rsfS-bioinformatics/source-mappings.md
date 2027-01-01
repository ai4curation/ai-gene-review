# Provenance of the five electronic annotations

TreeGrafter uses the PAO1 RsfS leaf PA4005 (Q9HX22), PTN002325957. The January 2026 PAINT 19 file lists the three translation and ribosome terms at that node. The June 2026 PAINT 19 and December 2026 PAINT 20 files list cytosol there. The KT2440 GOA entries dated July 27 retain the January term set and omit GO:0005829. The assigned date does not identify which export the annotating pipeline consumed. A difference in update timing is possible; a specific lag or biological loss cannot be inferred from these files. [January 5 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-01-05/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [June 2 export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [December 15 export](https://data.pantherdb.org/ftp/downloads/paint/20.0/2026-12-15/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [PANTHER 20 tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR21043)

Run `uv run --script genes/PSEPK/rsfS/rsfS-bioinformatics/paint_exports.py` to stream the three release archives and select their rows by the exact terminal node ID.

```text
PAINT 19.0 2026-01-05	PTHR21043:AN302	PTHR21043:SF0  GO:0017148;GO:0043023;GO:0090071;  	PTN002325957
PAINT 19.0 2026-06-02	PTHR21043:AN302	PTHR21043:SF0  GO:0005829;  	PTN002325957
PAINT 20.0 2026-12-15	PTHR21043:AN243	PTHR21043:SF4  GO:0005829;  	PTN002325957
```

UniRule UR000165047 (version 9, HAMAP MF_01477) selects nonfragment bacterial RsfS family matches. Its GO cross-references are reproduced below as compact JSON. [UniRule record](https://rest.uniprot.org/unirule/UR000165047.json)

```jsonl
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0005737","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0017148","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0042256","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0090071","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}
```

The UniProt subcellular-location crosswalk also maps SL-0086 to the imported location. [GO crosswalk](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go)

```text
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
```
