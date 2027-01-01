---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/IFNE
affinage_run_date: 2026-06-10T01:55:22
uniprot_accession: Q86WN2
self_evaluation_pairwise: win
n_discoveries: 16
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for IFNE (human)

## Current model (mechanistic narrative)

IFN-epsilon (IFNE) is a constitutively expressed type I interferon distinguished from other type I IFNs by its restricted, hormonally regulated production in epithelial tissues rather than pathogen-inducible expression in hematopoietic cells [PMID:15233997, PMID:35862222]. It is uniquely and constitutively expressed in the epithelium of the female reproductive tract, where endometrial expression varies cyclically under progesterone control via the progesterone receptor acting on the IFNE promoter [PMID:35862222], and is likewise constitutively produced by spermatogenic cells, Leydig cells, and macrophages of the testis [PMID:39621805]. IFNε binds IFNAR1 and IFNAR2 and signals through the JAK-STAT pathway, activating STAT1/2 and inducing interferon-stimulated genes, but with lower receptor affinity and weaker, more transient signaling than IFNα or IFNβ [PMID:31734130, PMID:36897927, PMID:42117770]; its ISG transcriptional output resembles IFNλ while lacking the proinflammatory signature of IFNα [PMID:36897927]. Functionally, IFNε provides continuous mucosal innate immune surveillance: it restricts vaginal and testicular Zika virus infection in vivo, with IFNε-deficient mice showing route-specific susceptibility rescued by recombinant IFNε, and its constitutive expression escapes antagonism by ZIKV non-structural proteins that suppress IFNβ and IFNλ [PMID:36897927, PMID:37954158, PMID:39621805]. It also impairs HIV infection post-entry by upregulating restriction factors including IFITM3 [PMID:28045025] and suppresses HPV infection in keratinocytes, where IFNE mRNA is subject to WTAP-mediated m6A modification [PMID:37516644]. Loss of IFNE through 9p21.3 deletion in tumors drives immune evasion: IFNε is the primary type I IFN signal mediating CXCL9/10 expression in dendritic cells, macrophages, and neutrophils, and its loss reduces CD8 T-cell infiltration [PMID:39725169]. In cancer cells, IFNE expression is further regulated through a PERK-LCN2 axis [PMID:37321037].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** IFNAR1, IFNAR2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | Medium | Mouse Ifne1 (IFN-epsilon) was identified as a novel type I IFN gene within the type I IFN locus on chromosome 4, with expression restricted to ovaries and uterus but not hematopoietic tissues, establishing its unusual tissue-specific constitutive expression pattern. | PMID:15233997 | Genomics |
| 2013 | Medium | Recombinant canine IFN-epsilon activated the JAK-STAT signaling pathway, demonstrated antiviral activity on homologous and heterologous animal cells in vitro, showed anti-proliferative activity on canine tumor cells in a dose-dependent manner, and exhibited natural killer cell cytotoxicity activity (though ~16-fold less potent than IFN-alpha7). | PMID:23964570 | Journal of interferon & cytokine research |
| 2017 | Medium | Human IFN-epsilon impairs HIV infection at stages post-entry and up to translation of viral proteins; upregulates host restriction factors (including IFITM3) at levels comparable to IFNα and IFNβ; and reduces infectivity of progeny virions. | PMID:28045025 | Immunology and cell biology |
| 2018 | Medium | IFNE is constitutively expressed in equine endometrial luminal and glandular epithelial cells, with significantly higher expression during diestrus and pregnancy (progesterone-dominated phases) compared to anestrus or estrus, indicating progesterone-dependent regulation of IFNE in equine endometrium. | PMID:29807828 | Animal reproduction science |
| 2019 | Medium | IFN-epsilon protein binds to IFNAR1 and IFNAR2 receptors and signals via the JAK-STAT pathway, but with lower affinity for receptor binding and less potent signal transduction compared to IFNα or IFNβ subtypes in vitro. In vivo, IFNε regulates mucosal immune responses and protects from bacterial and viral infections through a mechanism distinct from other type I IFNs. | PMID:31734130 | Seminars in immunology |
| 2019 | Medium | IFNE is pseudogenized in African and Asian pangolin species, and RNA-seq analysis of SARS-CoV-related coronavirus-infected pangolin skin confirmed that interferon-related responses were not upregulated, consistent with loss of IFNE function specifically impairing epithelial innate immune responses. | PMID:27510566, PMID:38195813 | Genome research / Scientific reports |
| 2019 | Low | Recombinant camel IFNε inhibited survival of human breast cancer cell lines (MDA-MB-231 and MCF-7) in a dose-dependent manner, associated with increased caspase-3 expression in MDA-MB-231 cells, demonstrating anti-tumor/pro-apoptotic activity. | PMID:31490936 | PloS one |
| 2022 | High | In the human female reproductive tract (hFRT), IFN-epsilon is uniquely and constitutively expressed in the epithelium, with cyclical variation in endometrial epithelium regulated by progesterone (via the progesterone receptor acting on the IFNE promoter), but not in distal FRT epithelia. IFNε stimulated IFN-regulated genes in FRT epithelium. | PMID:35862222 | JCI insight |
| 2023 | High | IFNε is required for protection against Zika virus (ZIKV) in the female reproductive tract (FRT): IFNε-/- mice showed increased susceptibility; intravaginal recombinant IFNε rescued susceptibility; neutralizing antibody against endogenous IFNε abolished protection. IFNε activated STAT1/2 pathways similarly to IFNα and λ, but its constitutive expression was not antagonized by ZIKV NS proteins (unlike IFNβ and λ). IFNε induced a transcriptome response similar to IFNλ but lacking the proinflammatory gene signature of IFNα. | PMID:36897927 | PLoS pathogens |
| 2023 | High | IFNε restricts vaginal ZIKV infection in vivo; IFNε-deficient mice showed increased susceptibility to vaginal but not subcutaneous ZIKV infection, indicating FRT-specific protection. IFNε deficiency caused abnormalities in the epithelial border of the cervicovaginal tract. Intravaginal recombinant IFNε protected Ifnε-/- mice and highly susceptible Ifnar1-/- mice, demonstrating IFNAR1-independent protective activity. | PMID:37954158 | PNAS nexus |
| 2023 | Medium | WTAP, an m6A writer enzyme, promotes m6A modification of IFNE mRNA in keratinocytes; HPV infection alters m6A modifications of IFNE through a WTAP-dependent mechanism. IFNε suppressed susceptibility to HPV infection directly in keratinocytes. | PMID:37516644 | Journal of dermatological science |
| 2023 | Medium | LCN2 (Lipocalin-2) regulates IFNE expression in prostate cancer cells; CRISPR/Cas9 knockout of LCN2 in PC3 cells or transient overexpression in LNCaP cells altered IFNE expression and activated JAK/STAT pathway and ISG expression. PERK kinase inhibition in PC3-LCN2-KO cells increased constitutive IFNE expression and STAT1 phosphorylation, identifying a PERK-LCN2-IFNE regulatory axis. | PMID:37321037 | European journal of cell biology |
| 2024 | High | IFNε is constitutively expressed by meiotic and post-meiotic spermatogenic cells, Leydig cells, and macrophages in mouse and human testes. IFNε-/- mice were more susceptible to Zika virus-induced inflammation and damage of testis and epididymis. Exogenous IFNε treatment reduced viral burden in human testicular cells by inducing ISG expression and reducing inflammatory gene expression, with greater efficacy when administered prior to infection. | PMID:39621805 | PLoS pathogens |
| 2024 | High | IFNE loss (9p21.3 deletion) is causally linked to immune evasion in tumors: engineered syntenic deletions including IFNE (ΔL) versus without (ΔS) in mouse models revealed IFNε as the primary IFN-I signal mediating CXCL9/10 expression in dendritic cells, macrophages, and neutrophils. IFNE was the most highly expressed and suppressed IFN-I gene in head and neck squamous cell carcinoma with 9p21.3 loss, and was directly linked to effector T-cell (CD8) suppression. | PMID:39725169 | Journal of thoracic oncology |
| 2026 | Medium | Recombinant human IFNε (rhIFNε) induced an antiviral state against RSV clinical isolate and Sendai virus in airway epithelial cells, but not SARS-CoV-2 under conditions tested. IFNε induced similar ISGs as IFNβ1 but with reduced potency (higher IC50) and a transient temporal expression profile distinct from IFNβ1 and IFNλ1. IFNE expression is diminished in newborn versus 1-year-old nasal epithelial cell cultures. | PMID:42117770 | Journal of virology |
| 2026 | Low | IFNε expression is upregulated in keratinocytes treated with anti-Dsg3 antibodies (pemphigus model), and JAK inhibitors reduced anti-Dsg antibody-induced STAT1/STAT3 activation and cell dissociation, placing IFNE expression downstream of anti-Dsg antibody-induced loss of epidermal integrity. | PMID:41491145 | Inflammation |

## Citations

- PMID:15233997
- PMID:23964570
- PMID:27510566
- PMID:28045025
- PMID:29807828
- PMID:31490936
- PMID:31734130
- PMID:35862222
- PMID:36897927
- PMID:37321037
- PMID:37516644
- PMID:37954158
- PMID:38195813
- PMID:39621805
- PMID:39725169
- PMID:41491145
- PMID:42117770
