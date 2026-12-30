---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BSN
affinage_run_date: 2026-06-09T22:02:45
uniprot_accession: Q9UPA5
self_evaluation_pairwise: win
faith_pct: 75.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BSN (human)

## Current model (mechanistic narrative)

BSN encodes Bassoon, a large (~420 kDa) neuron-specific protein that localizes to the cytoskeletal matrix at presynaptic neurotransmitter release sites, where it serves as a structural scaffold organizing the active zone [PMID:10329005]. Beyond its scaffolding role, Bassoon acts together with the E3 ubiquitin ligase PRKN/parkin to restrain presynaptic macroautophagy; its loss reduces synaptic vesicle pool size and impairs vesicle recycling, defects that are reversed by PRKN knockdown [PMID:32718208]. Cell-type-specific ablation reveals divergent circuit functions: loss in GABAergic interneurons reduces inhibitory synaptic vesicle numbers and synaptic efficacy, diminishes hippocampal inhibition, reconfigures network activity, and produces ASD- and epilepsy-related behavioral phenotypes, whereas loss in glutamatergic forebrain neurons paradoxically increases cortical activity and accelerates learning [PMID:bio_10.1101_2025.11.20.689526, PMID:bio_10.1101_2025.11.24.690204]. BSN mutations also disrupt astrocyte lipid homeostasis—elevating cholesterol and lipid droplets, upregulating APOE and FASN, and impairing Kir4.1 channel function—driving neuronal hyperexcitability and apoptosis in co-culture [PMID:40962686]. Protein-truncating and predicted loss-of-function variants in BSN cause adult-onset, non-syndromic obesity, with iPSC-derived hypothalamic neuron studies implicating degenerative impairment of synaptic function as the mechanism [PMID:38575728, PMID:37865656].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005856 cytoskeleton, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-9612973 Autophagy
- **partners:** PRKN
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | BSN (then called ZNF231) encodes a large brain-specific protein of 3926 amino acids containing two C8 double zinc finger motifs, a leucine zipper, an SH3 domain-binding motif, two nuclear targeting signals, glutamine-rich domains, and a histidine-rich domain, suggesting it functions as a nuclear protein or transcription regulator; expression is restricted to neurons. | PMID:9806829 | Genomics |
| 1999 | Medium | The human BSN gene encodes Bassoon, a ~420 kDa protein identified as a component of the cytoskeleton at presynaptic neurotransmitter release sites; the human gene maps to chromosome 3p21 and encodes a polyglutamine stretch (only 5 residues in humans), placing Bassoon in a newly emerging protein family of presynaptic cytomatrix proteins. | PMID:10329005 | Genomics |
| 2020 | Medium | BSN (Bassoon) acts in concert with the E3 ubiquitin ligase PRKN/parkin to control presynaptic macroautophagy; loss of BSN leads to smaller synaptic vesicle (SV) pools and younger pools of the SV protein SV2, and shRNA-mediated knockdown of PRKN counteracts BSN-deficiency, rescuing decreased SV protein levels and impaired SV recycling in primary cultured neurons. | PMID:32718208 | Autophagy |
| 2024 | High | Protein-truncating variants (PTVs) in BSN cause severe adult-onset obesity; BSN deletion in human iPSC-derived hypothalamic neurons implicates degenerative processes in synaptic function as the mechanism, and BSN PTVs magnify the effect of common BMI-associated polygenic variants (common variant polygenic score effect ~2× larger in PTV carriers). | PMID:38575728 | Nature genetics |
| 2023 | High | Rare heterozygous predicted loss-of-function (pLoF) variants in BSN are associated with higher BMI, establishing BSN haploinsufficiency as a new etiology for non-syndromic obesity; this was replicated in the All of Us whole-genome sequencing cohort. | PMID:37865656 | NPJ genomic medicine |
| 2025 | Medium | BSN mutations (p.M1903V and c.5672insCG) introduced into human iPSC-derived astrocytes via CRISPR/Cas9 cause significant lipid accumulation (elevated free cholesterol, increased lipid droplets, reduced arginase activity), upregulation of lipid metabolism regulators APOE and FASN, impaired Kir4.1 potassium channel function, depolarized resting membrane potential, and increased capacitance. Co-culture with neurons showed that BSN-mutant astrocytes cause reduced neurite outgrowth, elevated neuronal apoptosis, increased pro-inflammatory cytokines (IL-1β, TNF-α), and neuronal hyperexcitability. | PMID:40962686 | Neurotherapeutics |
| 2024 | Medium | A knock-in mouse model carrying the Bassoon p.P3882A mutation (corresponding to human BSN p.P3866A) shows impaired working memory in Y-maze at 3 months, decreased locomotor activity at 3 and 12 months, elevated Bsn immunoreactivity in the hippocampus, and dopaminergic neuronal loss in the substantia nigra at 12 months without tau accumulation, linking this specific BSN missense mutation to dopaminergic neurodegeneration. | PMID:39130376 | Frontiers in neuroscience |
| 2025 | Medium | Conditional ablation of Bsn in GABAergic interneurons (Dlx5/6-Cre) reduces synaptic vesicle numbers and synaptic efficacy at inhibitory synapses, diminishes GABAergic inhibition in hippocampal pyramidal neurons, causes reconfiguration of the hippocampal synaptic network with reduced parvalbumin interneuron numbers, disturbs hippocampal network activity, induces mitochondrial and metabolic dysregulation, and produces ASD-related behavioral abnormalities including social deficits, hyperarousal, altered motor behavior, increased anxiety, and epileptiform activity. | PMID:bio_10.1101_2025.11.20.689526 | bioRxiv |
| 2025 | Medium | Conditional knockout of Bsn in GABAergic interneurons (Bsn-Dlx5/6 cKO) causes marked reduction of brain activity in cortical areas and basolateral amygdala with patches of increased activity in dorsal striatum, and severely impairs auditory discrimination learning. In contrast, conditional Bsn KO in glutamatergic forebrain neurons (Bsn-Emx1 cKO) increases cortical brain activity and accelerates auditory discrimination learning. Conditional Bsn KO in dopaminergic neurons (Bsn-DAT cKO) produces only minor changes in brain activity and no behavioral differences. | PMID:bio_10.1101_2025.11.24.690204 | bioRxiv |

## Citations

- PMID:10329005
- PMID:32718208
- PMID:37865656
- PMID:38575728
- PMID:39130376
- PMID:40962686
- PMID:9806829
- PMID:bio_10.1101_2025.11.20.689526
- PMID:bio_10.1101_2025.11.24.690204
