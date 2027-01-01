---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FBRSL1
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9HCM7
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FBRSL1 (human)

## Current model (mechanistic narrative)

FBRSL1 is a nuclear chromatin-associated regulator required for craniofacial, neural crest, cardiac, and neural development, functioning through isoform-specific control of an epigenetic gene-expression program [PMID:32424618, PMID:38501224, PMID:40658195]. It associates with the transcription factor YY1 and binds upstream of the epigenetic regulators BRPF1 and KAT6A to regulate their expression; truncating FBRSL1 variants downregulate BRPF1 and KAT6A in patient-derived cells, and loss of Fbrsl1 disrupts brpf1 and kat6a expression in Xenopus [PMID:40658195]. FBRSL1 produces multiple isoforms, and its short N-terminal isoforms — which lack the AUTS2 domain — rather than the long isoform are the species required to rescue craniofacial development, neurite outgrowth, and first-heart-field development; patient-variant N-terminal isoforms fail to rescue [PMID:32424618, PMID:38501224]. Independently of its transcriptional role, FBRSL1 interacts with the splicing factor SF3B1 and influences mdm2 splicing: loss of Fbrsl1 causes mdm2 exon skipping with elevated p53 and cleaved caspase-3, and pharmacological p53 inhibition partially rescues the cranial neural crest and cartilage defects, indicating that FBRSL1 suppresses p53-mediated apoptosis during neural crest differentiation [PMID:41283296]. Truncating FBRSL1 variants are linked to a developmental disorder through patient-derived cell phenotypes and failure of patient-variant isoforms to rescue developmental defects in vertebrate models [PMID:32424618, PMID:38501224, PMID:40658195].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1266738 Developmental Biology
- **partners:** YY1, SF3B1
- **complexes:** PRC1.3, PRC1.5

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | Medium | FBRSL1 protein exists as multiple isoforms: two short N-terminal isoforms with ubiquitous expression in fetal tissues and a longer isoform. The short N-terminal isoforms, but not the long isoform, are required for craniofacial development and neurite outgrowth, as demonstrated by rescue experiments in Xenopus laevis Fbrsl1 knockdown embryos. The patient-derived N-terminal isoform containing p.Gln163* failed to rescue, while wild-type N-terminal isoform rescued the phenotype. | PMID:32424618 | Human genetics |
| 2021 | Low | Nuclear FBRSL1 is a component of Polycomb subcomplexes PRC1.3 and PRC1.5, which regulate gene expression via histone modification during developmental processes, cellular differentiation and proliferation. | PMID:34805182 | Frontiers in cell and developmental biology |
| 2024 | Medium | Fbrsl1 is required for heart development in Xenopus laevis, specifically for development of the first heart field (contributing to ventricle and atria) but not the second heart field (outflow tract). Morpholino-mediated knockdown caused severely hypoplastic hearts, rescued by human short N-terminal FBRSL1 isoform (containing an alternative exon, lacking the AUTS2 domain), but not by the long FBRSL1 isoform harboring the AUTS2 domain or by N-terminal isoforms carrying patient variants. | PMID:38501224 | Disease models & mechanisms |
| 2025 | Medium | FBRSL1 associates with the transcription factor YY1 and binds upstream of the epigenetic regulators BRPF1 and KAT6A, regulating their expression. Truncating FBRSL1 variants lead to downregulation of BRPF1 and KAT6A in patient-derived blood and fibroblasts. Loss of Fbrsl1 function in Xenopus laevis also disrupts brpf1 and kat6a expression patterns. | PMID:40658195 | Human genetics |
| 2025 | Medium | Loss of Fbrsl1 function in Xenopus laevis impairs cranial neural crest differentiation and cartilage formation, accompanied by increased p53 and cleaved caspase-3 expression and exon skipping in mdm2. FBRSL1 interacts with the splicing factor SF3B1, suggesting a direct role in mdm2 splicing. Pharmacological inhibition of p53 partially rescued the craniofacial phenotype, indicating that p53-mediated apoptosis underlies the neural crest defects. | PMID:41283296 | Disease models & mechanisms |
| 2025 | Low | Zebrafish fbrsl1 knockdown recapitulates neurodevelopmental abnormalities, epileptiform discharges, and cardiac dysfunction. Single-cell RNA sequencing showed high FBRSL1 expression in neural progenitors of 1-month-old organoids, supporting a role in neurodevelopment. | PMID:41232796 | Experimental neurology |
| 2017 | Low | Zebrafish fbrsl1 shows significant transcriptional complexity via alternative splicing and alternative promoter usage, and its expression is tightly regulated both spatially and developmentally, suggesting distinct functions from its paralogs auts2a, auts2b, and fbrs. | PMID:28626003 | G3 (Bethesda, Md.) |

## Citations

- PMID:28626003
- PMID:32424618
- PMID:34805182
- PMID:38501224
- PMID:40658195
- PMID:41232796
- PMID:41283296
