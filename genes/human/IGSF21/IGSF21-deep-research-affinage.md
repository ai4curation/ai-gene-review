---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/IGSF21
affinage_run_date: 2026-06-10T01:55:22
uniprot_accession: Q96ID5
self_evaluation_pairwise: win
n_discoveries: 3
citation_count: 3
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for IGSF21 (human)

## Current model (mechanistic narrative)

IGSF21 (IgSF21) is a postsynaptic adhesion molecule that selectively organizes inhibitory (GABAergic) synapses in the brain [PMID:28864826]. It acts as a high-affinity receptor for presynaptic neurexin2α, engaging it in a trans-synaptic interaction through a defined binding interface to induce inhibitory presynaptic differentiation, with a preference for dendritic over perisomatic GABAergic terminals [PMID:28864826, PMID:38571813]. This synaptogenic activity is transduced through JNK-dependent signaling that drives de novo presynaptic differentiation without affecting synapse maintenance, and operates independently of CaMKII and Src kinase, distinguishing it mechanistically from neuroligin2 [PMID:38571813]. Loss of IgSF21 in mice impairs inhibitory presynaptic organization in hippocampal CA1 stratum radiatum and reduces GABA-mediated transmission while leaving excitatory synapses intact [PMID:28864826]. Beyond its synaptic role, Igsf21 marks a regionalized thalamic expression domain whose patterning depends on Fgf8 morphogenetic signaling [PMID:30470893].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System
- **partners:** NRXN2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | High | IgSF21 localizes postsynaptically and recruits axonal neurexin2α in a trans-interaction manner, selectively inducing inhibitory presynaptic differentiation. Deletion of IgSF21 in mice impairs inhibitory presynaptic organization specifically in hippocampal CA1 stratum radiatum and diminishes GABA-mediated synaptic transmission without affecting excitatory synapses. | PMID:28864826 | Nature communications |
| 2018 | Low | Igsf21 is expressed in the thalamic mantle layer as part of a molecular thalamic protomap, and its regionalized expression depends on Fgf8 morphogenetic signaling through radial glia cells; Fgf8-hypomorphic mice show disorganized thalamic regionalization and loss of normal Igsf21 expression pattern. | PMID:30470893 | Brain structure & function |
| 2024 | High | The IgSF21–neurexin2α interaction is a high-affinity receptor-ligand interaction with an identified binding interface. IgSF21 preferentially regulates dendritic GABAergic presynaptic differentiation (versus perisomatic for neuroligin2). IgSF21 synaptogenic activity requires JNK-mediated signaling but, unlike neuroligin2, does not require CaMKII or Src kinase activity. JNK inhibition diminishes de novo presynaptic differentiation without affecting maintenance of formed synapses. | PMID:38571813 | Frontiers in molecular neuroscience |

## Citations

- PMID:28864826
- PMID:30470893
- PMID:38571813
