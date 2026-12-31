---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PKP1
affinage_run_date: 2026-06-10T06:43:35
uniprot_accession: Q13835
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for PKP1 (human)

## Current model (mechanistic narrative)

PKP1 (plakophilin-1) is a desmosomal plaque component required for epithelial cohesion and a regulator of epidermal differentiation, with additional roles in squamous carcinoma growth and metastasis [PMID:28507225, PMID:15086548]. Complete loss of PKP1 in human and canine epidermis through splice-site mutations abolishes the protein, producing intraepidermal separation, widened intercellular spaces, and abnormal desmosome ultrastructure with detached keratin filaments and redistributed desmoplakin, establishing it as essential for desmosome assembly and epithelial cohesion [PMID:15086548, PMID:22384142]. During epidermal differentiation, the kinase RIPK4 directly phosphorylates the N-terminal domain of PKP1, and this phosphorylation is essential for their shared role in differentiation and suppression of epidermal carcinogenesis [PMID:28507225]. Beyond adhesion, PKP1 carries out cytoplasmic functions in cancer cells: it enhances MYC protein translation by binding the MYC 5'-UTR with the translation initiation complex while MYC reciprocally transactivates the PKP1 promoter, forming a feedforward loop in squamous lung cancer [PMID:35182388], and it stabilizes the glycolytic enzyme PFKP by binding TRIM21 to block PFKP ubiquitination and proteasomal degradation, with PFKP mediating PKP1-driven proliferation [PMID:40890861]. In epithelial cancers, loss of PKP1 increases cell motility [PMID:22170739], whereas high PKP1 expression supports circulating tumor-cell cluster formation, shear-stress resistance, and PI3K/AKT- and integrin/FAK/ERK/ZEB1-mediated metastasis [PMID:34586853].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003723 RNA binding, GO:0045182 translation regulator activity, GO:0005198 structural molecule activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-1500931 Cell-Cell communication, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** RIPK4, TRIM21, PFKP, MYC
- **complexes:** desmosome

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2017 | High | RIPK4 (receptor-interacting serine-threonine kinase 4) directly phosphorylates the N-terminal domain of PKP1 during epidermal differentiation; loss of function of either Pkp1 or Ripk4 impairs skin differentiation and enhances epidermal carcinogenesis in vivo, and phosphorylation of PKP1's N-terminal domain by RIPK4 is essential for their role in epidermal differentiation. | PMID:28507225 | The EMBO journal |
| 2022 | Medium | PKP1 enhances MYC protein translation by binding to the 5'-UTR of MYC mRNA in conjunction with the translation initiation complex; conversely, MYC directly binds specific sequences within the PKP1 promoter to transcriptionally activate PKP1, forming a feedforward loop in squamous cell lung cancer. | PMID:35182388 | Cellular oncology (Dordrecht, Netherlands) |
| 2025 | Medium | PKP1 stabilizes platelet-type phosphofructokinase (PFKP), a key glycolytic enzyme, by binding to TRIM21 and preventing PFKP ubiquitination and proteasomal degradation; PKP1 depletion selectively reduces PFKP levels by enhancing its ubiquitination, and PFKP mediates the proliferative role of PKP1 in lung squamous cell carcinoma. | PMID:40890861 | Biomarker research |
| 2011 | Medium | PKP1 knockdown in Barrett's esophagus cell lines (which normally express PKP1) resulted in increased cell motility, indicating that PKP1 loss promotes cell migration and may contribute to disease progression via decreased desmosome assembly. | PMID:22170739 | Genes, chromosomes & cancer |
| 2021 | Medium | High expression of PKP1 (and DSC2) facilitates cancer cell cluster formation in circulation, activates PI3K/AKT/Bcl-2-mediated cell survival signaling, and maintains high vimentin expression to stimulate fibronectin/integrin β1/FAK/Src/MEK/ERK/ZEB1-mediated metastasis; PKP1 overexpression enhances resistance to fluid shear stress. | PMID:34586853 | Science advances |
| 2004 | Medium | Homozygous splice site mutations in PKP1 result in complete loss of plakophilin-1 protein in the epidermis, leading to intraepidermal separation, widening of intercellular spaces, and abnormal desmosome ultrastructure, establishing PKP1 as a critical desmosomal plaque component required for normal epidermal cohesion. | PMID:15086548 | The Journal of investigative dermatology |
| 2012 | Medium | A homozygous splice donor site mutation in intron 1 of canine PKP1 results in a premature stop codon and complete absence of plakophilin-1 protein, causing desmosomal abnormality (reduced number of partially formed desmosomes with detached keratin intermediate filaments) and redistribution of desmoplakin and keratins 10/14, phenocopying human ectodermal dysplasia-skin fragility syndrome. | PMID:22384142 | PloS one |

## Citations

- PMID:15086548
- PMID:22170739
- PMID:22384142
- PMID:28507225
- PMID:34586853
- PMID:35182388
- PMID:40890861
