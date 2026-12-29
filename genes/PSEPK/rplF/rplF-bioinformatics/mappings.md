# uL6 electronic annotation sources

The [InterPro2GO records](../../../../rules/arba/_interpro2go.txt) distinguish family and domain signatures.

```text
InterPro:IPR000702 Large ribosomal subunit protein uL6-like > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR000702 Large ribosomal subunit protein uL6-like > GO:rRNA binding ; GO:0019843
InterPro:IPR000702 Large ribosomal subunit protein uL6-like > GO:translation ; GO:0006412
InterPro:IPR000702 Large ribosomal subunit protein uL6-like > GO:ribosome ; GO:0005840
InterPro:IPR002358 Large ribosomal subunit protein uL6, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002358 Large ribosomal subunit protein uL6, conserved site > GO:translation ; GO:0006412
InterPro:IPR002358 Large ribosomal subunit protein uL6, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR019906 Large ribosomal subunit protein uL6, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR019906 Large ribosomal subunit protein uL6, bacterial-type > GO:rRNA binding ; GO:0019843
InterPro:IPR019906 Large ribosomal subunit protein uL6, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR019906 Large ribosomal subunit protein uL6, bacterial-type > GO:ribosome ; GO:0005840
InterPro:IPR020040 Large ribosomal subunit protein uL6, alpha-beta domain > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR020040 Large ribosomal subunit protein uL6, alpha-beta domain > GO:rRNA binding ; GO:0019843
InterPro:IPR020040 Large ribosomal subunit protein uL6, alpha-beta domain > GO:translation ; GO:0006412
InterPro:IPR020040 Large ribosomal subunit protein uL6, alpha-beta domain > GO:ribosome ; GO:0005840
InterPro:IPR036789 Large ribosomal subunit protein uL6-like, alpha-beta domain superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036789 Large ribosomal subunit protein uL6-like, alpha-beta domain superfamily > GO:rRNA binding ; GO:0019843
InterPro:IPR036789 Large ribosomal subunit protein uL6-like, alpha-beta domain superfamily > GO:translation ; GO:0006412
InterPro:IPR036789 Large ribosomal subunit protein uL6-like, alpha-beta domain superfamily > GO:ribosome ; GO:0005840
```

[UniRule UR000102013](https://rest.uniprot.org/unirule/UR000102013), version 22, matches bacterial nonfragments with MF_01365_B.

```json
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"database":"GO","id":"GO:0019843","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
{"texts": [{"value": "This protein binds to the 23S rRNA, and is important in its secondary structure. It is located near the subunit interface in the base of the L7/L12 stalk, and near the tRNA binding site of the peptidyltransferase center"}], "commentType": "FUNCTION"}
```

The same pair of FunFams on Q88QM0 satisfies a condition set in each of [ARBA00028406](https://rest.uniprot.org/arba/ARBA00028406) and [ARBA00028423](https://rest.uniprot.org/arba/ARBA00028423).

```json
{"conditions":[{"conditionValues":[{"value":"3.90.930.12:FF:000001"}],"type":"FunFam id","isNegative":false},{"conditionValues":[{"value":"3.90.930.12:FF:000002"}],"type":"FunFam id","isNegative":false}]}
```

The [PAINT graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) assigns all three imported terms to the PAO1 rplF leaf PA4248, Q9HWF0. Its [PANTHER tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11655) follows PTN000183645 → PTN000183776 → PTN000183787 → PTN000183790 → PTN002268289. The family root carries the structural-constituent and cytoplasmic-translation IBDs, and the bacterial IBD for cytosolic large subunit is seeded from E. coli uL6. [IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf)

```text
PTHR11655:AN700	PTHR11655:SF14  GO:0002181;GO:0003735;GO:0022625;  PC00202;	PTN002268289
PANTHER	PTN000183776	PTN000183776		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0AG55	C			protein	taxon:2	20170228	GO_Central
PANTHER	PTN000183645	PTN000183645		GO:0003735	GO_REF:0000033	IBD	AGI_LocusCode:AT1G05190|FB:FBgn0015756|SGD:S000005011|UniProtKB:P32969|AGI_LocusCode:AT4G10450|SGD:S000001190|MGI:MGI:1298373|UniProtKB:P0AG55|AGI_LocusCode:AT1G33120|SGD:S000003115	F			protein	taxon:	20250902	GO_Central
PANTHER	PTN000183645	PTN000183645		GO:0002181	GO_REF:0000033	IBD	SGD:S000003115|SGD:S000005011|MGI:MGI:1298373	P			protein	taxon:	20251218	GO_Central
```
