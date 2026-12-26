# Sources for Naf1 recruitment and Gar1 exchange

## Iowa II protein records

UniProtKB records retrieved on 25 December 2026. Each excerpt preserves the entry version, locus and family assignments.

### [Q5CWA6](https://rest.uniprot.org/uniprotkb/Q5CWA6.txt)

```text
DT   04-NOV-2026, entry version 64.
GN   ORFNames=cgd8_1060 {ECO:0000313|EMBL:EAK89670.1};
DR   InterPro; IPR040309; Naf1.
DR   PANTHER; PTHR31633:SF1; H_ACA RIBONUCLEOPROTEIN COMPLEX NON-CORE SUBUNIT NAF1; 1.
```

### [Q5CU83](https://rest.uniprot.org/uniprotkb/Q5CU83.txt)

```text
DT   04-NOV-2026, entry version 91.
GN   ORFNames=cgd3_3850 {ECO:0000313|EMBL:EAK89243.1};
DR   PANTHER; PTHR23127:SF0; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT DKC1; 1.
```

### [Q5CRR6](https://rest.uniprot.org/uniprotkb/Q5CRR6.txt)

```text
DT   04-NOV-2026, entry version 88.
GN   ORFNames=cgd5_1760 {ECO:0000313|EMBL:EAK88081.1};
DR   PANTHER; PTHR23237:SF6; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT 1; 1.
DR   PANTHER; PTHR23237; NUCLEOLAR PROTEIN FAMILY A MEMBER 1 SNORNP PROTEIN GAR1; 1.
```

## Human and budding yeast exemplars

UniProtKB records retrieved on 25 December 2026.

### [Q96HR8](https://rest.uniprot.org/uniprotkb/Q96HR8.txt)

```text
ID   NAF1_HUMAN              Reviewed;         494 AA.
DT   04-NOV-2026, entry version 169.
GN   Name=NAF1;
DR   PANTHER; PTHR31633:SF1; H_ACA RIBONUCLEOPROTEIN COMPLEX NON-CORE SUBUNIT NAF1; 1.
```

### [P33322](https://rest.uniprot.org/uniprotkb/P33322.txt)

```text
ID   CBF5_YEAST              Reviewed;         483 AA.
DT   04-NOV-2026, entry version 224.
GN   Name=CBF5; OrderedLocusNames=YLR175W; ORFNames=L9470.11;
DR   PANTHER; PTHR23127:SF0; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT DKC1; 1.
```

### [P28007](https://rest.uniprot.org/uniprotkb/P28007.txt)

```text
ID   GAR1_YEAST              Reviewed;         205 AA.
DT   04-NOV-2026, entry version 203.
GN   Name=GAR1 {ECO:0000303|PubMed:1531632}; OrderedLocusNames=YHR089C;
DR   PANTHER; PTHR23237:SF6; H_ACA RIBONUCLEOPROTEIN COMPLEX SUBUNIT 1; 1.
```

## Naf1 assembly mapping

Node PTN001269939 in the [PAINT ancestral GAF, release 19.0 (2026-08-28)](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf). Retrieved on 25 December 2026. GAF columns 1–15. Columns 16 and 17 are empty.

```text
PANTHER	PTN001269939	PTN001269939		GO:0000493	GO_REF:0000033	IBD	SGD:S000005068	P			protein	taxon:2759	20181025	GO_Central
```

### Target annotation and tree placement

The [QuickGO export](https://www.ebi.ac.uk/QuickGO/services/annotation/downloadSearch?geneProductId=UniProtKB%3AQ5CWA6&goId=GO%3A0000493&goUsage=exact) records a single combined IEA for Iowa II Q5CWA6. Its WITH/FROM field gives both contributors. This row documents the transfer.

```text
GENE PRODUCT DB	GENE PRODUCT ID	SYMBOL	QUALIFIER	GO TERM	GO ASPECT	ECO ID	GO EVIDENCE CODE	REFERENCE	WITH/FROM	TAXON ID	ASSIGNED BY	ANNOTATION EXTENSION	DATE
UniProtKB	Q5CWA6	cgd8_1060	involved_in	GO:0000493	P	ECO:0000501	IEA	GO_REF:0000120	InterPro:IPR040309|PANTHER:PTN001269939	353152	UniProt		20260727
```

The [PTHR31633 reference tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR31633) places PTN001269939 at the eukaryotic root in PTHR31633:SF1. Q5CWA6 carries that subfamily in UniProtKB. The [TreeGrafter release of 15 December 2026](https://data.pantherdb.org/ftp/downloads/paint/20.0/2026-12-15/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) lists GO:0000493 at the same node. Q5CWA6 has no terminal leaf in the reference tree. Its link to the node is the electronic transfer recorded by QuickGO.

```text
"sf_id": "PTHR31633:SF1",
        "persistent_id": "PTN001269939",
```

```text
PTHR31633:AN0	PTHR31633:SF1  GO:0000493;GO:0003723;GO:0005732;GO:0042254;  	PTN001269939
```

The [SGD locus record](https://www.yeastgenome.org/backend/locus/S000005068) resolves the IBD seed to budding yeast NAF1 (YNL124W, UniProtKB P53919). The corresponding PTHR31633 tree leaf is PTN000780669. Database records checked on 25 December 2026.

```text
"format_name": "YNL124W", "gene_name": "NAF1"
"sgdid": "S000005068", "uniprot_id": "P53919"
"node_name": "YEAST|SGD=S000005068|UniProtKB=P53919",
```

## Search for direct Iowa II evidence

Europe PMC title and abstract search.

```text
(TITLE_ABS:"cgd8_1060" OR TITLE_ABS:"cgd3_3850" OR TITLE_ABS:"cgd5_1760" OR TITLE_ABS:"Q5CWA6" OR TITLE_ABS:"Q5CU83" OR TITLE_ABS:"Q5CRR6") OR (TITLE_ABS:Cryptosporidium AND (TITLE_ABS:Naf1 OR TITLE_ABS:Gar1 OR TITLE_ABS:dyskerin OR TITLE_ABS:Cbf5))
```

The locus, accession and protein-name search returned zero records on 25 December 2026.
