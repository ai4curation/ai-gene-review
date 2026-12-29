# Pseudomonas uL13 and its RNA interface

KT2440 Q88N97 and PAO1 Q9HVY2 share 132 identities across 142 aligned positions (lengths 142 and 142).

In 7UNU the closest modeled heavy atoms of PAO1 uL13 and 23S Ribosomal RNA (chain Y) are 2.3 Å apart. Of 67 uL13 positions within 5 Å, 65 are identical in KT2440.

In 7UNU the closest modeled heavy atoms of PAO1 uL13 and 5S Ribosomal RNA (chain Z) are 25.1 Å apart. Of 0 uL13 positions within 5 Å, 0 are identical in KT2440.

Run `python check_structure.py 7UNU.cif.gz` with Biopython and SciPy. The script aligns the reviewed KT2440 sequence to chain IA in the PAO1 70S initiation complex. Distances refer to the assembled particle. [7UNU coordinates](https://files.rcsb.org/download/7UNU.cif.gz)

In KT2440 RefSeq NC_002947.4, rplM (PP_RS06805, PP_1315, 1503198–1503626) and rpsI (PP_RS06810, PP_1316, 1503641–1504033) lie on the plus strand, separated by 14 bp. Gene order supports comparison with the E. coli operon. It does not establish conservation of the five-hairpin binding site at the rplM translation start. [RefSeq NC_002947.4](https://www.ncbi.nlm.nih.gov/nuccore/NC_002947.4?from=1503198&to=1504033)

## Mapping provenance

The PAINT 19.0 export reports a repression gain at the family root using E. coli P0AA10 and eukaryotic donors. A separate bacterial gain identifies the cytosolic large subunit. The graft contains repression but does not list mRNA binding in this release. The combined July GOA row also names ARBA00028398, whose FunFam input matches Q88N97. These identifiers document how annotations were propagated. [PAINT release](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/) · [Family tree](https://pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11545)

Path: PTN000166701 → PTN000166868 → PTN000166879 → PTN000166882 → PTN002264953

```text
PTHR11545:AN791	PTHR11545:SF2  GO:0003735;GO:0005840;GO:0017148;GO:0022625;  PC00202;	PTN002264953
PANTHER	PTN000166701	PTN000166701		GO:0017148	GO_REF:0000033	IBD	UniProtKB:P40429|UniProtKB:P0AA10|MGI:MGI:1351455	P			protein	taxon:	20200807	GO_Central
PANTHER	PTN000166701	PTN000166701		GO:0003735	GO_REF:0000033	IBD	MGI:MGI:1351455|FB:FBgn0037351|SGD:S000005676|UniProtKB:P40429|AGI_LocusCode:AT3G24830|AGI_LocusCode:AT5G48760|AGI_LocusCode:AT4G13170	F			protein	taxon:	20250902	GO_Central
PANTHER	PTN000166701	PTN000166701		GO:0005840	GO_REF:0000033	IBD	MGI:MGI:1351455|UniProtKB:P0AA10|FB:FBgn0037351|SGD:S000005013|UniProtKB:P40429|PomBase:SPAC23A1.11|MGI:MGI:2137218|RGD:628697|SGD:S000005676|UniProtKB:Q9BYD1|UniProtKB:Q580D5|SGD:S000001395	C			protein	taxon:	20250902	GO_Central
PANTHER	PTN000166868	PTN000166868		GO:0022625	GO_REF:0000033	IBD	UniProtKB:P0AA10	C			protein	taxon:2	20170228	GO_Central
```

InterPro2GO entries in `rules/arba/_interpro2go.txt`

```text
InterPro:IPR005822 Large ribosomal subunit protein uL13 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005822 Large ribosomal subunit protein uL13 > GO:translation ; GO:0006412
InterPro:IPR005822 Large ribosomal subunit protein uL13 > GO:ribosome ; GO:0005840
InterPro:IPR005823 Large ribosomal subunit protein uL13, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005823 Large ribosomal subunit protein uL13, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005823 Large ribosomal subunit protein uL13, bacterial-type > GO:ribosome ; GO:0005840
InterPro:IPR023563 Large ribosomal subunit protein uL13, conserved site > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR023563 Large ribosomal subunit protein uL13, conserved site > GO:translation ; GO:0006412
InterPro:IPR023563 Large ribosomal subunit protein uL13, conserved site > GO:ribosome ; GO:0005840
InterPro:IPR036899 Large ribosomal subunit protein uL13 superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR036899 Large ribosomal subunit protein uL13 superfamily > GO:translation ; GO:0006412
InterPro:IPR036899 Large ribosomal subunit protein uL13 superfamily > GO:ribosome ; GO:0005840
```

[ARBA input](https://rest.uniprot.org/arba/ARBA00028398) and [UniRule GO mapping](https://rest.uniprot.org/unirule/UR000102022)

```jsonl
{"conditions":[{"conditionValues":[{"value":"3.90.1180.10:FF:000001"}],"type":"FunFam id","isNegative":false}]}
{"database":"GO","id":"GO:0006412","properties":[{"key":"GoTerm","value":"-"},{"key":"GoEvidenceType","value":":-"}]}
```

## Assembly comparators

QuickGO exact GO:0000027 annotations are present for E. coli uL2 (P60422) and bL33 (P0A7N9), and absent for uL4 (P60723) and uL13 (P0AA10). Thus GO permits an assembly role for structural proteins, but membership alone does not warrant it. Query `annotation/search` with `goUsage=exact`, each accession as `geneProductId` and each term as `goId`. GO:0003735 returned positive results for all four controls. The following counts were returned on 2026-12-27.

```text
GO:0000027 P0AA10: 0 exact annotations
GO:0000027 P60723: 0 exact annotations
GO:0000027 P60422: 1 exact annotations
GO:0000027 P0A7N9: 1 exact annotations
GO:0003735 P0AA10: 2 exact annotations
GO:0003735 P60723: 2 exact annotations
GO:0003735 P60422: 3 exact annotations
GO:0003735 P0A7N9: 3 exact annotations
```

## Donor GO annotations

QuickGO counts checked on 2026-12-27. The publications establish the activities on the orthologs. The review records the missing donor annotations before proposing transfer.

| Donor | GO term | Query | Exact / descendant-inclusive hits |
| --- | --- | --- | ---: |
| UniProtKB:P0AA10 | GO:0000027 | [exact](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0AA10&goId=GO%3A0000027&goUsage=exact&limit=1) / [descendants](https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=P0AA10&goId=GO%3A0000027&goUsage=descendants&limit=1) | 0 / 0 |
