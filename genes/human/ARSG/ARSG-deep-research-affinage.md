---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARSG
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q96EG1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 7
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARSG (human)

## Current model (mechanistic narrative)

ARSG is a lysosomal sulfatase that specifically removes 3-O-sulfate from glucosamine residues of heparan sulfate, acting at a defined step in the lysosomal catabolism of 3-O-sulfated heparan sulfate [PMID:34405855]. Its function depends on correct delivery to the lysosome: the protein matures through glycosylation, and pathogenic variants abolish sulfatase activity and/or block lysosomal trafficking by retaining the enzyme in the endoplasmic reticulum [PMID:12461688, PMID:33300174]. Loss of ARSG sulfatase activity is the established disease mechanism, causing a late-onset neuronal ceroid lipofuscinosis in dogs [PMID:20679209] and Usher syndrome type IV in humans, characterized by recurrent loss-of-function missense variants [PMID:35226187, PMID:39199020].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0005764 lysosome, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-1643685 Disease
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | Medium | ARSG encodes a 525 aa protein that, after transfection in Cos7 cells, produces a 62 kDa precursor protein that is glycosylated to a 70 kDa mature form localizing to the endoplasmic reticulum; no arylsulfatase activity was detectable against artificial substrates 4-methylumbelliferyl sulfate or p-nitrocatechol sulfate. | PMID:12461688 | European journal of human genetics : EJHG |
| 2010 | High | A p.R99H missense mutation in the vicinity of the catalytic domain of canine ARSG leads to a 75% decrease in sulfatase activity in transfected cells and leukocytes from affected dogs, establishing that ARSG sulfatase activity is required for neuronal homeostasis and that its deficiency underlies a late-onset neuronal ceroid lipofuscinosis. | PMID:20679209 | Proceedings of the National Academy of Sciences of the United States of America |
| 2020 | Medium | Pathogenic ARSG variants abolish sulfatase enzymatic activity and impede appropriate lysosomal localization of the protein, causing retention in the endoplasmic reticulum, establishing that correct lysosomal trafficking is required for ARSG function. | PMID:33300174 | Human mutation |
| 2021 | High | ARSG functions as a lysosomal 3-O-sulfatase that specifically removes 3-O-sulfate from glucosamine residues of heparan sulfate; this was demonstrated using a specific enzyme assay with sulfated monosaccharide substrates (glucosamine derivatives), recombinant ARSG, ARSG-overexpressing cells, and isolated lysosomes from wild-type versus Arsg knockout mice. The assay also determined the sequential order of sulfatase action in the lysosomal catabolism of 3-O-sulfated heparan sulfate. | PMID:34405855 | The Biochemical journal |
| 2022 | Medium | Novel pathogenic ARSG variants cause loss of sulfatase activity, as confirmed by functional experiments in transfected cells expressing mutant ARSG cDNA, further establishing that loss of ARSG sulfatase activity underlies Usher syndrome type IV. | PMID:35226187 | Human genetics |
| 2024 | Medium | Novel pathogenic ARSG missense variants cause complete loss of sulfatase enzymatic activity upon ectopic expression of mutated ARSG cDNA, further expanding the confirmed loss-of-function mechanism for Usher syndrome type IV. | PMID:39199020 | Clinical genetics |
| 2025 | Low | RBPJ upregulates ARSG expression in macrophages by diminishing the repressive H3K9me3 histone mark on the ARSG promoter, placing ARSG downstream of the RBPJ/Notch pathway in the epigenetic regulation of macrophage efferocytosis. | — | bioRxiv |

## Citations

- PMID:12461688
- PMID:20679209
- PMID:33300174
- PMID:34405855
- PMID:35226187
- PMID:39199020
