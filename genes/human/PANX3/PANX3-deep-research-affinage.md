---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PANX3
affinage_run_date: 2026-06-10T05:19:53
uniprot_accession: Q96QZ0
self_evaluation_pairwise: win
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PANX3 (human)

## Current model (mechanistic narrative)

PANX3 is a channel-forming pannexin that releases ATP and supports dye uptake with functional properties closely matching PANX1, enabling it to compensate for PANX1 loss in shared channel contexts [PMID:29780304]. In skeletal and connective tissues PANX3 governs cellular responses to developmental and mechanical cues: its global loss delays neonatal endochondral ossification with compensatory Panx1 upregulation [PMID:31202927], and it drives adaptive hypertrophic responses in the intervertebral disc to mechanical stress, controlling expression of Acan, Col1a1, Mmp13, and Runx2 [PMID:33499145]. PANX3 is required for bone fracture healing, where it is upregulated in the callus and coordinates the inflammatory response, type-H vessel formation, and glucose/energy metabolism, the last linked to the glucose-lowering adipokine C1QTNF3 [PMID:41857514]; consistent with this metabolic role, neonatal Panx3-deficient mice show elevated serum C1QTNF3 and hypoglycemia [PMID:31202927, PMID:41857514]. In skin, PANX3 maintains epidermal architecture by stabilizing E-cadherin and sustaining Wnt signaling, supporting keratinocyte adhesion, barrier integrity, and inflammatory homeostasis [PMID:36813158]. In oral squamous cell carcinoma, PANX3 acts as a tumor suppressor by promoting ferroptosis through inhibition of AKT/mTOR signaling and downregulation of GPX4 and SLC7A11 [PMID:40441467].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140104 molecular carrier activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-5357801 Programmed Cell Death, R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2018 | Medium | PANX3 channels exhibit similar dye uptake and ATP release properties to PANX1, demonstrated by in vitro channel assays comparing the two pannexins directly, suggesting functional equivalence as membrane channels. | PMID:29780304 | Frontiers in molecular neuroscience |
| 2018 | Low | PANX3 was validated as a direct target gene of miR-367 by luciferase reporter assay; downregulation of miR-367 increased PANX3, β-catenin, and Wnt5b expression and promoted osteoblast proliferation and migration, placing PANX3 upstream of the Wnt/β-catenin pathway in fracture healing. NOTE: This paper has been retracted. | PMID:30556206 | Journal of cellular biochemistry |
| 2019 | High | Osteoblast-specific deletion of Panx3 (via Runx2-Cre) produced no detectable skeletal phenotype in postnatal bone remodeling, establishing that Panx3 expression in osteoblasts is dispensable for postnatal bone homeostasis. Ubiquitous Panx3 deletion caused a delay in endochondral ossification in neonates but not after weaning, accompanied by compensatory upregulation of Panx1, and newborn Panx3-deficient mice displayed significantly reduced serum glucose levels. | PMID:31202927 | Bone |
| 2020 | Medium | PANX3 was identified as a direct target of miR-431-5p by luciferase reporter assay; overexpression of PANX3 reversed the anti-tumor effects of miR-431-5p (apoptosis induction, proliferation/migration/invasion inhibition) in osteosarcoma cells, placing PANX3 downstream of miR-431-5p in osteosarcoma tumorigenesis. | PMID:32982413 | Cancer management and research |
| 2021 | Medium | Loss of Panx3 in knockout mice reduced gene expression of Acan, Col1a1, Mmp13, and Runx2 in the aged intervertebral disc, altered COLX localization, and suppressed formation of hypertrophic cells in the annulus fibrosus following IVD injury, indicating that Panx3 mediates adaptive cellular hypertrophic responses to mechanical stress in the disc. | PMID:33499145 | International journal of molecular sciences |
| 2023 | High | Global Panx3-knockout mice show reduced E-cadherin stabilization, diminished Wnt signaling, impaired keratinocyte cell-cell and cell-matrix adhesion, reduced epidermal barrier function, and increased inflammatory signaling in the epidermis, establishing PANX3 as required for skin architecture, adhesion, barrier integrity, and inflammatory homeostasis. | PMID:36813158 | The Journal of investigative dermatology |
| 2025 | Medium | Overexpression of Panx3 in oral squamous cell carcinoma cells promotes ferroptosis and inhibits proliferation, migration, and invasion by suppressing AKT/mTOR signaling, as shown by decreased P-AKT, P-mTOR, GPX4, and SLC7A11 and increased ACSL4; the ferroptosis effect was rescued by the AKT activator SC79, and xenograft assays confirmed tumor suppression. | PMID:40441467 | Cellular signalling |
| 2026 | High | Panx3 expression is upregulated in the fracture callus during healing; Panx3-deficient mice show severely impaired bone regeneration, dysregulated inflammatory response, decreased type-H vessel formation, and differential expression of glucose metabolism genes including C1qtnf3 (a glucose-lowering adipokine). Neonatal Panx3-deficient mice exhibit three-fold elevated serum C1QTNF3 and hypoglycemia, linking Panx3 to energy metabolism regulation during bone repair. | PMID:41857514 | Molecular medicine (Cambridge, Mass.) |

## Citations

- PMID:29780304
- PMID:30556206
- PMID:31202927
- PMID:32982413
- PMID:33499145
- PMID:36813158
- PMID:40441467
- PMID:41857514
