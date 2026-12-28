---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MAEL
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: Q96JY0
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

# Affinage mechanistic annotation for MAEL (human)

## Current model (mechanistic narrative)

MAEL is a germ-cell and cancer-associated protein that links transposon silencing and nuage/mitochondrial biology to oncogenic protein turnover and signaling [PMID:23412502, PMID:27926513, PMID:36866961]. In spermatogenic cells it localizes to nuage structures (intermitochondrial cement, perinuclear granules, chromatoid bodies) and co-localizes with MIWI, and in human spermatozoa it localizes to mitochondria where it binds GPX4 and UBL4B to support mitochondrial function and ATP production [PMID:23412502, PMID:36779514]. MAEL restrains retrotransposon activity in both germ cells and cancer cells, and its own expression is controlled by CpG-island promoter methylation: demethylation upregulates MAEL while targeted promoter hypermethylation suppresses it and de-represses LINE-1 [PMID:19693694, PMID:29095993, PMID:27926513]. In cancer, MAEL acts as an oncogene by promoting chaperone-mediated autophagy-dependent degradation of target proteins—it bridges the metabolic enzymes citrate synthase and fumarate hydratase to HSPA8 via its MAEL and HMG domains for lysosomal degradation, and similarly drives lysosomal degradation of the phosphatase ILKAP to amplify p38/CHK1/RSK2 phosphorylation [PMID:36866961, PMID:29371914]. MAEL further interacts with Snail to repress the E-cadherin promoter and promote EMT, transcriptionally activates PTGS2 to engage IL-8/AKT/NF-κB/STAT3 stemness and drug-resistance signaling, and protects genomic integrity such that its knockdown triggers ATM-dependent DNA damage responses, ROS accumulation, apoptosis, and senescence [PMID:27537253, PMID:35740546, PMID:27926513]. MAEL also associates with stress granule components including PABPC1 under oxidative stress [PMID:24189637].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005739 mitochondrion, GO:0005764 lysosome, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-162582 Signal Transduction, R-HSA-73894 DNA Repair, R-HSA-1643685 Disease
- **partners:** HSPA8, SNAIL, ILKAP, MIWI, GPX4, UBL4B, PABPC1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | Medium | The human MAEL gene is regulated by DNA methylation: its promoter contains a CpG island (-295 to +148), and treatment with the demethylating agent 5'-Aza-2-Deoxycytidine significantly upregulates MAEL expression in cancer cell lines. | PMID:19693694 | Molecular biology reports |
| 2013 | Medium | MAEL interacts with multiple stress granule (SG) components in cancer cells (PABPC1, YBX1, KHSRP, SYNCRIP, DDX39, ELAV1, EIF4A1, EIF3F confirmed by co-immunoprecipitation) and co-localizes with the SG marker PABPC1 in stress granules during oxidative stress. | PMID:24189637 | Oncology reports |
| 2013 | Medium | MAEL protein localizes in nuage structures (intermitochondrial cement, perinuclear granules, satellite bodies) and chromatoid bodies in rat spermatogenic cells, and co-localizes with MIWI in both nuage and non-nuage compartments, suggesting a functional interaction with MIWI during spermatogenesis. | PMID:23412502 | Histochemistry and cell biology |
| 2013 | Low | Mael knockdown by siRNA during early oogenesis disrupts fetal oocyte growth and differentiation in mouse fetal ovary explants, and also impairs germ-cell marker expression during embryonic stem cell differentiation into germ cells in vitro, indicating a functional role for Mael in oogenesis. | PMID:23410657 | Zygote |
| 2016 | Medium | MAEL interacts with the transcription factor Snail and inhibits E-cadherin promoter activity in colorectal cancer cells, promoting epithelial-mesenchymal transition. | PMID:27537253 | International journal of cancer |
| 2017 | Medium | MAEL promotes lysosome-dependent degradation of the protein phosphatase ILKAP in gastric cancer cells, leading to increased phosphorylation of ILKAP substrates p38, CHK1, and RSK2, thereby driving oncogenic signaling. | PMID:29371914 | Oncotarget |
| 2017 | Medium | MAEL knockdown in cancer cells induces ATM-dependent DNA damage response, leading to cancer-specific apoptosis and senescence accompanied by increased reactive oxygen species. MAEL also represses retrotransposon activity in cancer cells and its overexpression inhibits Ras-induced senescence, indicating oncogenic function via protection of genetic integrity. | PMID:27926513 | Oncotarget |
| 2017 | Medium | Experimental hypermethylation of the MAEL promoter region (-131 to +177) suppresses MAEL expression and de-represses LINE-1 (L1) retrotransposon activity in vitro, establishing that MAEL promoter methylation controls transposon silencing. | PMID:29095993 | Human reproduction |
| 2022 | Medium | MAEL transcriptionally activates PTGS2, which in turn stimulates IL-8 secretion and activation of AKT/NF-κB/STAT3 signaling to promote cancer stemness and sorafenib resistance in hepatocellular carcinoma cells. The suppressive effect of MAEL knockout was rescued by PTGS2 overexpression. | PMID:35740546 | Cancers |
| 2022 | Low | In lung cancer cells, morphine upregulates MAEL expression via the Nrf2/PTEN pathway (morphine up-regulates Nrf2 and down-regulates PTEN; PTEN reversal abolishes morphine-induced MAEL upregulation). MAEL silencing reverses morphine-induced upregulation of immune checkpoint molecules PD-L1, TGF-β, and IL-10, and partially restores CD8+ T cell killing activity. | PMID:36476246 | BMC pharmacology & toxicology |
| 2022 | Low | MAEL knockdown reduces expression of drug efflux transporters MRP and LRP in drug-resistant T-ALL cells, and MAEL overexpression enhances resistance to the Notch inhibitor LY411575, identifying MAEL as a promoter of drug resistance via regulation of MRP/LRP. | PMID:35488386 | Cancer medicine |
| 2023 | Medium | MAEL promotes degradation of citrate synthase (CS) and fumarate hydratase (FH) via chaperone-mediated autophagy (CMA): MAEL interacts with CS/FH through its MAEL domain and with HSPA8 through its HMG domain, thereby enhancing the binding affinity of CS/FH with HSPA8 and facilitating their transport to the lysosome for degradation. This degradation was suppressed by lysosome inhibitors (leupeptin, NH4Cl) but not by macroautophagy inhibitor 3-MA or proteasome inhibitor MG132, confirming CMA as the mechanism. | PMID:36866961 | The FEBS journal |
| 2023 | Medium | MAEL protein localizes to the mitochondria of ejaculated human spermatozoa. MAEL knockdown impairs mitochondrial function and reduces ATP production. MAEL directly binds to GPX4 and UBL4B, whose expression levels are positively correlated with MAEL in sperm and reduced in asthenozoospermic men. | PMID:36779514 | Andrology |

## Citations

- PMID:19693694
- PMID:23410657
- PMID:23412502
- PMID:24189637
- PMID:27537253
- PMID:27926513
- PMID:29095993
- PMID:29371914
- PMID:35488386
- PMID:35740546
- PMID:36476246
- PMID:36779514
- PMID:36866961
