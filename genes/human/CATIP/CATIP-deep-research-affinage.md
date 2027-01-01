---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CATIP
affinage_run_date: 2026-06-09T22:57:17
uniprot_accession: Q7Z7H3
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 2
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CATIP (human)

## Current model (mechanistic narrative)

CATIP (C2orf62) is a conserved regulator of actin polymerization dynamics and ciliogenesis [PMID:24475127, PMID:32503832]. It physically interacts with TTC17 [PMID:24475127], and its depletion in human ciliated cells impairs actin polymerization and reduces the number of primary cilia without altering cilium length, coupling its actin function to cilia formation [PMID:24475127]. CATIP directly governs actin dynamics: overexpression of wild-type protein inhibits actin repolymerization following cytochalasin D washout in RPE cells, whereas a destabilizing p.Phe35Ile missense mutant loses this activity [PMID:32503832]. The C-terminal R2D2-like (RII dimerization/docking) domain is functionally important, as its overexpression in zebrafish produces ciliogenesis-related morphological defects [PMID:24475127]. Homozygous p.Phe35Ile mutation causes male infertility, with patient spermatozoa displaying axoneme structural abnormalities and disturbed F-actin distribution [PMID:32503832].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1852241 Organelle biogenesis and maintenance
- **partners:** TTC17
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | C2orf62 (CATIP) physically interacts with TTC17, as demonstrated by yeast two-hybrid and GST pull-down assays. | PMID:24475127 | PloS one |
| 2014 | Medium | Depletion of C2orf62 (CATIP) in human ciliated cells interferes with actin polymerization and reduces the number of primary cilia without changing their length, establishing a role for CATIP in actin organization and ciliogenesis. | PMID:24475127 | PloS one |
| 2014 | Medium | Overexpression of the C-terminal part of C2orf62 (CATIP) containing an R2D2-like (RII dimerization/docking) domain in zebrafish embryos produces morphological defects consistent with imperfect ciliogenesis, indicating this domain is functionally important. | PMID:24475127 | PloS one |
| 2020 | Medium | A missense mutation in CATIP (p.Phe35Ile) reduces protein stability compared to wild-type CATIP when expressed in HEK293 cells. | PMID:32503832 | Journal of medical genetics |
| 2020 | Medium | Overexpression of wild-type CATIP, but not the p.Phe35Ile mutant, inhibits actin repolymerization after cytochalasin D disruption in retinal pigment epithelium cells, demonstrating that CATIP directly regulates actin polymerization dynamics. | PMID:32503832 | Journal of medical genetics |
| 2020 | Medium | Spermatozoa from patients carrying the homozygous CATIP p.Phe35Ile mutation show axoneme structural abnormalities and disturbed F-actin distribution, linking CATIP function to sperm cytoskeletal integrity. | PMID:32503832 | Journal of medical genetics |

## Citations

- PMID:24475127
- PMID:32503832
