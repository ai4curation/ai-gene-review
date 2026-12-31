---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MYT1L
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: Q9UL68
self_evaluation_pairwise: win
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for MYT1L (human)

## Current model (mechanistic narrative)

MYT1L is a neuron-specific CCHHC zinc-finger transcription factor that establishes and maintains neuronal identity by directly repressing non-neuronal somatic lineage programs while it drives cells toward and through neuronal differentiation [PMID:28379941, PMID:29453933]. Its principal repressive output is mediated by recruitment of a Sin3 histone deacetylase complex: a conserved N-terminal segment binds the canonical hydrophobic cleft of the Sin3 PAH1 domain, and in vivo MYT1L co-occupies chromatin with HDAC2 and SIN3B to limit histone acetylation at target loci [PMID:28379941, PMID:32391601, PMID:37100461]. MYT1L binds preferentially within open chromatin, and its loss has distinct consequences at promoters versus enhancers—increasing H3K4me3 and H3K27ac at promoters and opening neurogenic enhancers—thereby derepressing earlier neuronal and deep-layer programs including Bcl11b and pathways such as Notch/Hes1 and WNT [PMID:28379941, PMID:37100461, PMID:36782060]. At consensus binding sites MYT1L can also activate transcription through a poorly conserved N-terminal activation domain, distinguishing it from its paralog Myt1 [PMID:29291346]. Loss of MYT1L causes precocious neuronal differentiation, microcephaly, failure of transcriptional and chromatin maturation, and disrupted cortical neuron proportions, with repressive activity being more dosage-sensitive than activating activity [PMID:34614421, PMID:39604385, PMID:40020682]; among the derepressed targets, the sodium channel SCN5A drives neuronal hyperactivity that is reversible by sodium-channel blockade [PMID:36782060]. These findings define MYT1L haploinsufficiency as the basis of a neurodevelopmental syndrome [PMID:34614421, PMID:39604385].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0060089 molecular transducer activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1266738 Developmental Biology, R-HSA-4839726 Chromatin organization
- **partners:** SIN3B, HDAC2
- **complexes:** Sin3L/Rpd3L histone deacetylase complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | The first histidine of the non-classical CCHHC zinc finger domains of NZF-1 (MYT1L) is involved in a functionally important hydrogen bonding interaction that contributes to DNA recognition, as established by mutagenesis combined with metal coordination and DNA binding studies. | PMID:24820620 | Molecular bioSystems |
| 2017 | High | Myt1l exerts its pro-neuronal function by directly repressing many different somatic lineage programs (all except the neuronal program). The repressive function is mediated via recruitment of a complex containing Sin3b through binding to a previously uncharacterized N-terminal domain of Myt1l. Genomic binding sites of Myt1l are similar in neurons and fibroblasts and are preferentially in open chromatin. The Notch signalling pathway (including Hes1) is repressed by Myt1l, and acute knockdown in the developing mouse brain mimicked a Notch gain-of-function phenotype. | PMID:28379941 | Nature |
| 2018 | Medium | When targeted to DNA via multiple copies of the consensus Myt1/Myt1l binding site, Myt1 represses transcription whereas Myt1l activates. An activation function in Myt1l was mapped to an amino-terminal region that is poorly conserved in Myt1. However, genome-wide analyses in a glioblastoma cell line showed largely similar effects of Myt1 and Myt1l on endogenous gene expression, suggesting transcriptional repression is linked to binding via the known consensus site while activation-associated genes lack this site at their TSS. | PMID:29291346 | Journal of cellular biochemistry |
| 2018 | Medium | Myt1l and Myt1 directly repress expression of the YAP1 transcriptional co-activator in GBM cells, reducing YAP1 target gene expression. This repression limits GBM cell proliferation, and YAP1 over-expression overcomes the anti-proliferative effect of Myt1l. Reducing YAP1 in a GBM cell line slowed orthotopic tumor xenograft growth. | PMID:30312684 | Biochimica et biophysica acta. Gene regulatory mechanisms |
| 2018 | Medium | Myt1L binds to the promoter of Olig1 and transcriptionally regulates Olig1 expression in oligodendrocyte precursor cells (OPCs). Overexpression of Myt1L promoted OPC differentiation, while knockdown inhibited it. Myt1L also promotes remyelination after lysolecithin-induced demyelination in vivo. | PMID:29397565 | Neuroscience bulletin |
| 2018 | Medium | A single reprogramming factor, Myt1l, was sufficient to induce cells to exhibit neuronal markers (Tuj1, MAP2, ChAT, VAChT) upon lentiviral infection of human brain vascular pericytes, and upregulated Ascl1, Brn2, and Ngn2 levels. The induced neurons were directly converted rather than passing through a proliferative state (BrdU-negative). | PMID:29453933 | CNS neuroscience & therapeutics |
| 2020 | High | Myt1L interacts directly and specifically with the Sin3 PAH1 domain through a highly conserved segment shared with its paralogs, binding principally to the canonical hydrophobic cleft of the PAH1 domain. This interaction mediates recruitment of the Sin3L/Rpd3L histone deacetylase complex by Myt1L. | PMID:32391601 | FEBS letters |
| 2021 | High | In a Myt1l haploinsufficient mouse model, loss of Myt1l gene-target activation contributes to disrupted gene expression during brain development. Precocious neuronal differentiation was identified as the mechanism underlying microcephaly. In adults, Myt1l mutation results in failure of transcriptional and chromatin maturation, corresponding to disrupted baseline physiological properties of neurons. | PMID:34614421 | Neuron |
| 2023 | High | In the adult mouse cortex, MYT1L loss up-regulates deep-layer (DL) gene expression and increases the DL/UL neuron ratio. CUT&RUN mapping showed MYT1L binds primarily to open chromatin with distinct co-occupancies at promoters vs. enhancers. At promoters, MYT1L loss does not change chromatin accessibility but increases H3K4me3 and H3K27ac, activating earlier neuronal development genes and Bcl11b. At neurogenic enhancers, MYT1L loss opens chromatin and promotes active histone marks. MYT1L co-immunoprecipitates with HDAC2 and transcriptional repressor SIN3B in vivo, providing a mechanism for repression of histone acetylation. | PMID:37100461 | Genome research |
| 2023 | High | MYT1L deficiency causes upregulation of the main cardiac sodium channel SCN5A in neurons, leading to neuronal hyperactivity. shRNA-mediated knockdown of SCN5A or MYT1L overexpression in postmitotic neurons restored normal activity. Acute application of the sodium channel blocker lamotrigine rescued electrophysiological defects in vitro and behavioural phenotypes in vivo. MYT1L target genes including WNT and NOTCH are activated upon MYT1L depletion, and chemical inhibition of these pathways rescued delayed neurogenesis in vitro. | PMID:36782060 | Molecular psychiatry |
| 2024 | High | MYT1L deficiency disrupts cortical neuron proportions and gene expression primarily by affecting neuronal maturation programs. Effects are mostly cell-autonomous and persistent through development. Repressive effects of MYT1L are more sensitive to haploinsufficiency than activating effects, suggesting repression primarily mediates MYT1L syndrome pathology. | PMID:39604385 | Nature communications |
| 2024 | High | In human stem cell-derived cortical interneurons, pathogenic MYT1L mutation reduces MYT1L expression, increases progenitor cell cycle exit and neuronal differentiation, and impairs interneuron maturation with altered sodium and potassium channel activity. Genome-wide occupancy mapping of MYT1L in cortical interneurons identified direct targets mediating these phenotypes. CRISPRi-based knockdown of MYT1L similarly impaired interneuron differentiation and maturation, confirming loss-of-function effects. | PMID:40020682 | Stem cell reports |
| 2025 | Medium | MYT1L directly binds Bdnf promoters and regulates Bdnf gene expression. MYT1L binding to Bdnf promoters was demonstrated by chromatin immunoprecipitation in vitro and in vivo, and its functional role in Bdnf transcription was confirmed by reporter assays with defined regulatory cis-elements. | PMID:39947922 | The Journal of neuroscience |
| 2025 | Low | MYT1L promotes autophagy and neuroprotection in Alzheimer's disease model neurons by downregulating the Notch signaling pathway. MYT1L overexpression in APP/PS1 mice reduced amyloid-beta burden and improved cognitive function, and mechanistically downregulated Notch signaling in Aβ25-35-induced SH-SY5Y cells to promote autophagy. | PMID:41061791 | Experimental neurology |
| 2025 | Low | In glioblastoma cells with normal DNA-PK, MYT1L transcriptionally activates CXCR1 expression; in DNA-PK-deficient cells, MYT1L attenuates CXCR1 transcription. A MYT1L-binding sequence was predicted and functionally validated at the CXCR1 promoter by luciferase assay. DNA-PK-dependent activation of MYT1L is thus required for MYT1L to promote CXCR1 transcription, forming a positive-feedback proliferative signaling loop involving ERK1/2. | PMID:40362634 | International journal of molecular sciences |

## Citations

- PMID:24820620
- PMID:28379941
- PMID:29291346
- PMID:29397565
- PMID:29453933
- PMID:30312684
- PMID:32391601
- PMID:34614421
- PMID:36782060
- PMID:37100461
- PMID:39604385
- PMID:39947922
- PMID:40020682
- PMID:40362634
- PMID:41061791
