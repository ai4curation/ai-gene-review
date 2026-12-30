# Provenance of the KT2440 uS3 mappings

The five InterPro signatures in the imported rows have these outputs. [InterPro2GO](../../../../rules/arba/_interpro2go.txt)

```text
InterPro:IPR001351 Small ribosomal subunit protein uS3, C-terminal > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR001351 Small ribosomal subunit protein uS3, C-terminal > GO:translation ; GO:0006412
InterPro:IPR004044 K Homology domain, type 2 > GO:RNA binding ; GO:0003723
InterPro:IPR004087 K Homology domain > GO:nucleic acid binding ; GO:0003676
InterPro:IPR005704 Small ribosomal subunit protein uS3, bacterial-type > GO:structural constituent of ribosome ; GO:0003735
InterPro:IPR005704 Small ribosomal subunit protein uS3, bacterial-type > GO:translation ; GO:0006412
InterPro:IPR009019 K homology domain superfamily, prokaryotic type > GO:RNA binding ; GO:0003723
```

The live UR000068809 record (version 33, modified 2026-07-20) includes the conditional rules below. The repository copy (version 41, dated 2025-05-18) contains only the main rule. The dates and version numbers are reported as returned by the two sources. The uS3 target Q88QM9 matches MF_01309_B and PS50823. [UniRule JSON](https://rest.uniprot.org/unirule/UR000068809.json) · [Repository copy](../../../../rules/unirule/UR000068809/UR000068809.json)

```text
mainRule: MF_01309_B + Bacteria, nonfragment (matched condition set) → GO:0006412
otherRules: Bacteria → GO:0003729
otherRules: PS50823 → GO:0019843
```

PAINT places the PAO1 rpsC leaf (PA4257, Q9HWE1) in SF19. The August 2026 TreeGrafter line includes both the structural and the cytosolic small-subunit terms. Each has an ancestral IBD at PTN000205057 with an E. coli uS3 seed. The tree path to the leaf passes through PTN000205167, PTN000205178 and PTN000205181. [Tree](https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family=PTHR11760) · [Graft export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz) · [IBD table](../../../../interpro/panther/PTHR11760/PTHR11760-paint.tsv)

```text
PTHR11760:AN634	PTHR11760:SF19  GO:0003735;GO:0022627;  PC00202;	PTN002272469
family	node	go_id	aspect	evidence	negated	seeds	taxon	date
PTHR11760	PTN000205057	GO:0022627	C	IBD	false	MGI:MGI:1350917|PomBase:SPBC16G5.14c|RGD:619888|SGD:S000005122|UniProtKB:P0A7V3|UniProtKB:P23396|UniProtKB:Q0Z8U2|UniProtKB:Q8IKH8	taxon:	20250411
PTHR11760	PTN000205057	GO:0003735	F	IBD	false	AGI_LocusCode:AT2G31610|AGI_LocusCode:AT3G53870|AGI_LocusCode:AT5G35530|FB:FBgn0002622|MGI:MGI:1350917|SGD:S000005122|UniProtKB:P0A7V3|UniProtKB:P23396|UniProtKB:Q8IKH8	taxon:	20250902
```
