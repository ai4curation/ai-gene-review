---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GSN
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: P06396
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 12
citation_count: 11
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GSN (human)

## Current model (mechanistic narrative)

Gelsolin (GSN) is a calcium-regulated actin-remodeling protein that, through isoform-specific control of filament dynamics, governs cancer cell motility, invasion, and the epithelial-mesenchymal transition [PMID:30148861, PMID:40597347]. Multiple GSN isoforms exert non-redundant functions: a secretory isoform drives invasiveness while cytosolic isoforms promote filopodia formation and 2D migration and reduce filamentous actin levels [PMID:40597347]. In carcinoma cells GSN promotes invasion and metastasis through an actin-CD44-MMP chain in which GSN physically interacts with MMP14 to activate MMP2, with CD44 as a transfer node [PMID:36192574], and it reprograms cells toward a mesenchymal state by downregulating epithelial markers and upregulating mesenchymal markers [PMID:30148861]. GSN mRNA stability and protein output are controlled post-transcriptionally by hnRNPK binding to the GSN 3'-UTR, an axis required for cancer cell migration [PMID:30771276]. In cardiomyoblasts GSN induces hypertrophy via p38/GATA-4 signaling downstream of TGF-β and, under hypoxia, drives apoptosis by augmenting HIF-1α while suppressing p-Akt/Bcl-2 survival signaling and activating caspase-3 [PMID:24505034, PMID:27193608]. Secreted/plasma gelsolin additionally inhibits Aβ-induced toxicity, with loss-of-function frameshift mutations abolishing this protection [PMID:36650038].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005829 cytosol, GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-1643685 Disease, R-HSA-168256 Immune System
- **partners:** MMP14, CD44, HNRNPK
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | GSN overexpression in H9c2 cardiomyoblast cells induces cardiac hypertrophy and increases BNP expression via the p38/GATA-4 signaling pathway; pharmacological inhibition of p38 (SB203580) or GSN siRNA knockdown suppressed gelsolin-induced hypertrophy, establishing p38 and GATA-4 as downstream effectors of GSN. | PMID:24505034 | Molecular and cellular biochemistry |
| 2016 | Medium | GSN overexpression in H9c2 cardiomyoblasts under hypoxia augments HIF-1α expression and reduces p-Akt and Bcl-2 survival signaling, promoting caspase-3 activation and cell death; GSN knockdown attenuated hypoxia-induced activated caspase-3 and cell death. | PMID:27193608 | Cell biochemistry and biophysics |
| 2017 | Medium | GSN overexpression (via lentiviral injection in EAE model) delayed disease onset and reduced severity; GSN siRNA knockdown in PC12 cells confirmed its anti-apoptotic function; vitamin D-mediated downregulation of GSN was found to occur through the vitamin D receptor (VDR), as shown by VDR gene interruption and overexpression experiments. | PMID:28377587 | Scientific reports |
| 2019 | Medium | hnRNPK binds to the 3'-UTR of GSN mRNA and positively regulates GSN mRNA and protein levels; hnRNPK knockdown reduced GSN expression and impaired cell migration in lung adenocarcinoma cells, and this migration defect was rescued by ectopic GSN expression, demonstrating that hnRNPK-driven migration is GSN-dependent. | PMID:30771276 | Biological chemistry |
| 2022 | Medium | GSN promotes hepatocellular carcinoma (HCC) invasion and metastasis through an actin-CD44-MMP axis: GSN interacts with MMP14 (co-immunoprecipitation) to activate MMP2, and CD44 acts as a key node in this transfer chain; competitive inhibition using MMP14 PEX fusion protein blocked CD44 binding and suppressed downstream MMP2 activation. | PMID:36192574 | Clinical & translational oncology |
| 2018 | Low | GSN overexpression in colorectal cancer cells (LoVo) increased invasion >2-fold, downregulated epithelial markers (E-cadherin, β-catenin, claudin-1, snail) and upregulated mesenchymal markers (N-cadherin, ZEB1), indicating GSN promotes EMT; GSN overexpression also downregulated autophagy proteins ATG5-12, ATG6/BECN1, ATG7 and ATG101. | PMID:30148861 | PloS one |
| 2018 | Low | TGF-β acts as an upstream activator of GSN-dependent cardiac hypertrophy in aging rats fed a high-fat diet; exogenous TGF-β inhibited GSN-dependent hypertrophy in H9c2 cells cultured with treated serum, placing TGF-β upstream of the GSN/p38 hypertrophy axis. | PMID:30240538 | Environmental toxicology |
| 2018 | Low | Functional characterization of an alternatively spliced GSN isoform (ASE-GSN) in head and neck squamous cell carcinoma showed that overall expression of either ASE-GSN or wild-type GSN inversely correlated with cell proliferation, while a high ratio of ASE-GSN to WT-GSN correlated with increased cellular invasion; changes in expression of either isoform caused compensatory changes in the other isoform. | PMID:30118659 | Translational research |
| 2025 | Medium | Three GSN isoforms (secretory A, cytosolic B, cytosolic C) are produced in melanoma cells; in GSN-knockout A375 cells restored with single isoforms: GSN-A increased invasiveness, GSN-C promoted filopodia formation and 2D migration, and both GSN-B and -C decreased filamentous actin levels, demonstrating non-redundant isoform-specific functions in actin regulation, motility, and invasion. | PMID:40597347 | Cancer cell international |
| 2025 | Low | Plasma gelsolin (pGSN) administration in a murine candidemia model reduced systemic and organ-specific inflammation, decreased blood fungal burden, prevented renal microabscess formation, enhanced phagocytic activity of human monocytes, and modulated monocyte reactive radical production (increasing nitric oxide, reducing hydrogen sulfide and ROS), demonstrating immunomodulatory and host-protective functions of secreted/plasma gelsolin. | — | bioRxiv |
| 2022 | Low | Macrophage-like synoviocytes (MLS) and fibroblast-like synoviocytes (FLS) both produce and secrete GSN into synovial fluid, as demonstrated by isolation, culture, and ELISA of conditioned medium; GSN concentrations are significantly reduced in osteoarthritis synovial fluid compared to healthy controls. | PMID:35327525 | Biomedicines |
| 2023 | Medium | GSN frameshift mutations (K346fs and P3fs) result in loss of function of GSN in inhibiting Aβ-induced toxicity, as shown by in vitro experiments; plasma and CSF GSN levels are elevated in AD patients and positively correlate with CSF Aβ42, suggesting a compensatory role for GSN in countering amyloid toxicity. | PMID:36650038 | Journal of neurology, neurosurgery, and psychiatry |

## Citations

- PMID:24505034
- PMID:27193608
- PMID:28377587
- PMID:30118659
- PMID:30148861
- PMID:30240538
- PMID:30771276
- PMID:35327525
- PMID:36192574
- PMID:36650038
- PMID:40597347
