# Leishmania major eL33 (Q4QHL3)

## Which gene products does chain g represent?

Ivens et al. identify the strain used for the reference genome. “We have sequenced the 36 chromosomes of the 32.8-megabase haploid genome of Leishmania major (Friedlin strain) and predict 911 RNA genes, 39 pseudogenes, and 8272 protein-coding genes, of which 36% can be ascribed a putative function.” Both Friedlin translations, CAJ02338.1 (LMJF_10_0070) and CAJ07960.1 (LMJF_34_2470), match Q4QHL3 and 8OVJ chain g at all 144 positions. The structure therefore identifies a shared protein sequence. It cannot distinguish the two loci. [PMID:16020728](https://pubmed.ncbi.nlm.nih.gov/16020728/) · [CAJ02338.1](https://www.ncbi.nlm.nih.gov/protein/CAJ02338.1) · [CAJ07960.1](https://www.ncbi.nlm.nih.gov/protein/CAJ07960.1)

Rajan et al. distinguish the preparations used for the structural comparison. “To understand the structural implication of Ψ512 on the ribosome, we studied the 3D structure of L. major ribosomes using cryo-EM. Intact vacant 80S ribosomes were purified from cells expressing Cas9 (PS), and from LM32Cs3H1 sKO cells and subjected to cryo-EM data collection.” 8OVJ is the parental particle. Entity 75 (author chain g, label WB) is eL33. Its modeled atoms contact LSUα, SR6 and LSUβ. The distances are our measurements from the deposited coordinates. Independently, 8A3W maps the complete Q4QHL3 sequence to entity 62, author chain g. [PMID:38722744, Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11156624/) · [8OVJ entity 75](https://data.rcsb.org/rest/v1/core/polymer_entity/8OVJ/75) · [Coordinate measurements](Q4QHL3-bioinformatics/RESULTS.md) · [8A3W SIFTS](https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/8a3w)

## Ancestral gains and donor experiments

All four PANTHER 19.0 IBA rows reach Q4QHL3 from the eukaryotic node PTN000096770 without an intervening duplication. The structural-constituent seeds span both sides of the node. The seeds for cytoplasmic translation, large-subunit membership and biogenesis lie within the opisthokonts. The source IBD records are reproduced below. [PAINT 19.0 snapshot, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/IBD.gaf) · [Gene tree placement](Q4QHL3-phylo.yaml)

```text
PANTHER	PTN000096770	PTN000096770		GO:0042273	GO_REF:0000033	IBD	SGD:S000006064|UniProtKB:P18077	P			protein	taxon:2759	20210529	GO_Central
PANTHER	PTN000096770	PTN000096770		GO:0002181	GO_REF:0000033	IBD	SGD:S000005760|SGD:S000006064|MGI:MGI:1928894	P			protein	taxon:2759	20251218	GO_Central
PANTHER	PTN000096770	PTN000096770		GO:0022625	GO_REF:0000033	IBD	MGI:MGI:1928894|PomBase:SPBC1921.01c|SGD:S000005760|SGD:S000006064|UniProtKB:P18077|RGD:628793	C			protein	taxon:2759	20251218	GO_Central
PANTHER	PTN000096770	PTN000096770		GO:0003735	GO_REF:0000033	IBD	UniProtKB:P18077|AGI_LocusCode:AT1G07070|SGD:S000006064|AGI_LocusCode:AT1G41880|AGI_LocusCode:AT3G55750|MGI:MGI:1928894|SGD:S000005760|AGI_LocusCode:AT1G74270	F			protein	taxon:2759	20250902	GO_Central
```

The human donor P18077 has an IMP annotation for GO:0042273 from Robledo et al. “We depleted HeLa cells using siRNA for several individual r-proteins of the small (RPS6, RPS7, RPS15, RPS16, RPS17, RPS19, RPS24, RPS25, RPS28) or large subunit (RPL5, RPL7, RPL11, RPL14, RPL26, RPL35a) and studied the effect on rRNA processing and ribosome production.” Farrar et al. independently report the Rpl35a depletion phenotype. “shRNA inhibition shows that Rpl35a is essential for maturation of 28S and 5.8S rRNAs, 60S subunit biogenesis, normal proliferation, and cell survival.” [PMID:18697920](https://pubmed.ncbi.nlm.nih.gov/18697920/) · [PMID:18535205](https://pubmed.ncbi.nlm.nih.gov/18535205/) · [Human donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P18077)

The yeast donor RPL33A (SGD:S000006064, P05744) carries IMP for GO:0000027, ribosomal large subunit assembly. “At 37 degrees C, rpl33a-G76R confers defects in 60S biogenesis comparable to those produced by the deletion of RPL33A (DeltaA).” Together these studies support the ancestral biogenesis role. The mature parasite structure provides no assay of how *L. major* pre-rRNA processing depends on eL33. [PMID:17548477](https://pubmed.ncbi.nlm.nih.gov/17548477/) · [Yeast donor annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=P05744)

The research provider was unavailable. Manual research covered Q4QHL3, both Friedlin loci, eL33/L35a, the primary structural and donor papers, InterPro2GO and the PAINT tree.
