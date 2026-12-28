---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SYT10
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q6XYQ8
self_evaluation_pairwise: tie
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

# Affinage mechanistic annotation for SYT10 (human)

## Current model (mechanistic narrative)

SYT10 (Synaptotagmin-10) is a Ca2+-sensor that triggers a spatially and temporally distinct pathway of Ca2+-dependent exocytosis in neurons [PMID:21496647]. It colocalizes with IGF-1 in somatodendritic vesicles of olfactory bulb neurons, and Ca2+-binding to SYT10 drives the exocytosis of these vesicles to secrete IGF-1; loss of SYT10 impairs activity-dependent IGF-1 secretion, producing smaller neurons and reduced synapse numbers that are fully rescued by exogenous IGF-1 [PMID:21496647]. SYT10 is also a transcriptional target of NPAS4 and acts as a downstream effector of NPAS4-dependent neuroprotection: its expression is induced by pathophysiologic synaptic activity, and SYT10-deficient neurons are highly susceptible to excitotoxic cell death [PMID:26936998]. Beyond these neuronal roles in regulated dense-core/somatodendritic vesicle exocytosis, no further biochemical or structural mechanism has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140299 molecular sensor activity, GO:0008289 lipid binding
- **localization:** GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | Syt10 functions as the Ca2+-sensor that triggers activity-dependent IGF-1 exocytosis in olfactory bulb neurons. Syt10 colocalizes with IGF-1 in somatodendritic vesicles, and Ca2+-binding to Syt10 causes these vesicles to undergo exocytosis, secreting IGF-1. Deletion of Syt10 impaired activity-dependent IGF-1 secretion, resulting in smaller neurons and decreased synapse numbers, phenotypes fully rescued by exogenous IGF-1. | PMID:21496647 | Cell |
| 2016 | Medium | Syt10 is a transcriptional target of NPAS4 and acts as a downstream effector mediating NPAS4-dependent neuroprotection against excitotoxic insults. Syt10 expression is strongly upregulated by pathophysiologic synaptic activity (kainic acid exposure), and Syt10 knockout neurons are highly susceptible to excitotoxic cell death. NPAS4's ability to confer neuroprotection is severely diminished in Syt10 knockout neurons, placing Syt10 downstream of NPAS4 in this pathway. | PMID:26936998 | The Journal of Neuroscience |
| 2017 | Low | SYT10 was identified in an RNAi screen of ~139 C2 domain-containing proteins as a regulator of Ca2+-dependent dense-core vesicle (DCV) exocytosis in neuroendocrine cells. | PMID:28626000 | The Journal of Cell Biology |

## Citations

- PMID:21496647
- PMID:26936998
- PMID:28626000
