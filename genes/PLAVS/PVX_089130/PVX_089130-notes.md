# PVX_089130 | Dre2 (anamorsin)

A5K5K4 is the 242-residue Dre2 homolog from *Plasmodium vivax* Salvador I (UniProt entry version 77, sequence version 1). It has six electronic GO annotations. UniProt cites the genome paper for the sequence. “We sequenced the genome of P. vivax to shed light on its distinctive biological features, and as a means to drive development of new drugs and vaccines.” [PMID:18843361](https://pubmed.ncbi.nlm.nih.gov/18843361/) · [Sal-1 entry](PVX_089130-uniprot.txt)

## What was measured in Plasmodium

Bub et al. distinguish the constructs. “In the present study, to further explore the interaction between artemisinin and Dre2, we have expressed the Dre2 protein of both P. falciparum and P. vivax in E. coli.” Their iron measurement was at the level of a pellet. “The opaque brown colour of the IPTG induced recombinant Plasmodium Dre2 bacterial pellet, suggested iron accumulation as confirmed by the ICP-OES analysis.” The abstract does not identify the *P. vivax* isolate or determine the nuclearity of a cofactor bound to purified PvDre2. It identifies the ortholog used for the ligand measurements explicitly. “The interaction between DHA and PfDre2 was later demonstrated by CETSA and microscale thermophoresis.” Those assays provide no basis for a drug-binding annotation on Sal-1 Dre2. [PMID:36990255](https://pubmed.ncbi.nlm.nih.gov/36990255/)

## Cluster binding and electron donation

The Sal-1 sequence preserves all four cysteines at the second ligand site. Only three align at the first. The missing correspondence at yeast C252 also accounts for why a transfer based solely on family membership is questionable. The yeast reference sites were mapped with EPR. “Although the C311A mutant lacked both signals, our data clearly suggest that the [2Fe-2S] cluster is ligated to Cys252, Cys263, Cys266 and Cys268, whereas the [4Fe-4S] cluster is ligated to Cys311, Cys314, Cys322 and Cys325.” In contrast, the human study found that “We found that the protein binds two [2Fe-2S] clusters at both its cysteine-rich motifs.” Neither result specifies the Sal-1 site B cluster. [PMID:27672211](https://pubmed.ncbi.nlm.nih.gov/27672211/) · [PMID:33852169](https://pubmed.ncbi.nlm.nih.gov/33852169/) · [Residue comparison](PVX_089130-bioinformatics/RESULTS.md)

The yeast and human pathway assignments rest on biochemical evidence. “Electrons are transferred from NADPH via the FAD- and FMN-containing Tah18 to the Fe-S clusters of Dre2.” “The pathway is conserved in eukaryotes, as human Ndor1-Ciapin1 proteins can functionally replace yeast Tah18-Dre2.” The human NUBP1 assay narrows the relevant site. “We also showed that only one of the two [2Fe-2S] clusters bound to anamorsin, that is, that bound to the CX8 CX2 CXC motif, provides the electrons required to form the [4Fe-4S]2+ cluster.” Sal-1 family membership, the conserved second cluster site and the recombinant iron result support an assembly role. Whether the parasite protein donates electrons with a different ligand arrangement remains open. [PMID:20802492](https://pubmed.ncbi.nlm.nih.gov/20802492/) · [PMID:36916754](https://pubmed.ncbi.nlm.nih.gov/36916754/)

## Cytosol and the mitochondrial intermembrane space

Hodgson et al. distinguished individual CIA proteins in *Toxoplasma gondii*. Their abstract says “Here, we undertake a comprehensive analysis of the CIA pathway in T. gondii parasites.” The deposited Figure 1 legend identifies Dre2-HA in panel H, the mitochondrial marker TgTom40 and the cytosolic interpretation in panel M (“Dre2 in the cytosol”). This supports a cytosolic pool by orthology. [PMID:41289326](https://pubmed.ncbi.nlm.nih.gov/41289326/) · [Figure 1H,M](https://doi.org/10.1371/journal.pbio.3003520.g001)

An early yeast study reported “The Dre2 protein with triple hemagglutinin tag was located in the cytoplasm and in the mitochondrial intermembrane space.” [PMID:18625724](https://pubmed.ncbi.nlm.nih.gov/18625724/)

A later yeast study resolved a surface-associated pool. “A large fraction of Dre2 bound to the cytosolic side of the outer membrane of mitochondria.” In the human study, “Hence, anamorsin is the first identified Fe/S protein imported into the IMS, raising the possibility that it plays a role in cytosolic Fe/S cluster biogenesis also once trapped in the IMS.” The two Sal-1 electronic sources for the intermembrane-space row trace to the same HAMAP prediction. Neither the cysteine motifs nor the recombinant bacterial experiment establish import into that compartment in Sal-1. [PMID:28357226](https://pubmed.ncbi.nlm.nih.gov/28357226/) · [PMID:21700214](https://pubmed.ncbi.nlm.nih.gov/21700214/) · [HAMAP MF_03115](https://hamap.expasy.org/rule/MF_03115.txt)

## PANTHER and PAINT

The QuickGO rows with a PANTHER WITH/FROM are combined-method IEAs. The TreeGrafter export assigns cytoplasm and iron-sulfur cluster assembly to PTN000998528, the *P. falciparum* 3D7 Dre2 leaf. Both terms have IBD assertions on its eukaryotic ancestor PTN000328118. A5K5K4 belongs to PTHR13273:SF14 but lacks a PANTHER 19 reference-tree leaf. If Sal-1 enters the reference set, the process gain is a candidate PAINT transfer. The ancestor's cytoplasm term is less specific than the ortholog evidence for cytosol. [Node records](../../../interpro/panther/PTHR13273/PTHR13273-paint.tsv) · [Family entries](../../../interpro/panther/PTHR13273/PTHR13273-entries.csv)

The sequence and donor comparison uses the deposited Sal-1 UniProt record, the PANTHER 19.0 SQLite release and the 2026-08-28 TreeGrafter export. From the repository root, run the following with the two release files on disk. [TreeGrafter export](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)

```sh
uv run python genes/PLAVS/PVX_089130/PVX_089130-bioinformatics/check_dre2.py \
  /path/to/PANTHER19.0.sqlite /path/to/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz
```

Europe PMC returned the recombinant Dre2 study for `(TITLE_ABS:"Plasmodium" AND (TITLE_ABS:Dre2 OR TITLE_ABS:anamorsin)) OR PVX_089130 OR A5K5K4` on 2026-12-26. Falcon and its Perplexity fallback lacked credentials. The evidence above comes from the primary papers and the deposited figure.

## Alignment to the human electron donor

Bargagna et al. assign electron donation in the reconstituted human NUBP1 reaction to anamorsin's first cluster site. In a three-protein alignment, Sal-1 retains the last three cysteines of that site and all four cysteines of site B. Human C237 and yeast C252 align to Sal-1 D161 in the multiple alignment and to a gap in the optimal pairwise local alignments. The methods agree that the canonical first ligand is missing, while its precise counterpart is uncertain. The recombinant Plasmodium iron measurement does not identify an electron-donating site. [Human reconstitution](https://pubmed.ncbi.nlm.nih.gov/36916754/) · [Plasmodium iron measurement](https://pubmed.ncbi.nlm.nih.gov/36990255/) · [Alignment, positions and reproducibility](PVX_089130-bioinformatics/LIGAND_SITES.md)
