# CCDC184 source records

Retrieved 2026-12-27.

## Human Protein Atlas, v25

https://www.proteinatlas.org/ENSG00000177875.xml

```text
<antibody id="HPA041715" releaseVersion="11.0" releaseDate="2013-03-11" RRID="AB_2677634" clonality="pAb">
<verification type="reliability">approved</verification>
<summary><![CDATA[Localized to the cytosol and mitochondria.]]></summary>
Immunofluorescent staining of human cell line U2OS shows localization to mitochondria.
<cellLine organ="Lung" cellosaurusID="CVCL_0023">A-549</cellLine>
<location GOId="GO:0005829" singleCellVariationIntensity="true">cytosol</location>
<cellLine organ="Mesenchymal" cellosaurusID="CVCL_0042">U2OS</cellLine>
<location GOId="GO:0005739">mitochondria</location>
```

## LIFEdb fusion-protein localization method

https://geneontology.org/GO_REF/0000054.html

GO Cellular Component terms are manually assigned by curators studying fluorescence microscope images of cells labelled with GFP-fused cDNAs.

## IntAct, human validated two-hybrid pairs

https://www.ebi.ac.uk/intact/search?query=Q52MB2

Selected PSI-MITAB columns identify both accessions, detection method, publication and interaction record.

```text
uniprotkb:Q52MB2	uniprotkb:O75558	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559750|imex:IM-23318-36196
uniprotkb:Q52MB2	uniprotkb:O00463	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559740|imex:IM-23318-36195
uniprotkb:O95872	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559760|imex:IM-23318-36197
uniprotkb:Q52MB2	uniprotkb:P32969	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559780|imex:IM-23318-36199
uniprotkb:Q52MB2	uniprotkb:Q13526	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559790|imex:IM-23318-36200
uniprotkb:Q52MB2	uniprotkb:P30039	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559770|imex:IM-23318-36198
uniprotkb:Q96HA8	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559800|imex:IM-23318-36201
uniprotkb:Q96KQ4	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	imex:IM-23318|pubmed:25416956	intact:EBI-10559810|imex:IM-23318-36202
uniprotkb:P32969	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24461392|imex:IM-25472-129205
uniprotkb:P30039	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24293662|imex:IM-25472-112632
uniprotkb:Q49AR9	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24543691|imex:IM-25472-136607
uniprotkb:Q13526	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24359093|imex:IM-25472-118405
uniprotkb:Q13114	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24369866|imex:IM-25472-120752
uniprotkb:O00463	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24376946|imex:IM-25472-121375
uniprotkb:O75558	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24376658|imex:IM-25472-121349
uniprotkb:O95872	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24442411|imex:IM-25472-127537
uniprotkb:Q14005-2	uniprotkb:Q52MB2	psi-mi:"MI:1356"(validated two hybrid)	pubmed:32296183|imex:IM-25472	intact:EBI-24403332|imex:IM-25472-123696
```

## HPA export criteria and a single-antibody comparator

[GO_REF:0000052](https://geneontology.org/GO_REF/0000052.html) restricts export to locations with literature support. Its description of the export grade reads “Supportive - Subcellular localization supported by literature.”

[CCDC167 HPA record](https://www.proteinatlas.org/ENSG00000198937.xml). CCDC167 (Q9P0B6): HPA045215, Approved. Immunofluorescent staining of human cell line U2OS shows localization to cytosol and actin filaments. A-431 and U-251MG also show cytosol with this reagent.

QuickGO returned zero HPA GO_REF:0000052 annotations for CCDC184 (Q52MB2) and CCDC167 (Q9P0B6). The same query returned one HPA nucleoplasm IDA for CCDC106 (Q9BWC9). Queries used assignedBy=HPA, reference=GO_REF:0000052 and the exact UniProt accession on 2026-12-27. The absence of an export is consistent with the published filter. No accession-specific exclusion reason is supplied.

## Mitochondrial inventory

[Human MitoCarta3.0](https://personal.broadinstitute.org/scalvo/MitoCarta3.0/human.mitocarta3.0.html). The human MitoCarta3.0 inventory contains 1,136 genes. A search of its symbols, aliases and identifiers found NDUFS1 and no match for CCDC184, C12orf68 or Q52MB2.

## Screen partner identifiers

The [UniProt P32969 record](https://www.uniprot.org/uniprotkb/P32969/entry) lists RPL9 first and links HGNC:10369 to that symbol. It also lists RPL9P7, RPL9P8 and RPL9P9 gene names. The binary assay identifies the accession and cannot resolve its locus of origin.

```text
DE   RecName: Full=Large ribosomal subunit protein uL6 {ECO:0000303|PubMed:24524803};
GN   Name=RPL9; ORFNames=OK/SW-cl.103;
DR   AGR; HGNC:10369; -.
```

The [IL16 record](https://www.uniprot.org/uniprotkb/Q14005/entry) identifies the isoform in the IntAct pair. UniProt describes maturation of isoform 2 as probable.

```text
IsoId=Q14005-2; Sequence=VSP_037459;
Produced by alternative splicing of isoform
CC       1. Is probably proteolytically processed to yield IL-16. {ECO:0000305}.
```
