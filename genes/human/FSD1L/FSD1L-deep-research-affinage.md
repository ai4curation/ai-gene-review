---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FSD1L
affinage_run_date: 2026-06-09T23:54:44
uniprot_accession: Q9BXM9
self_evaluation_pairwise: 
faith_pct: 100.0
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

# Affinage mechanistic annotation for FSD1L (human)

## Current model (mechanistic narrative)

FSD1L is a microtubule-associated protein that links cell-cycle-coupled spindle organization to ciliogenesis in neural progenitors and photoreceptors [PMID:41720098, PMID:41720099]. During M phase it localizes to microtubules of the mitotic spindle, while in interphase it occupies the transition zone and axoneme of the primary cilium; bi-allelic loss-of-function disrupts the mitotic spindle, reduces ciliogenesis and ciliary length, drives premature differentiation of neural progenitors into neurons with increased cell death, and recapitulates ventricular dilation in mouse embryos, defining FSD1L as a cause of a neurodevelopmental syndrome [PMID:41720098]. In the retina FSD1L localizes along the photoreceptor axoneme, connecting cilium, and outer segment through a retina-enriched isoform containing an alternatively spliced exon (exon 10b), and bi-allelic disruption — including a deep intronic deletion that eliminates this exon — causes retinitis pigmentosa [PMID:41720099]. The biochemical activities of FSD1L beyond microtubule association have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005929 cilium, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-1852241 Organelle biogenesis and maintenance
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2026 | High | FSD1L localizes to microtubules of the mitotic spindle during M phase and to the transition zone and along the axoneme of the primary cilium during interphase in neural progenitor cells. Loss-of-function (bi-allelic pathogenic variants) causes failure of neural progenitor differentiation into premature neurons, impaired neurosphere formation, increased cell death, marked alterations of the mitotic spindle, and reduced ciliogenesis and ciliary length. Knockdown of Fsd1l in mouse embryos recapitulated ventricular dilation, and immunohistochemistry in human fetal tissue showed FSD1L localizes to neurons with commissural fate and projection neurons. | PMID:41720098 | American journal of human genetics |
| 2026 | Medium | FSD1L localizes along the photoreceptor microtubule axoneme, including the connecting cilium and outer segment, as demonstrated by immunofluorescence and ultrastructure expansion microscopy. A retina-enriched isoform includes an alternatively spliced exon (exon 10b), and a deep intronic 26 nt deletion causes absence of this exon in minigene assays and affected individual-derived lymphocytes. Bi-allelic disruption of FSD1L causes retinitis pigmentosa, supporting a role in intracellular trafficking in photoreceptors. | PMID:41720099 | American journal of human genetics |
| 2024 | Low | FSD1L was co-immunoprecipitated from mouse postnatal brain using the 12E8 antibody (which recognizes phospho-KXGS motifs in microtubule-associated proteins), together with tau/MAP2 and cytoskeletal proteins, suggesting FSD1L associates with microtubule-associated protein complexes in brain tissue. | PMID:38299702 | Biology open |

## Citations

- PMID:38299702
- PMID:41720098
- PMID:41720099
