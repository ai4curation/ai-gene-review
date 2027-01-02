---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AUTS2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WXX7
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AUTS2 (human)

## Current model (mechanistic narrative)

AUTS2 is a multifunctional neurodevelopmental regulator that acts in both the nucleus and cytoplasm to control neuronal differentiation, migration, and circuit formation [PMID:25533347, PMID:19948250]. In the nucleus, AUTS2 is a context-dependent transcriptional switch within Polycomb machinery: as a component of non-canonical PRC1 complexes (ncPRC1.3/ncPRC1.5), its HX repeat domain recruits the histone acetyltransferase P300 to convert Polycomb repression into activation of neurodevelopmental genes, with NRF1 directing complex recruitment to chromatin and patient HX-domain mutations disrupting the P300 interaction and gene regulation [PMID:34637754, PMID:19948250]; conversely, AUTS2 also cooperates with PRC2 to deposit H3K27me3 and repress targets such as Robo1, promoting intermediate progenitor division and cortical neuron output [PMID:39815005]. Its activity is isoform-dependent, with long and short isoforms exerting opposing repressive versus activating effects and engaging distinct partners including SF3B1 and PCGF3/PCGF5 [PMID:30953002]. Beyond canonical Polycomb roles, AUTS2 forms an AWS complex with WDR68 and SKI that recruits the CUL4 ubiquitin ligase to degrade phosphorylated SMAD1/5/9 and suppress BMP signaling [PMID:36258139], and it directly binds both chromatin and RNA in neural progenitors to regulate WNT pathway genes including WNT7A, whose supplementation rescues proliferation, migration, and neurite outgrowth defects [PMID:41278797, PMID:39174599]. In the cytoplasm, AUTS2 activates Rac1 and downregulates Cdc42 to remodel the actin cytoskeleton during cortical neuronal migration and neuritogenesis [PMID:25533347]. Functionally, AUTS2 controls neural progenitor proliferation and lineage commitment, restrains excitatory synapse number to maintain E/I balance, and is required for Purkinje cell maturation and dentate gyrus development underlying social recognition and motor learning [PMID:32498016, PMID:33305180, PMID:35235353, PMID:35802027]. Exonic deletions and missense variants of AUTS2 cause syndromic intellectual disability and autism-like phenotypes [PMID:23332918, PMID:35802027].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0003723 RNA binding, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005654 nucleoplasm
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-4839726 Chromatin organization, R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System
- **partners:** P300, WDR68, SKI, PCGF3, PCGF5, SF3B1, NRF1, RAC1
- **complexes:** ncPRC1.3/ncPRC1.5 (non-canonical PRC1), AWS complex (AUTS2-WDR68-SKI), PRC2

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | High | Cytoplasmic AUTS2 localizes not only in nuclei but also in the cytoplasm including growth cones of developing neurons (shown by immunohistochemistry and fractionation). Cytoplasmic AUTS2 activates Rac1 to induce lamellipodia but downregulates Cdc42 to suppress filopodia. Loss-of-function and rescue experiments showed that a cytoplasmic AUTS2-Rac1 pathway is required for cortical neuronal migration and neuritogenesis in the developing brain. | PMID:25533347 | Cell reports |
| 2021 | High | AUTS2 is a component of non-canonical PRC1 complexes (ncPRC1.3 and ncPRC1.5) that convert Polycomb repressive function to transcriptional activation. The HX repeat domain of AUTS2 is required for interaction with P300 (histone acetyltransferase). Mutations in the HX repeat domain disrupt the AUTS2-P300 interaction and cause misregulation of developmental genes. The transcription factor NRF1 is required for ncPRC1.3 recruitment to chromatin and plays an integral role in this neurodevelopmental transcriptional activation program. Loss of AUTS2 or mutation in its HX repeat domain curtails motor neuron differentiation of mouse embryonic stem cells. | PMID:34637754 | Molecular cell |
| 2018 | Medium | WDR68 is an integral component of the PRC1-AUTS2 complex and is required for PRC1-AUTS2-mediated transcriptional activation. Deletion of Wdr68 in mouse embryonic stem cells causes defects in neuronal differentiation without affecting self-renewal, and downregulates many PRC1-AUTS2 target neuronal differentiation genes. | PMID:30448639 | Stem cell research |
| 2019 | Medium | AUTS2 protein isoforms differ in their interactions and transcriptional activities. Yeast two-hybrid screen identified splicing factor SF3B1 as an interactor of both long and short isoforms; Polycomb group proteins PCGF3 and PCGF5 interact exclusively with the long AUTS2 isoform. The first exons of the long AUTS2 isoform function as a transcriptional repressor, while the region constituting the short isoform acts as a transcriptional activator. PCGF3 expression levels influence the long AUTS2 isoform's ability to activate or repress transcription. Mouse ESCs with truncated AUTS2 (missing exons 12-20) show premature neuronal differentiation. | PMID:30953002 | Molecular psychiatry |
| 2014 | Medium | Genome-wide ChIP-seq in mouse embryonic day 16.5 forebrains showed that Auts2 binds predominantly to promoters of genes highly expressed in the developing forebrain, consistent with a role in transcriptional activation. Auts2-bound non-promoter regions overlap with developing brain-associated enhancer marks. Auts2-marked sequences are enriched for neurodevelopmental transcription factor binding motifs (Pitx3, TCF3). Two functional brain enhancers near ASD-implicated genes NRXN1 and ATP2B2 are bound by Auts2. | PMID:25180570 | Translational psychiatry |
| 2020 | High | AUTS2 specifically regulates excitatory synapse number in neurons. Auts2-deficient primary cultured neurons and Auts2 mutant forebrains show specifically increased excitatory synapses. Electrophysiological recordings confirmed increased excitatory synaptic inputs and increased c-fos expression in mutant brains, indicating enhanced brain excitability due to altered E/I balance. Auts2 mutant mice exhibited autistic-like behaviors including impaired social interaction and altered vocal communication. | PMID:32498016 | iScience |
| 2020 | High | AUTS2 is required for Purkinje cell maturation in the cerebellum. Auts2 conditional knockout mice exhibited smaller and deformed cerebella containing immature-shaped Purkinje cells with reduced expression of Cacna1a. Auts2 cKO and knockdown experiments implicated AUTS2 in elimination and translocation of climbing fiber synapses and restriction of parallel fiber synapse numbers. Auts2 cKO mice exhibited behavioral impairments in motor learning and vocal communications. | PMID:33305180 | iScience |
| 2021 | High | AUTS2 associates with multiple proteins that regulate RNA transcription, splicing, localization, and stability in neonatal mouse cerebral cortex, identified by proteomics (mass spectrometry). AUTS2-containing protein complexes isolated from cortical tissue bound specific RNA transcripts as shown by RNA immunoprecipitation and sequencing (RIP-seq). Conditional excision of Auts2 exon 15 caused breathing abnormalities, neonatal lethality, dentate gyrus hypoplasia with agenesis of hilar mossy neurons, abnormal EEG spiking, and dysregulation of RNA transcripts normally associated with AUTS2. | PMID:34013328 | Cerebral cortex |
| 2022 | Medium | AUTS2 together with WDR68 and SKI forms a novel protein complex (AWS) in neuronal progenitors, independent of PRC1, that promotes neuronal differentiation by inhibiting BMP signaling. The AWS complex recruits the CUL4 E3 ubiquitin ligase complex to mediate poly-ubiquitination and proteasomal degradation of phosphorylated SMAD1/5/9, thereby suppressing BMP signaling. Manipulation of the AWS complex in primary cortical neurons leads to aberrant BMP signaling and dysregulated neuronal gene expression. | PMID:36258139 | Stem cell reviews and reports |
| 2013 | Medium | Knockdown of auts2 in zebrafish leads to smaller head size, neuronal reduction, and decreased mobility. The full-length and C-terminal AUTS2 isoforms both rescued microcephaly caused by auts2 suppression in zebrafish. Twenty-three functional zebrafish enhancers were identified for AUTS2, 10 of which were active in the brain, and three mouse brain enhancers were characterized that overlap with ASD-associated deletions. | PMID:23349641 | PLoS genetics |
| 2013 | Medium | Exonic deletions of AUTS2 cause syndromic intellectual disability. The C-terminal region of AUTS2 encodes an alternative isoform (with an alternative transcription start site in a 3' exon) expressed in human brain. Suppression of auts2 in zebrafish embryos caused microcephaly that could be rescued by either the full-length or the C-terminal isoform of AUTS2. | PMID:23332918 | American journal of human genetics |
| 2022 | High | Deletion of Auts2 in mice causes postnatal dentate gyrus (DG) hypoplasia through a transcription repressor mechanism affecting neural cell migration in postnatal DG development. The SuM-DG-CA3 neural circuit is involved in social recognition and is disrupted in Auts2-deleted mice due to DG hypoplasia. Correction of DG-CA3 synaptic transmission pharmacologically, or chemo/optogenetic activation of the SuM-DG circuit, restored social recognition deficit. | PMID:35235353 | Science advances |
| 2023 | High | AUTS2 missense variant in a patient causes reduced cerebral organoid growth, deficits in neural progenitor cell (NPC) proliferation, and disrupted NPC polarity within ventricular zone-like regions. CRISPR-Cas9 correction of the variant rescued organoid growth and NPC proliferative deficits. Single-cell RNA sequencing revealed reduced G1/S transition gene expression and alterations in WNT-β-catenin signalling within proband NPCs. | PMID:35802027 | Brain |
| 2024 | High | AUTS2 disruption in human cerebral organoids (via CRISPR/Cas9 knockout in human ESCs) reduces populations of cells committed to neuronal lineage and causes overabundance of cells resembling choroid plexus (ChP) cells. AUTS2 negatively regulates the WNT/β-catenin signaling pathway, demonstrated by overactivation in AUTS2-deficient organoids and in luciferase reporter cells lacking AUTS2. Treatment with a WNT inhibitor reversed overexpression of ChP genes and increased downregulated neuronal gene expression in AUTS2-deficient organoids. | PMID:39174599 | Scientific reports |
| 2016 | Medium | In T-cell leukemia, AUTS2 protein interacts with polycomb repressor complex 1 subtype 5 (PRC1.5), converting this complex into a transcriptional activator. AUTS2 activated transcription of NKL homeobox gene MSX1, while PCGF5 repressed it. AUTS2 expression in T-ALL is activated by IL7-IL7R-STAT5 signalling and MEF2C. | PMID:27322685 | Oncotarget |
| 2017 | Medium | Repeated cocaine administration specifically increased Auts2 gene expression in D2-type medium spiny neurons in the nucleus accumbens (but not other regions), an effect seen in male but not female mice. Chromosomal looping connecting Auts2 to the Caln1 gene locus (bypassing 1524 kb of linear genome) was disrupted after repeated cocaine exposure, resulting in increased expression of both genes. Cocaine exposure reduces binding of CTCF (chromosomal scaffolding protein) and increases histone and DNA methylation at the Auts2-Caln1 loop base. Cell type-specific overexpression of Auts2 in D2-type medium spiny neurons promotes cocaine reward. | PMID:28577753 | Biological psychiatry |
| 2009 | Medium | Auts2 protein is localized in the nuclei of neurons and some neuronal progenitors in the developing mouse brain, as shown by immunohistochemistry and western blotting. Auts2 mRNA and protein are highly expressed in developing cerebral cortex, cerebellum (including Purkinje cells and deep nuclei), frontal cortex, hippocampus, dorsal thalamus, olfactory bulb, inferior colliculus, and substantia nigra. Auts2 protein expression colocalizes with Tbr1, a transcription factor specific for postmitotic projection neurons. | PMID:19948250 | Gene expression patterns |
| 2025 | High | AUTS2 interacts with Polycomb complex PRC2 and cooperates with it to promote intermediate progenitor cell (IPC) division in the developing cortex. AUTS2 primarily represses transcription of target genes (including Robo1) in IPCs, with regions around transcriptional start sites of AUTS2 targets enriched for H3K27me3. Loss of AUTS2 reduces H3K27me3 at target loci and increases Robo1 expression, suppressing IPC division and causing fewer upper-layer neurons and microcephaly. | PMID:39815005 | The EMBO journal |
| 2025 | Medium | AUTS2 directly binds RNA in human neural progenitor cells (NPCs), as demonstrated by eCLIP-seq, defining its direct RNA interactome for the first time. AUTS2 also binds chromatin targets (ChIP-seq). AUTS2 knockdown in NPCs leads to widespread gene expression changes, impaired cell proliferation, migration, and neurite outgrowth. Integrated analysis revealed downregulation of WNT pathway genes including WNT7A among targets directly bound by AUTS2 at both chromatin and RNA levels. Supplementation with WNT7A rescued cellular phenotypes in AUTS2-deficient NPCs. | PMID:41278797 | bioRxiv |
| 2024 | Medium | AUTS2 is expressed in neural progenitor cells during peak neurogenesis. Upregulation of AUTS2 via in utero electroporation in developing cerebral cortex increased basal progenitor numbers and neurons. Loss of AUTS2-l (long isoform) in Calbindin 1-expressing cell lineages is sufficient to yield learning/memory deficits, hyperactivity, and abnormal dentate gyrus granule cell maturation. | PMID:39013538 | Journal of advanced research |
| 2024 | Medium | Brain-wide ablation of the AUTS2 long isoform (AUTS2-l) generates specific subsets of behavioral and brain phenotypes (dominant hyperactivity and repetitive behaviors) distinct from those caused by mutations disrupting both isoforms. Hundreds of putative direct AUTS2-l target genes were identified in postnatal brain. AUTS2-l ablation restricted to Calbindin 1-expressing cell lineages is sufficient for learning/memory deficits and hyperactivity with abnormal dentate gyrus granule cell maturation. | PMID:37816306 | Genetics |
| 2016 | Medium | AUTS2 in the nucleus accumbens (NAc) suppresses heroin-induced locomotor sensitization. Chronic heroin administration specifically decreased AUTS2 mRNA and protein expression in the NAc but not caudate-putamen. Lentiviral-AUTS2-shRNA knockdown in the NAc enhanced heroin-induced locomotor sensitization, while AUTS2 overexpression attenuated the locomotor-stimulant effects of heroin. | PMID:27423627 | Neuroscience |

## Citations

- PMID:19948250
- PMID:23332918
- PMID:23349641
- PMID:25180570
- PMID:25533347
- PMID:27322685
- PMID:27423627
- PMID:28577753
- PMID:30448639
- PMID:30953002
- PMID:32498016
- PMID:33305180
- PMID:34013328
- PMID:34637754
- PMID:35235353
- PMID:35802027
- PMID:36258139
- PMID:37816306
- PMID:39013538
- PMID:39174599
- PMID:39815005
- PMID:41278797
