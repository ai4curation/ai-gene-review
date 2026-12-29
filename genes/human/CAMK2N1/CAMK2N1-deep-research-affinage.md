---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CAMK2N1
affinage_run_date: 2026-06-09T22:57:17
uniprot_accession: Q7Z7J9
self_evaluation_pairwise: win
n_discoveries: 13
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CAMK2N1 (human)

## Current model (mechanistic narrative)

CAMK2N1 is an endogenous inhibitor of CaMKII that constrains a broad set of growth, inflammatory, and ion-handling programs by dampening CaMKII activity and its downstream effectors [PMID:33068700, PMID:38490509]. In cancer cells it acts as a tumor suppressor: re-expression arrests cells in G0/G1, induces apoptosis, and downregulates PI3K/AKT and MEK/ERK signaling in prostate cancer [PMID:25003983], suppresses E2F1-driven cyclin D/E transcription while inducing p27/KIP1 in hepatocellular carcinoma [PMID:33068700], inhibits Wnt/β-catenin signaling in colorectal carcinoma in a β-catenin-reversible manner [PMID:35998547], and suppresses AKT/mTOR signaling upstream of autophagy in non-small cell lung cancer [PMID:38490509]. CAMK2N1 translocates from nucleus to cytoplasm at stationary growth phase, where it executes its CaMKII-inhibitory function [PMID:33068700]. In the cardiovascular system, loss of Camk2n1 increases CaMKIIδ phosphorylation and amplifies CaMKIIδ-p38/JNK-driven NLRP3 inflammasome activation, worsening cardiac remodeling and arrhythmia after myocardial infarction [PMID:33746041]; in the kidney, Camk2n1 deletion raises UBA3/UBE2M and CUL3 RING ligase neddylation, promoting WNK4 degradation, reduced SPAK/OSR1 activation, and lower NaCl cotransporter phosphorylation, thereby lowering blood pressure [PMID:31327268, PMID:39798916]. CAMK2N1 expression is repressed at multiple levels: PRMT5 deposits repressive H4R3me2s/H3R8me2s marks on its promoter [PMID:35624451], DNMT1-mediated promoter hypermethylation silences it in a positive feedback loop with AKT/ERK [PMID:36755811], and miR-511-3p binds its 3'UTR to limit its anti-fibrotic action in the kidney [PMID:41176218]. In neurons, Camk2n1 mRNA is upregulated after LTP induction as a feedback element [PMID:32320502].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1640170 Cell Cycle, R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins
- **partners:** CAMK2, CAMK2D
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | CAMK2N1 inhibits AR expression and transactivation through CaMKII and AKT pathways in prostate cancer cells, forming an auto-regulatory negative feedback loop where AR activation down-regulates CAMK2N1 expression and CAMK2N1 in turn inhibits AR signaling. | PMID:25296973 | Oncotarget |
| 2014 | Medium | Re-expression of CAMK2N1 in prostate cancer cells reduced proliferation, arrested cells in G0/G1, induced apoptosis, and down-regulated IGF-1/ErbB2/VEGF downstream kinases PI3K/AKT and MEK/ERK signaling; conversely, CAMK2N1 knockdown had opposite effects. | PMID:25003983 | Oncotarget |
| 2019 | High | Camk2n1 knockout in spontaneously hypertensive rats reduced cardiorenal CaMKII activity, lowered blood pressure, enhanced nitric oxide bioavailability, and reduced left ventricular mass through altered hypertrophic networks; additionally, Camk2n1 deficiency reduced insulin resistance and visceral fat through altered cell cycle and complement pathways independent of CaMKII. | PMID:31327268 | Hypertension |
| 2020 | Medium | CAMK2N1 suppresses hepatocellular carcinoma cell proliferation by inhibiting E2F1-mediated transcriptional activity; silencing CAMK2N1 induced cyclins D/E expression while ectopic expression induced P27/KIP1 and suppressed the cell cycle. CAMK2N1 was found to translocate from the nucleus to the cytoplasm at the stationary growth phase, where it functions as a CaMK2 inhibitor. | PMID:33068700 | Cancer letters |
| 2020 | Medium | Camk2n1 mRNA (but not Camk2n2) is upregulated 60 minutes after LTP induction by high-frequency stimulation of Schaffer collaterals in rat hippocampal slices, with a graded positive correlation between LTP magnitude and Camk2n1 mRNA change. | PMID:32320502 | Synapse |
| 2021 | High | Camk2n1 inhibits CaMKIIδ phosphorylation in cardiomyocytes; loss of Camk2n1 (knockout mice) exacerbated NLRP3 inflammasome activation via the CaMKIIδ-p38/JNK pathway, leading to adverse cardiac remodeling and increased ventricular arrhythmia post-myocardial infarction. | PMID:33746041 | Free radical biology & medicine |
| 2022 | High | PRMT5 inhibits transcription of CAMK2N1 by depositing repressive histone marks H4R3me2s and H3R8me2s on the proximal promoter region of CAMK2N1 in prostate cancer cells. | PMID:35624451 | Molecular cancer |
| 2022 | Medium | CAMK2N1 suppresses colorectal carcinoma by inhibiting the Wnt/β-catenin pathway; CAMK2N1 overexpression lowered disheveled 2, phosphorylated GSK-3β, β-catenin, c-Myc, and cyclin D1 levels, and re-expression of β-catenin reversed CAMK2N1-mediated tumor suppression. | PMID:35998547 | Biochemical and biophysical research communications |
| 2023 | Medium | DNMT1-mediated DNA hypermethylation of the CAMK2N1 promoter suppresses CAMK2N1 expression in prostate cancer; CAMK2N1 downregulation in turn induces DNMT1 expression through activating AKT or ERK signaling, forming a positive feedback loop. Treatment with 5-Aza-CdR (demethylating agent) restored CAMK2N1 expression. | PMID:36755811 | Journal of oncology |
| 2024 | Medium | CAMK2N1 overexpression in non-small cell lung cancer cells decreased phosphorylated CaMK2, phosphorylated AKT, and phosphorylated mTOR levels; CAMK2 overexpression increased p-AKT and p-mTOR; inhibition of autophagy or activation of AKT signaling reduced CAMK2N1-mediated tumor suppression, placing CAMK2N1/CAMK2 upstream of the AKT/mTOR pathway. | PMID:38490509 | Gene |
| 2024 | Medium | CAMK2N1 overexpression in astrocytes decreased dendritic spines and worsened neurobehavioural outcomes after ischemic stroke in mice; LIFUS (low-intensity focused ultrasound) reduced CAMK2N1 expression in a specific astrocyte subcluster, associated with increased extracellular calcium and glutamatergic synaptogenesis. | PMID:38191183 | Stroke and vascular neurology |
| 2025 | High | Camk2n1 deletion in mice increased UBA3 and UBE2M levels, leading to enhanced CUL3 RING ubiquitin ligase neddylation (via CUL3/KLHL3 complex), which promoted proteasomal degradation of WNK4, decreased SPAK/OSR1 activation, and reduced NaCl cotransporter (NCC) phosphorylation and activity in the distal convoluted tubule, resulting in lower blood pressure. Conversely, Camk2n1 overexpression in HEK293 cells decreased UBA3, UBE2M, and CUL3 neddylation. | PMID:39798916 | European journal of pharmacology |
| 2025 | Medium | miR-511-3p binds the 3'UTR of CAMK2N1 and suppresses its expression; CAMK2N1 inhibits renal interstitial fibrosis, and CAMK2N1 overexpression reversed the pro-fibrotic effects of miR-511-3p overexpression. | PMID:41176218 | Life sciences |

## Citations

- PMID:25003983
- PMID:25296973
- PMID:31327268
- PMID:32320502
- PMID:33068700
- PMID:33746041
- PMID:35624451
- PMID:35998547
- PMID:36755811
- PMID:38191183
- PMID:38490509
- PMID:39798916
- PMID:41176218
