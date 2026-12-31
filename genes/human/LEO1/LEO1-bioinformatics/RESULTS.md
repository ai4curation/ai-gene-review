# Evidence for human LEO1 and its PANTHER family

Run these commands at the repository root with the project environment. The PANTHER lookup uses the release 19.0 database in `.cache/panther_release/`. The other lookups query their respective providers.

```sh
d=genes/human/LEO1/LEO1-bioinformatics
python "$d/family.py" > "$d/family.tsv"
python "$d/records.py" > "$d/records.tsv"
python "$d/intact.py" > genes/human/LEO1/LEO1-intact-records.tsv
python "$d/reactome.py" > genes/human/LEO1/LEO1-reactome-locations.tsv
```

The tree contains 108 SF0 sequences, three grass sequences in SF2 and three Brassica sequences in SF5. The seven seeds for complex membership belong to SF0. The gene-level PAINT placements identify the yeast seed for phosphoserine recognition.

The Human Protein Atlas gives LEO1 an enhanced ICC/IF rating. HPA040741 labels the nucleoplasm in A-431, U-251MG and U2OS cells, and the nucleolar fibrillar center in the latter two. The source table also reports HPA’s tagged-protein validation, the official InterPro and UniProt location mappings, and the curated Arabidopsis VIP4 complex-membership attribution.

Each IntAct row matches the experimental publication and the partner accession, retaining intact interaction identifiers, detection methods, taxa and complex expansions. The Reactome table counts distinct participants containing the human Q8WVC0 reference in each reaction and compartment.


## Source records and transcribed fields

The HPA-ENSG00000166477.xml cache is the complete Human Protein Atlas LEO1 XML record from https://www.proteinatlas.org/ENSG00000166477.xml. The family folder holds the Arabidopsis VIP4 record from https://rest.uniprot.org/uniprotkb/Q9FNQ0.json. In Reactome-participants.json, each key is a Reactome Content Service request URL and its value is one complete participant object from that response. Each selected object contains Q8WVC0 among its reference entities and retains Reactome’s compartment in its original display name.

The tables below record the data used to interpret the assays and count participants. IntAct records are matched on the PMID and both accessions. For each of the 15 Reactome events, the distinct Q8WVC0-containing participant count in the nucleoplasm was two. A count describes how the event was modeled. The HPA images provide independent evidence for the subunit’s location.

```yaml
transcribed_hpa_observations: |
  HPA    HPA040741    A-431    nucleoplasm
  HPA    HPA040741    U-251MG    nucleoplasm, nucleoli fibrillar center, centrosome
  HPA    HPA040741    U2OS    nucleoplasm, nucleoli fibrillar center, centrosome
transcribed_intact_interactions: |
  PMID    participant A    participant B    detection method    complex expansion    taxid A    taxid B    IntAct interaction
  15923622    Q6P1J9    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-6083137
  15923622    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-6083102
  15923622    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-6112172
  16024656    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-6083427
  16024656    Q8N7H5    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-6083494
  16024656    Q8N7H5    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-6083501
  16024656    Q8N7H5    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-6083506
  16024656    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-6083370
  16024656    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-6083407
  16024656    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-6112209
  16024656    Q8WVC0    Q6P1J9    anti tag coip    spoke expansion    9606    9606    EBI-6083389
  16024656    Q8WVC0    Q6P1J9    anti tag coip    spoke expansion    9606    9606    EBI-6112206
  16024656    Q8WVC0    Q8N7H5    anti tag coip    spoke expansion    9606    9606    EBI-6083389
  16024656    Q8WVC0    Q8N7H5    anti tag coip    spoke expansion    9606    9606    EBI-6083404
  16024656    Q8WVC0    Q8N7H5    anti tag coip    spoke expansion    9606    9606    EBI-6112206
  16630820    P35222    Q8WVC0    anti bait coip    none    9606    9606    EBI-932452
  16630820    Q8WVC0    P35222    anti bait coip    none    9606    9606    EBI-932438
  19136632    Q6P1J9    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-15750279
  19136632    Q6P1J9    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-15750325
  19410543    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2410969
  20178742    P23193    Q8WVC0    anti bait coip    spoke expansion    9606    9606    EBI-2652035
  20178742    P23193    Q8WVC0    pull down    none    9606    9606    EBI-6095449
  20178742    P23193    Q8WVC0    pull down    spoke expansion    9606    9606    EBI-2608327
  20178742    P23193    Q8WVC0    pull down    spoke expansion    9606    9606    EBI-2652076
  20178742    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-2607813
  20178742    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-2607872
  20178742    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-2652106
  20178742    Q6P1J9    Q8WVC0    molecular sieving    spoke expansion    9606    9606    EBI-2652167
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607765
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607839
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607934
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607956
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607967
  20178742    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-2607978
  20178742    Q8WVC0    Q6P1J9    anti tag coip    none    9606    9606    EBI-2608246
  20178742    Q8WVC0    Q8N7H5    anti tag coip    none    9606    9606    EBI-2608187
  24981860    Q6P1J9    Q8WVC0    tap    spoke expansion    9606    9606    EBI-25477384
  24981860    Q8N7H5    Q8WVC0    tap    spoke expansion    9606    9606    EBI-25471035
  24981860    Q8N7H5    Q8WVC0    tap    spoke expansion    9606    9606    EBI-25482127
  25416956    Q8N7H5    Q8WVC0    two hybrid prey pooling approach    none    9606    9606    EBI-10267541
  25416956    Q8N7H5    Q8WVC0    validated two hybrid    none    9606    9606    EBI-10589108
  25416956    Q8WVC0    Q8N7H5    two hybrid array    none    9606    9606    EBI-10421807
  26496610    Q6P1J9    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-11014586
  26496610    Q8WVC0    Q6P1J9    anti tag coip    spoke expansion    9606    9606    EBI-11014006
  26496610    Q8WVC0    Q8N7H5    anti tag coip    spoke expansion    9606    9606    EBI-11014006
  29774127    Q6P1J9    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-20726638
  32296183    O75764    Q8WVC0    validated two hybrid    none    9606    9606    EBI-24794893
  32296183    Q6PI77    Q8WVC0    validated two hybrid    none    9606    9606    EBI-25250234
  32296183    Q8N7H5    Q8WVC0    two hybrid array    none    9606    9606    EBI-23007863
  32296183    Q8N7H5    Q8WVC0    two hybrid array    none    9606    9606    EBI-23448462
  32296183    Q8N7H5    Q8WVC0    two hybrid prey pooling approach    none    9606    9606    EBI-23223561
  32296183    Q8N7H5    Q8WVC0    two hybrid prey pooling approach    none    9606    9606    EBI-24874757
  32296183    Q8N7H5    Q8WVC0    validated two hybrid    none    9606    9606    EBI-24405271
  32296183    Q8WVC0    O75764    two hybrid array    none    9606    9606    EBI-24193083
  32296183    Q8WVC0    O75764    two hybrid prey pooling approach    none    9606    9606    EBI-23901744
  32296183    Q8WVC0    Q6PI77    two hybrid array    none    9606    9606    EBI-22926199
  32296183    Q8WVC0    Q6PI77    two hybrid prey pooling approach    none    9606    9606    EBI-22469724
  33961781    Q6P1J9    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-54792568
  33961781    Q6P1J9    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-54950309
  33961781    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-54792580
  33961781    Q8N7H5    Q8WVC0    anti tag coip    spoke expansion    9606    9606    EBI-54964799
transcribed_reactome_counts: |
  Reactome event    human protein    physical participants    compartment    source
  R-HSA-112379    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-112379
  R-HSA-112385    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-112385
  R-HSA-112392    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-112392
  R-HSA-112395    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-112395
  R-HSA-112396    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-112396
  R-HSA-113411    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-113411
  R-HSA-113412    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-113412
  R-HSA-113413    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-113413
  R-HSA-113414    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-113414
  R-HSA-113429    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-113429
  R-HSA-3322424    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-3322424
  R-HSA-8942099    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-8942099
  R-HSA-8942101    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-8942101
  R-HSA-9921879    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-9921879
  R-HSA-9943567    UniProtKB:Q8WVC0    2    nucleoplasm    https://reactome.org/ContentService/data/participants/R-HSA-9943567
transcribed_family_placements: |
  PTHR23146:SF0    108
  PTHR23146:SF2    3    A0A287SDS3,A0A3B6KMW1,A0A3B6MWR9
  PTHR23146:SF5    3    A0A078HYW7,A0A078ICH8,M4EKL5
  GO:0003712    PANTHER:PTN000567381|SGD:S000005649
  GO:0006368    PANTHER:PTN000567381|SGD:S000005649|UniProtKB:Q8WVC0
  GO:0016593    AGI_LocusCode:AT5G61150|FB:FBgn0038773|PANTHER:PTN000567381|PomBase:SPBC13E7.08c|SGD:S000005649|UniProtKB:Q38DC5|UniProtKB:Q8WVC0|ZFIN:ZDB-GENE-040426-2435
  GO:1990269    PANTHER:PTN000567381|SGD:S000005649
  seed    UniProtKB:Q8WVC0    Q8WVC0    PTHR23146:SF0    PTN002508671
  seed    ZFIN:ZDB-GENE-040426-2435    Q6NYV9    PTHR23146:SF0    PTN000567418
  seed    FB:FBgn0038773    Q9VDP7    PTHR23146:SF0    PTN000567427
  seed    PomBase:SPBC13E7.08c    Q9P6R2    PTHR23146:SF0    PTN000567436
  seed    UniProtKB:Q38DC5    Q38DC5    PTHR23146:SF0    PTN002351418
  seed    SGD:S000005649    P38439    PTHR23146:SF0    PTN000567433
  seed    AGI_LocusCode:AT5G61150    Q9FNQ0    PTHR23146:SF0    PTN000567444
```
