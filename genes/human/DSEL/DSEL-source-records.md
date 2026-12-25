# DSEL annotation sources

Retrieved 2026-12-25. The lines below retain the identifiers and outputs used to trace the electronic and pathway annotations.

## InterPro2GO

InterPro:IPR000863 Sulfotransferase domain > GO:sulfotransferase activity ; GO:0008146

Mapping release 2026-10-30. [InterPro2GO](https://ftp.ebi.ac.uk/pub/databases/interpro/current_release/interpro2go)

## UniProt ARBA

ARBA00095326, version 0. This is the rule's mainRule object. Both FunFam conditions and the primate taxon condition belong to one condition set.

```json
{"conditionSets":[{"conditions":[{"conditionValues":[{"value":"1.50.10.100:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"2.70.98.70:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"Primates","cvId":"9443"}],"type":"taxon","isNegative":false}]}],"annotations":[{"annotationType":"ANNOTATION","dbReference":{"database":"GO","id":"GO:0050651","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}}]}
```

[UniProt rule](https://rest.uniprot.org/arba/ARBA00095326)

## UniProt location mapping

```tsv
Subcellular location ID	Name	Gene Ontologies
SL-0162	Membrane	GO:0016020:membrane
```

[UniProt location record](https://rest.uniprot.org/locations/search?query=id%3ASL-0162&format=tsv&fields=id,name,gene_ontologies)

## Ensembl transfer donor

Mouse accession, GO term, evidence, reference and MGI allele, from the experimental donor annotation. The DSEL GOA row records the mouse protein and its Ensembl translation.

UniProtKB:Q0VBN2 | GO:0047757 | IMP | PMID:22496542 | MGI:5583872

[QuickGO donor annotation](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=Q0VBN2&goId=GO:0047757&goUsage=exact)

## Reactome event and catalyst

The DS-GAG biosynthesis pathway R-HSA-2022923 contains this event:

R-HSA-2022052 | DSE converts GlcA to IdoA

The event assigns catalyst activity 2022049:

chondroitin-glucuronate 5-epimerase activity of DSE,DSEL [Golgi membrane]

The defined set R-HSA-3734047 includes entity R-HSA-3734039:

DSEL [Golgi membrane]

[Pathway](https://reactome.org/ContentService/data/query/R-HSA-2022923) · [Catalyst](https://reactome.org/ContentService/data/query/2022049) · [Set members](https://reactome.org/ContentService/data/query/R-HSA-3734047)
