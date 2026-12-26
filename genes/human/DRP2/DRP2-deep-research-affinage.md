---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/DRP2
affinage_run_date: 2026-06-09T23:54:42
uniprot_accession: Q13474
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

# Affinage mechanistic annotation for DRP2 (human)

## Current model (mechanistic narrative)

DRP2 (dystrophin-related protein 2) is a brain- and spinal cord-enriched member of the dystrophin protein family that functions as a scaffold within dystrophin-associated complexes in the nervous system [PMID:8640231, PMID:9245586]. In neurons it is enriched at the postsynaptic density, showing punctate dendritic and neuropil staining concentrated in regions of cholinergic synaptic transmission [PMID:11083927]. Its best-defined role is in myelinating Schwann cells, where DRP2 assembles with periaxin and uncleaved β-dystroglycan into a complex at abaxonal appositions that organizes Cajal bands; periaxin binding is required for DRP2 phosphorylation, and loss of DRP2 disrupts appositions and Cajal bands, producing focal hypermyelination and demyelination without altering internodal length or nerve conduction velocity [PMID:22764250]. Germline truncating DRP2 variants abolish DRP2 protein and disrupt this periaxin-DRP2-dystroglycan complex, causing X-linked intermediate Charcot-Marie-Tooth disease with abnormal myelin thickness in hemizygous men [PMID:38513194]. A separate loss-of-function study places DRP2 as a restraint on lung adenocarcinoma progression acting through the epithelial-mesenchymal transition pathway [PMID:40360616].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005654 nucleoplasm
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** PRX, DAG1
- **complexes:** periaxin-DRP2-dystroglycan complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1996 | Medium | DRP2 was identified as a novel member of the dystrophin protein family, encoded by a 45 kb gene localized to Xq22, expressed principally in the brain and spinal cord, and predicted to be similar in overall structure to the Dp116 dystrophin isoform. | PMID:8640231 | Nature genetics |
| 1997 | Medium | Drp2 is expressed throughout the central nervous system (including cerebral cortex, hippocampus, and cerebellum) and in several peripheral tissues (eye, kidney, oesophagus, colon), with CNS expression overlapping substantially with regions expressing dystroglycan (Dag1) and various dystrophin isoforms, raising the possibility that DRP2 is a component of neuronal dystrophin-associated complexes. | PMID:9245586 | Journal of molecular biology |
| 2000 | Medium | DRP2 protein is associated with brain membrane fractions and is highly enriched in the postsynaptic density, with immunohistochemistry showing a punctate distribution on neuronal dendrites and neuropil, particularly concentrated in brain regions involved in cholinergic synaptic transmission. | PMID:11083927 | Molecular and cellular neurosciences |
| 2012 | High | Drp2 and periaxin together form Cajal bands in Schwann cells as part of a dystroglycan complex at abaxonal appositions; periaxin-Drp2 interaction is required for Drp2 phosphorylation, and loss of Drp2 disrupts appositions and Cajal bands, leading to focal hypermyelination and concomitant demyelination. However, unlike periaxin loss, Drp2 loss does not reduce internodal lengths or nerve conduction velocity, indicating that periaxin regulates Schwann cell elongation independently of its role in the dystroglycan complex. All dystroglycan complexes in Schwann cells use uncleaved β-dystroglycan. | PMID:22764250 | The Journal of neuroscience |
| 2024 | Medium | Germline truncating variants in DRP2 disrupt the periaxin-DRP2-dystroglycan complex and cause an X-linked intermediate Charcot-Marie-Tooth disease in hemizygous men; immunostaining of intradermal nerve fibers demonstrated absence of DRP2 protein and electron microscopy revealed abnormal myelin thickness. | PMID:38513194 | Neurology |
| 2025 | Medium | DRP2 knockdown in LUAD cells accelerated cancer progression via the epithelial-mesenchymal transition (EMT) pathway, as demonstrated by in vitro proliferation, migration, and flow cytometry assays, and in vivo mouse xenograft and metastasis models. | PMID:40360616 | Scientific reports |

## Citations

- PMID:11083927
- PMID:22764250
- PMID:38513194
- PMID:40360616
- PMID:8640231
- PMID:9245586
