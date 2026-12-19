---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TSKU
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q8WUA8
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for TSKU (human)

## Current model (mechanistic narrative)

TSKU (Tsukushi) is a secreted, liver-derived small leucine-rich repeat proteoglycan (SLRP) that functions as a hepatokine coupling nutritional and hormonal signals to peripheral metabolism, musculoskeletal development, and tissue homeostasis [PMID:30271858, PMID:34183373, PMID:35025761]. Hepatic TSKU expression and circulating TSKU are induced by feeding under control of melanocortin-4 receptor (MC4R) signaling, and TSKU acts downstream of this central circuit: its ablation in MC4R-deficient mice restores energy balance, relieves hyperphagia, augments brown-fat thermogenic gene expression, and protects against diet-induced steatohepatitis, while increasing feeding-induced c-Fos activation in the hypothalamic paraventricular nucleus [PMID:34183373]. In the musculoskeletal system, TSKU is required for normal longitudinal bone growth, where it directs growth-plate chondrocyte differentiation by sustaining early and restraining mid-to-late chondrogenic gene programs [PMID:30271858], and for maintaining skeletal muscle mass, slow-twitch myofiber gene expression, neuromuscular junction integrity, and post-injury regeneration, with its action restricted to a developmental window since adult re-expression fails to rescue myofiber defects [PMID:35025761]. In hepatocytes, TSKU lies downstream of HIF1α in the control of cellular lipid accumulation and additionally regulates expression of vitamin D-metabolizing enzymes [PMID:39832609, PMID:bio_10.1101_2024.07.24.604883]. The molecular partners and biochemical mechanism by which secreted TSKU transduces these effects have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** *(none)*
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2019 | Medium | TSK (Tsukushi) is a hepatokine secreted by the liver. Genetic deletion (TSK-null mice) or overexpression of TSK did not affect thermogenic gene expression in brown adipose tissue, sympathetic innervation markers, body weight, body temperature, or glucose homeostasis, indicating that TSK is not a significant regulator of BAT thermogenesis under the conditions tested. | PMID:31767170 | Molecular metabolism |
| 2017 | Medium | TSK (Tsukushi), a secreted small leucine-rich repeat proteoglycan (SLRP), is required for normal bone elongation and bone mass. TSK-deficient (TSK−/−) mice showed decreased weight, short stature, and reduced longitudinal bone growth at 3 weeks. In vitro siRNA knockdown of TSK in a chondrogenic cell line caused down-regulation of early chondrogenic marker genes and up-regulation of mid-to-late chondrogenic markers, placing TSK as a modulator of growth plate chondrocyte differentiation. | PMID:30271858 | Regenerative therapy |
| 2021 | High | Hepatic TSK expression and plasma TSK concentrations are induced by feeding and are regulated by melanocortin-4 receptor (MC4R) signaling. TSK inactivation in MC4R-knockout mice restores energy balance, ameliorates hyperphagia, enhances thermogenic gene expression in brown fat, reduces obesity-associated inflammation in liver and adipose tissue, and protects against diet-induced nonalcoholic steatohepatitis. TSK ablation also augments feeding-induced c-Fos expression in the paraventricular nucleus of the hypothalamus, indicating cross talk between TSK and the central melanocortin circuit. | PMID:34183373 | Diabetes |
| 2022 | High | TSK (Tsukushi) secreted by the liver is required for maintaining skeletal muscle mass, contractile (slow-twitch) myofiber gene expression, grip strength, and exercise endurance. TSK-null mice show selective impairment of myofibrillar genes characteristic of slow-twitch fibers and abnormal neuromuscular junction formation. TSK-null mice also exhibit diminished muscle regeneration after cardiotoxin injury. AAV-mediated TSK overexpression in adult mice failed to rescue these myofiber defects, suggesting developmental-stage-restricted action. | PMID:35025761 | JCI insight |
| 2025 | Medium | HIF1α inhibitor (KC7F2) up-regulates TSKU expression in hepatocytes in vitro and in a CDAHFD-induced NASH mouse model, and the resulting increased TSKU leads to hepatocellular lipid accumulation; siRNA knockdown of TSKU in hepatocytes reverses the KC7F2-induced lipid accumulation, placing TSKU downstream of HIF1α in hepatic lipid metabolism. | PMID:39832609 | Archives of biochemistry and biophysics |
| 2024 | Medium | A novel PXR-inducible enhancer of TSKU was identified in human hepatocytes by CAGE-based transcription initiation profiling and validated by CRISPR/Cas9 knockout. Additionally, siRNA-mediated knockdown of TSKU unexpectedly reduced the expression of vitamin D-metabolizing enzymes in hepatocytes, revealing a functional role for TSKU in regulating this metabolic pathway. | PMID:bio_10.1101_2024.07.24.604883 | bioRxiv (preprint) |

## Citations

- PMID:30271858
- PMID:31767170
- PMID:34183373
- PMID:35025761
- PMID:39832609
- PMID:bio_10.1101_2024.07.24.604883
