---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/IFNL3
affinage_run_date: 2026-06-14T21:10:21+00:00
uniprot_accession: Q8IZI9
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

# Affinage mechanistic annotation for IFNL3 (human)

## Current model (mechanistic narrative)

IFNL3 (IFN-λ3/IL-28B) is a type III interferon that drives antiviral and antiproliferative responses by engaging the membrane-bound IFN-λR1/IL-10RB receptor and inducing interferon-stimulated gene programs [PMID:32353085, PMID:36122903]. It binds its receptor directly on primary human B cells and CD8+ T cells but not on monocytes, neutrophils, NK cells, or resting CD4+ T cells; TCR stimulation upregulates IFNLR1 on CD4+ T cells to confer responsiveness and HIV-1 restriction, while a soluble IFN-λR1 splice variant acts as a decoy that dampens ISG induction [PMID:32353085]. Across epithelial and immune targets it induces a canonical ISG signature (ISG15, OAS1, IFITM3, Mx1) and suppresses replication of diverse viruses including PRRSV, PRV, HBV, and coronaviruses [PMID:33115475, PMID:36122903, PMID:32070272]. During alphacoronavirus (TGEV) infection, IFN-λ3 production is driven by the RIG-I/MDA5 (RLR) pathway and, via viral nsp1 (residues 85–102), by NF-κB activation through the PERK-eIF2α unfolded protein response [PMID:36448799]. Its expression is negatively regulated post-transcriptionally by the EBV miRNA miR-BART7-3p, which directly targets the IFNL3 3'-UTR [PMID:38126030]. Beyond its antiviral role, IFN-λ3 synergizes with sorafenib to induce mitochondrial dysfunction, ROS, and apoptosis in hepatocellular carcinoma models [PMID:28122304].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** IFNLR1, IL10RB
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Low | IFN-λ3 (IL28B) rs12979860 CC genotype is associated with significantly higher HCV RNA levels during early acute infection (first two months), suggesting the favorable CC genotype paradoxically permits greater viral replication in acute infection, which may subsequently drive stronger immune-mediated clearance. | PMID:25256151 | Journal of clinical virology |
| 2017 | Medium | IFN-λ3 combined with sorafenib synergistically suppresses HCC cell viability, promotes loss of mitochondrial membrane potential, induces ROS production, and reduces tumor growth in a subcutaneous xenograft model, with induction of apoptosis exceeding either treatment alone. | PMID:28122304 | Biomedicine & pharmacotherapy |
| 2020 | High | IFN-λ3 directly binds membrane-bound IFN-λR1/IL-10RB receptor on primary human B cells and CD8+ T cells, upregulating interferon-stimulated genes (ISGs), but not in monocytes, neutrophils, NK cells, or CD4+ T cells. A soluble splice variant of IFN-λR1 (sIFN-λR1) acts as a decoy receptor that significantly reduces ISG induction when added with IFN-λ3 to PBMCs or liver epithelial cells. TCR stimulation upregulates membrane-bound IFNLR1 in CD4+ T cells, enabling IFN-λ3 responsiveness and inhibition of HIV-1 infection. | PMID:32353085 | PLoS pathogens |
| 2020 | Medium | IFN-λ3 inhibits PRRSV replication in primary porcine alveolar macrophages (PAMs) in a dose- and time-dependent manner, reducing virus yields by four orders of magnitude at 1000 ng/ml. The antiviral effect is accompanied by induction of ISG15, OAS1, IFITM3, and Mx1 expression in PAMs. | PMID:33115475 | BMC veterinary research |
| 2020 | Medium | A liver-specific minicircle DNA vector (MC.IFNλ3) expressing IFN-λ3 under an ApoE hepatocyte-specific promoter suppresses HBV antigen expression and DNA replication in HepG2.2.15 cells via activation of ISG expression. | PMID:32070272 | BMC molecular and cell biology |
| 2022 | Medium | IFN-λ3 production induced by transmissible gastroenteritis virus (TGEV, an alphacoronavirus) is regulated by the classical RIG-I/MDA5 (RLR) pathway, whereas IFN-λ1 production is not. Additionally, TGEV nsp1 protein induces both IFN-λ1 and IFN-λ3 via NF-κB activation through the PERK-eIF2α unfolded protein response (UPR) pathway; this activity maps to amino acids 85–102 of nsp1 and depends on eIF2α phosphorylation and nuclear translocation of NF-κB. IFN-λ3 showed greater antiviral activity against TGEV than IFN-λ1 in IPEC-J2 cells. | PMID:36448799 | Journal of virology |
| 2022 | Medium | Porcine IFN-λ3 inhibits pseudorabies virus (PRV) replication in PK-15 cells in a dose-dependent manner; overexpression of the IFN-λ3 receptor (IFNLR) also restricts PRV titre. IFN-λ3 upregulates ISG15, OAS1, IFITM3, and Mx1 at both mRNA and protein levels, and specifically induces IFN-γ mRNA but not IFN-α or IFN-β. | PMID:36122903 | Veterinary medicine and science |
| 2023 | Medium | EBV-encoded miRNA miR-BART7-3p directly targets the 3'-UTR of IFNL3 mRNA, suppressing IFNL3 expression. The precise binding site was identified by luciferase reporter assays, and the effect was validated in human cell lines and EBV-positive tissue specimens. | PMID:38126030 | Oncoimmunology |

## Citations

- PMID:25256151
- PMID:28122304
- PMID:32070272
- PMID:32353085
- PMID:33115475
- PMID:36122903
- PMID:36448799
- PMID:38126030
