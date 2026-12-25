# ECD source records

## Protein Atlas

HPA006465 stains nucleoplasm and cytosol in A-431, U-251MG and U2OS cells. Both human locations have the Supported grade. [HPA ICC/IF record](https://www.proteinatlas.org/ENSG00000122882.xml). The grade comes from the HPA v25 subcellular location file.

```tsv
ENSG00000122882	ECD	Supported	Cytosol;Nucleoplasm				Cytosol;Nucleoplasm				Cytosol;Nucleoplasm		Cytosol (GO:0005829);Nucleoplasm (GO:0005654)
```

## UniProt subcellular location mapping

[GO external2go mapping](https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go), accessed 2026-12-25.

```
UniProtKB-SubCell:SL-0086 Cytoplasm > GO:cytoplasm ; GO:0005737
UniProtKB-SubCell:SL-0191 Nucleus > GO:nucleus ; GO:0005634
```

## Human SUGT1 nomenclature

[Reviewed UniProtKB Q9Y2Z0](https://www.uniprot.org/uniprotkb/Q9Y2Z0/entry), accessed 2026-12-25.

```
GN   Name=SUGT1 {ECO:0000312|HGNC:HGNC:16987};
CC       Name=1; Synonyms=SGT1B {ECO:0000303|PubMed:15018354}, SUGT1B
CC       Name=2; Synonyms=SGT1A, SUGT1A {ECO:0000303|PubMed:15018354};
FT                   /note="CS"
FT                   /note="SGS"
```

## ECD physical interactions

[IntAct MITAB query](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:O95905?format=tab25), accessed 2026-12-25. Columns 1, 2, 7, 9 and 14 identify the proteins, assay, publication and interaction. One example per matched GOA study and partner.

```tsv
uniprotkb:Q9NWS0	uniprotkb:O95905	psi-mi:"MI:0007"(anti tag coimmunoprecipitation)	pubmed:24656813|imex:IM-23101	intact:EBI-9823313|imex:IM-23101-26
uniprotkb:O95905	uniprotkb:Q6P2Q9	psi-mi:"MI:0007"(anti tag coimmunoprecipitation)	pubmed:28514442|doi:10.1038/nature22366|imex:IM-25778	intact:EBI-21798054|imex:IM-25778-3237
uniprotkb:Q9Y265	uniprotkb:O95905	psi-mi:"MI:0007"(anti tag coimmunoprecipitation)	pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011	intact:EBI-54898790|imex:IM-29278-20347
uniprotkb:O95905	uniprotkb:Q6P2Q9	psi-mi:"MI:0007"(anti tag coimmunoprecipitation)	pubmed:33961781|imex:IM-29278|doi:10.1016/j.cell.2021.04.011	intact:EBI-54914495|imex:IM-29278-21005
```

## GOA assignments for PMID:23935490

QuickGO annotation/downloadSearch, reference PMID:23935490 and taxon 9606, accessed 2026-12-25. The two AgBase entries carry the same partner and submission date.

```tsv
GENE PRODUCT DB	GENE PRODUCT ID	SYMBOL	QUALIFIER	GO TERM	GO ASPECT	ECO ID	GO EVIDENCE CODE	REFERENCE	WITH/FROM	TAXON ID	ASSIGNED BY	ANNOTATION EXTENSION	DATE
UniProtKB	O95905	ECD	enables	GO:0005515	F	ECO:0000353	IPI	PMID:23935490	UniProtKB:P0CE12	9606	AgBase		20150714
UniProtKB	Q9Y2Z0	SUGT1	enables	GO:0005515	F	ECO:0000353	IPI	PMID:23935490	UniProtKB:P0CE12	9606	AgBase		20150714
```
