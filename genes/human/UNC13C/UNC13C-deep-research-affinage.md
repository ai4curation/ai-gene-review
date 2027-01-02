---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/UNC13C
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q8NB66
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

# Affinage mechanistic annotation for UNC13C (human)

## Current model (mechanistic narrative)

UNC13C (Munc13-3) is a presynaptic active-zone protein of the cerebellum that promotes synaptic vesicle priming and thereby sets release probability at multiple cerebellar synapses [PMID:11150314, PMID:25617111]. It localizes to the synaptic neuropil of the cerebellar molecular layer at parallel fiber-Purkinje cell synapses, where its loss elevates paired-pulse facilitation, consistent with a reduced release probability [PMID:11150314]. Beyond basal priming, UNC13C mediates a distinct 'superpriming' step at granule cell-to-basket cell synapses that nearly doubles release probability without altering quantal size, the number of release sites, presynaptic Ca2+ influx, or readily-releasable-pool replenishment; the increased EGTA sensitivity of release in its absence indicates that UNC13C tightens the positional coupling of primed vesicles to Ca2+ channels [PMID:25355221]. This priming function is required at parallel fiber-Purkinje cell, granule cell-Golgi cell, and granule cell-basket cell synapses and underlies the fast cerebellar reflex circuitry that generates the acoustic startle response [PMID:25617111]. A C1 domain within the protein has been implicated in ethanol sensitivity through a Thr1729Met substitution that alters conformation and exposes an ethanol-binding site [PMID:41399760]. No molecular partners or biochemical priming mechanism for UNC13C have been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-112316 Neuronal System
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | High | Munc13-3 (UNC13C) is a presynaptic protein localized to the synaptic neuropil of the cerebellar molecular layer at parallel fiber-Purkinje cell synapses. Deletion of Munc13-3 in mice increases paired-pulse facilitation at these synapses, consistent with a role in synaptic vesicle priming and regulation of release probability. | PMID:11150314 | The Journal of neuroscience |
| 2002 | Low | Munc13-3 (UNC13C) mRNA expression in visual cortex is regulated bidirectionally by age and dark-rearing in a pattern that matches physiological critical-period plasticity (unlike Munc13-1 and Munc13-2), identifying it as a candidate molecular regulator of critical-period neuroplasticity in visual cortex. | PMID:12351735 | The Journal of neuroscience |
| 2014 | High | Munc13-3 (UNC13C) mediates a 'superpriming' step at granule cell-to-basket cell synapses in the cerebellum that increases the release probability (pr) of synaptic vesicles without affecting quantal size, number of release sites (N), presynaptic Ca2+ influx, or replenishment of the readily releasable pool. Loss of Munc13-3 nearly halved pr, and increased EGTA sensitivity indicated Munc13-3 promotes closer positional coupling of vesicles to Ca2+ channels. | PMID:25355221 | The Journal of neuroscience |
| 2015 | Medium | Munc13-3 (UNC13C) is required for synaptic vesicle priming at multiple cerebellar synapses (parallel fiber-Purkinje cell, granule cell-Golgi cell, granule cell-basket cell) and is necessary for the fast cerebellar reflex circuitry underlying the acoustic startle response. Munc13-3 immunoreactivity was also detected in the dentate gyrus, extending its known expression pattern. | PMID:25617111 | Cerebellum (London, England) |
| 2019 | Low | Overexpression of UNC13C in oral squamous cell carcinoma (OSCC) cell lines (SCC-9, SAS) inhibited migration and invasion, and downregulated EMT transcription factors (Slug, Snail, Twist, ZEB1) and mesenchymal marker Vimentin while upregulating tight junction protein Claudin1, indicating UNC13C suppresses EMT in these cancer cells. | PMID:31440468 | Frontiers in oncology |
| 2025 | Medium | In Drosophila, UNC13C missense variants introduced via CRISPR/Cas9 into the ortholog unc13 showed that two variants outside known domain regions decreased ethanol sensitivity, while the Thr1729Met substitution within the C1 domain increased ethanol sensitivity. Molecular dynamics simulations of Thr1729Met suggested altered protein conformation enhances exposure of the ethanol-binding site within the C1 domain, implicating the C1 domain in ethanol sensitivity and potentially in synaptic plasticity. | PMID:41399760 | Biochemistry and biophysics reports |

## Citations

- PMID:11150314
- PMID:12351735
- PMID:25355221
- PMID:25617111
- PMID:31440468
- PMID:41399760
