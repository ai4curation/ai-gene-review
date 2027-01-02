# HAP40 annotation sources

Retrieved 2026-12-25.

## Location vocabulary

UniProt locations REST search for SL-0086, SL-0094, SL-0191 and SL-0494, fields id, name and gene_ontologies.

```tsv
Subcellular location ID	Name	Gene Ontologies
SL-0086	Cytoplasm	GO:0005737:cytoplasm
SL-0094	Early endosome	GO:0005769:early endosome
SL-0191	Nucleus	GO:0005634:nucleus
SL-0494	Nuclear body	GO:0016604:nuclear body
```

## Experimental ortholog annotations

QuickGO annotation/downloadSearch, exact GO:0099518 for rat M0RDU0, GO:0016604 for mouse Q00558 and GO:0005769 for fly Q9VXR6. Experimental donor records in the original TSV column order.

```tsv
GENE PRODUCT DB	GENE PRODUCT ID	SYMBOL	QUALIFIER	GO TERM	GO ASPECT	ECO ID	GO EVIDENCE CODE	REFERENCE	WITH/FROM	TAXON ID	ASSIGNED BY	ANNOTATION EXTENSION	DATE
UniProtKB	M0RDU0	F8a1	involved_in	GO:0099518	P	ECO:0000315	IMP	PMID:16476778		10116	UniProt		20190712
UniProtKB	Q00558	F8a1	located_in	GO:0016604	C	ECO:0000314	IDA	PMID:23749422		10090	UniProt		20190725
UniProtKB	Q9VXR6	Hap40	located_in	GO:0005769	C	ECO:0000353	IPI	PMID:35853002		7227	ComplexPortal		20260109
```

## Human binary interactions

IntAct PSICQUIC identifier:P23610, MITAB 2.7. Fields are interactor A, interactor B, method, reference and interaction accession.

```text
uniprotkb:P23610 | uniprotkb:P42858 | psi-mi:"MI:1356"(validated two hybrid) | pubmed:32814053|imex:IM-28217|doi:10.1016/j.celrep.2020.108050 | intact:EBI-26255039|imex:IM-28217-46017
uniprotkb:P23610 | uniprotkb:P42858 | psi-mi:"MI:0007"(anti tag coimmunoprecipitation) | pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011 | intact:EBI-54955642|imex:IM-29278-24191
```
