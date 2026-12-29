# Mapping provenance for KT2440 uS19

The signatures below appear in the Q88QN1 annotation file. [InterPro2GO export](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR002222 Small ribosomal subunit protein uS19 > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR002222 Small ribosomal subunit protein uS19 > GO:translation ; GO:0006412
InterPro:IPR002222 Small ribosomal subunit protein uS19 > GO:ribosome ; GO:0005840
InterPro:IPR005732 Small ribosomal subunit protein uS19, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005732 Small ribosomal subunit protein uS19, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR005732 Small ribosomal subunit protein uS19, bacterial-type > GO:small ribosomal subunit ; GO:0015935
InterPro:IPR020934 Small ribosomal subunit protein uS19, conserved site > GO:RNA binding ; GO:0003723
InterPro:IPR023575 Small ribosomal subunit protein uS19, superfamily > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR023575 Small ribosomal subunit protein uS19, superfamily > GO:translation ; GO:0006412
InterPro:IPR023575 Small ribosomal subunit protein uS19, superfamily > GO:ribosome ; GO:0005840
```

UniRule UR000037413 version 42 matches the bacterial HAMAP MF_00531 profile. Its FUNCTION text names 16S RNA and the S13–S19 complex. The GO outputs are GO:0019843 and GO:0006412. [Repository rule](../../../../rules/unirule/UR000037413/UR000037413.json)

PANTHER 20 identifies PTN002275510 as P. aeruginosa PAO1 rpsS (PA4259, Q9HWD9, SF8). The June and August 2026 PAINT 19 TreeGrafter exports contain the identical line shown first below. The next two lines are the June IBD records for the structural activity and bacterial cytosolic small subunit. [Tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11880) · [June graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [August graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [June IBD export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-06-02/IBD.gaf)

```text
PTHR11880:AN660	PTHR11880:SF8  GO:0003735;GO:0022627;  PC00202;	PTN002275510
PANTHER	PTN000222938	PTN000222938		GO:0003735	GO_REF:0000033	IBD	AGI_LocusCode:AT5G63070|UniProtKB:P62841|AGI_LocusCode:AT1G04270|AGI_LocusCode:AT5G43640|MGI:MGI:98117|SGD:S000005320|AGI_LocusCode:AT5G09500|AGI_LocusCode:AT5G09490|UniProtKB:C0H5C2|FB:FBgn0034138|AGI_LocusCode:AT5G09510|RGD:62026	F			protein	taxon:	20250902	GO_Central
PANTHER	PTN008984668	PTN008984668		GO:0022627	GO_REF:0000033	IBD	UniProtKB:P0A7U3	C			protein	taxon:2	20250404	GO_Central
```

The imported GOA assembly row cites this leaf. Neither graft line includes GO:0000028. To reproduce the comparison, decompress each dated TreeGrafter export and select the tab-delimited record ending in PTN002275510.

```sh
for release in 2026-06-02 2026-08-28; do
    curl -fsSL "https://data.pantherdb.org/ftp/downloads/paint/19.0/${release}/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz" |
        gzip -dc | awk -F '\t' '$NF == "PTN002275510"'
done
```
