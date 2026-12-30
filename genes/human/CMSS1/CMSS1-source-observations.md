# CMSS1 source observations

## Human mRNA interactome tables

PMID:22658674, Table S1, worksheet “HeLa mRNA interactome.txt”, Excel row 773. Workbook SHA-256 `5597b8c3690f652d31f419df9e0c4866d08ab8680526425f9768bfb53bc83a3b`. [Publisher spreadsheet](https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls)


PMID:22681889, Table S1, worksheet “identified proteins”, Excel row 540. Workbook SHA-256 `9a41f6a82fb688fa3bd3437030c9ea6be460e2eafb85b532babb331fe577553e`. [Publisher spreadsheet](https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls)


## Subcellular staining

HPA042820 is the sole antibody listed for human CMSS1 immunofluorescence in HPA v26. The ICC/IF assay has Approved validation. The following per-cell-line entries apply to that antibody. [HPA record](https://www.proteinatlas.org/ENSG00000184220.xml)

```xml
<verification type="validation">approved</verification>
<cellLine organ="Skin" cellosaurusID="CVCL_0037">A-431</cellLine>
<location GOId="GO:0005654">nucleoplasm</location>
<location GOId="GO:0005730">nucleoli</location>
<location GOId="GO:0005739">mitochondria</location>
<cellLine organ="Brain" cellosaurusID="CVCL_0021">U-251MG</cellLine>
<location GOId="GO:0005654">nucleoplasm</location>
<location GOId="GO:0031965">nuclear membrane</location>
<location GOId="GO:0005730">nucleoli</location>
<location GOId="GO:0005739">mitochondria</location>
<cellLine organ="Mesenchymal" cellosaurusID="CVCL_0042">U2OS</cellLine>
<location GOId="GO:0005654">nucleoplasm</location>
<location GOId="GO:0005730">nucleoli</location>
```

## Budding yeast PAINT seed

UniProtKB Q07897 cites PMID:11787774 for the following qualified statement. [Reviewed yeast Cms1 record](https://www.uniprot.org/uniprotkb/Q07897/entry)

```text
FUNCTION: May play a role in the regulation of DNA replication and cell cycle control. {ECO:0000269|PubMed:11787774}.
DR   SGD; S000003993; CMS1.
```

## Reference tree survey

The PANTHER 19.0 reference tree contains 95 UniProt accessions at its tips. A QuickGO annotation/search for each accession using evidenceCode=ECO:0000269 and evidenceCodeUsage=descendants returned exact-accession experimental annotations for human Q9BQ75 and yeast Q07897 only. Neither returned GO:0006260. This measures database coverage of the reference tree. The more recent yeast pre-rRNA study supplies additional experimental evidence.
