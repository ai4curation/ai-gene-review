---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CDH10
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q9Y6N8
self_evaluation_pairwise: win
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CDH10 (human)

## Current model (mechanistic narrative)

CDH10 (cadherin-10) is a classical cadherin that functions as a cell-adhesion molecule directing the assembly and organization of neuronal circuits [PMID:29030434, PMID:30197236]. In neocortical neurons it localizes to nanoscale puncta at both excitatory and inhibitory synapses, where it forms differential complexes with the excitatory scaffold PSD-95 and the inhibitory scaffold gephyrin; knockdown reduces excitatory but increases inhibitory synapse size and strength, establishing CDH10 as a coordinate regulator of synaptic excitation/inhibition balance [PMID:29030434]. During nervous system development, CDH10 mediates adhesion-based circuit patterning: its expression is controlled by the transcription factor Pou3f1 downstream of Notch signaling, and together with Pcdh10 it drives like-like clustering of phrenic motor neuron cell bodies into a distinct nucleus [PMID:24496616], while in the retina it acts among a set of classical cadherins to direct connectivity among motion-direction circuit neurons [PMID:30197236]. Beyond the nervous system, CDH10 acts as a tumor suppressor in lung squamous cell carcinoma, where its loss promotes proliferation, migration, and invasion and its overexpression restrains proliferation [PMID:26503331].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-1266738 Developmental Biology
- **partners:** PSD-95, GEPHYRIN, PCDH10
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | Low | Cadherin-10 (cdh10) mRNA in zebrafish embryos is first transiently expressed in the notochord, then in a subset of cranial ganglia, and subsequently in restricted brain regions and neural retina, with expression domain and levels increasing as development proceeds, indicating spatially and temporally regulated expression in the nervous system. | PMID:16488669 | Gene expression patterns : GEP |
| 2014 | Medium | Cdh10 expression in developing mouse embryonic stem cell-derived motor neurons is controlled by the transcription factor Pou3f1 (downstream of Notch signaling). Cdh10, together with Pcdh10, mediates like-like clustering of phrenic motor neuron cell bodies, contributing to assembly of phrenic neurons into a distinct nucleus. | PMID:24496616 | Development (Cambridge, England) |
| 2015 | Medium | Knockdown of CDH10 in lung squamous cell carcinoma cells promoted cell proliferation, soft-agar colony formation, cell migration and cell invasion, while overexpression of CDH10 inhibited cell proliferation, indicating CDH10 functions as a tumor suppressor in lung SQCC. | PMID:26503331 | Scientific reports |
| 2017 | High | Cadherin-10 localizes to both excitatory and inhibitory synapses in neocortex, where it is organized into nanoscale puncta that influence the size of their associated PSDs. Knockdown of cadherin-10 reduces excitatory but increases inhibitory synapse size and strength, altering the E/I ratio in cortical neurons. Cadherin-10 participates differentially in complexes with PSD-95 (excitatory scaffold) and gephyrin (inhibitory scaffold), which underlies its role in maintaining E/I balance. | PMID:29030434 | The Journal of neuroscience |
| 2018 | Medium | At least six classical cadherins including Cdh10 act individually or in combinations to promote specific connectivity among retinal motion-direction circuit neurons. Cdh10 (among Cdh6-10 and Cdh18) directs processes of output neurons and excitatory interneurons to a cellular scaffold formed by inhibitory interneurons. | PMID:30197236 | Neuron |
| 2021 | Low | Inhibition of the transcription factor MEOX2 in glioma stem-like cells (GSCs) was correlated with increased expression of CDH10 and decreased phospho-FAK, suggesting MEOX2 negatively regulates CDH10 expression and that CDH10 influences adhesion properties of GSCs. | PMID:34885053 | Cancers |

## Citations

- PMID:16488669
- PMID:24496616
- PMID:26503331
- PMID:29030434
- PMID:30197236
- PMID:34885053
