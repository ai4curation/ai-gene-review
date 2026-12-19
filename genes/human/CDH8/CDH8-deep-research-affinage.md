---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CDH8
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: P55286
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 12
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CDH8 (human)

## Current model (mechanistic narrative)

CDH8 (Cadherin-8) is a type II classical cadherin that operates as a circuit-assembly and synaptic-specificity molecule in the developing nervous system, providing an adhesive code that directs selective connectivity and tissue compartmentalization [PMID:25126785, PMID:33060832]. In the retina it is expressed by distinct bipolar interneuron types and determines synaptic choice in the direction-selective circuit, with reciprocal loss- and gain-of-function producing distinct visually evoked response defects [PMID:25126785]. CDH8 acts as a downstream effector of the transcription factor TBR1: TBR1 haploinsufficiency lowers Cdh8 expression in amygdalar neurons and disrupts inter- and intra-amygdalar axonal projections [PMID:24441682, PMID:25600067], and TBR1 likewise routes through Cdh8 to restrict the dendrites of a specific RGC type to the outer inner plexiform layer [PMID:29632360]. In the forebrain CDH8 concentrates at excitatory synapses in the dorsal striatum and in corticostriatal projection neurons, where its knockdown impairs dendritic arborization and self-avoidance [PMID:25158904]; conditional deletion from prefrontal corticostriatal neurons diminishes axon targeting, reduces spontaneous glutamatergic activity, and impairs action-outcome learning [PMID:37854688, PMID:36993639]. Beyond synaptic wiring, Cdh8 supplies the differential adhesion needed for neuroepithelial compartmentalization and neurulation, since Cdh6/Cdh8 and Cdh8/Cdh11 double knockouts produce intermingled forebrain/midbrain compartments and exencephaly with disorganized apical actin [PMID:33060832], and it additionally restrains proliferation of cortical interneuron progenitors [PMID:30315415].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-112316 Neuronal System
- **partners:** NLGN1, CDH6, CDH11
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | High | Type II cadherins Cdh8 and Cdh9 are each expressed selectively by distinct bipolar interneuron types in the retina and are critical determinants of synaptic connectivity in the direction-selective circuit; loss- and gain-of-function of Cdh8 led to distinct defects in visually evoked responses, establishing Cdh8 as a synaptic choice molecule in retinal circuit assembly. | PMID:25126785 | Cell |
| 2014 | High | CDH8 is a downstream transcriptional target of TBR1; Tbr1 haploinsufficiency reduces Cdh8 expression in amygdalar neurons, and this reduction is associated with defective inter- and intra-amygdalar axonal projections, establishing Cdh8 as a TBR1-regulated cell adhesion molecule controlling amygdalar connectivity. | PMID:24441682, PMID:25600067 | Nature neuroscience |
| 2018 | High | Tbr1 transcription factor controls laminar specification of retinal ganglion cell (RGC) dendrites in part through Cdh8, which acts as a downstream effector of Tbr1 in a specific Tbr1+ RGC type to direct dendrite restriction to the outer inner plexiform layer. | PMID:29632360 | Nature neuroscience |
| 2014 | High | Cadherin-8 (Cdh8) is concentrated at excitatory synapses in the dorsal striatum (shown by high-resolution immunoelectron microscopy), is expressed in corticostriatal projection neurons and striatal medium spiny neurons, peaks developmentally at P10 when corticostriatal synapses form, and knockdown of Cdh8 in cortical neurons impairs dendritic arborization and dendrite self-avoidance. | PMID:25158904 | The Journal of comparative neurology |
| 2023 | High | Conditional deletion of Cdh8 from prefrontal corticostriatal projection neurons causes diminished PFC axon targeting in the dorsal striatum, reduced spontaneous glutamatergic synaptic activity, and impaired action-outcome learning, demonstrating that Cdh8 is required for the anatomical and functional development of prefrontal corticostriatal circuits. | PMID:37854688, PMID:36993639 | iScience |
| 2020 | High | CRISPR/Cas9-based Cdh6/Cdh8 double knockout (DKO) mice develop intermingled forebrain/midbrain compartments at the boundary where these two cadherins are normally expressed in opposing domains, and Cdh8/Cdh11 DKO causes exencephaly with less-constricted apical actin meshwork and ventrally-directed spreading of dorsal neuroepithelial cells. This demonstrates that Cdh8 provides an adhesive code essential for compartmentalization and neurulation. | PMID:33060832 | Communications biology |
| 2018 | Medium | Cadherin-8 (Cdh8) regulates the proliferation of cortical interneuron progenitors in the intermediate zone stream; Cdh8 is expressed in approximately half of IZ-stream interneurons and in germinal zones of the subpallium. Blocking Cdh8 function increases cell proliferation, while Cdh8 overexpression decreases it, establishing a role for Cdh8 in controlling interneuron generation. | PMID:30315415 | Brain structure & function |
| 2021 | Medium | Cadherin-8 is expressed in synaptic compartments of developing mouse brain (cortex, hippocampus, thalamus/striatum) and specifically associates with the excitatory synaptic marker neuroligin-1, while cadherin-11 does not. In Cdh11 KO mice, Cdh8 levels are significantly elevated, suggesting compensatory regulation between Cdh8 and Cdh11. | PMID:34135003 | eNeuro |
| 2025 | Medium | Cdh8 protein accumulates along axon tracts in the embryonic mouse brain beyond mRNA ISH-positive areas, and at the zona limitans intrathalamica boundary (prosomere 2/3), Cdh6 and Cdh11 (but the same logic applies to Cdh8 at the forebrain/midbrain boundary established by Cdh6/Cdh8 DKO data) are integrated at apical attachment sites of ventricular cells, supporting compartment boundary maintenance. | PMID:41277071 | Genes to cells |
| 2025 | Medium | In the mouse colon, Cdh8 is expressed specifically in enteric sensory neurons alongside Cdh6, marking a defined class of intrinsic sensory neurons with Dogiel type II morphology, AH-type electrophysiology, and IH current, establishing Cdh8 as a molecular marker of this enteric sensory neuron subtype. | PMID:40193178 | eLife |
| 2012 | Low | GPR50 co-localizes with Cdh8 in the hypothalamus, amygdala, cortex, and selected brainstem nuclei at E18 and in the adult mouse brain, suggesting a spatial association between these two proteins in specific brain regions. | PMID:22860215 | ACS chemical neuroscience |
| 2008 | Medium | Three isoforms of chicken Cdh8 were identified from full-length cDNA cloning: a full-length membrane-bound form, a shorter soluble isoform lacking the cytoplasmic tail and transmembrane domain, and an even shorter soluble isoform. All three are encoded on chromosome 11. The long isoform is predominant and shows brain region-specific expression; the three isoforms have distinct spatiotemporal regulation in embryonic chicken brain. | PMID:18336799 | Brain research |

## Citations

- PMID:18336799
- PMID:22860215
- PMID:24441682
- PMID:25126785
- PMID:25158904
- PMID:25600067
- PMID:29632360
- PMID:30315415
- PMID:33060832
- PMID:34135003
- PMID:36993639
- PMID:37854688
- PMID:40193178
- PMID:41277071
