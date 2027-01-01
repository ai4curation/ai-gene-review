---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/UNC5A
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q6ZN44
self_evaluation_pairwise: win
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for UNC5A (human)

## Current model (mechanistic narrative)

UNC5A is a netrin-1-dependence receptor that couples guidance cue sensing to cell-fate decisions, acting both as a chemorepulsion mediator and a pro-apoptotic effector [PMID:12598531, PMID:16829956, PMID:20372800]. Its death-inducing activity is transduced through the cytoplasmic ZU-5 domain and adjacent PEST sequence, which bind the MAGE-family protein NRAGE; this interaction is required for UNC5A-induced apoptosis in neuronal cells [PMID:12598531]. UNC5A is a direct p53 transcriptional target whose induction activates caspase-3-dependent apoptosis, and genetically it drives developmental neuronal apoptosis in the spinal cord independently of netrin-1 [PMID:16829956, PMID:20372800]. Surface availability of the receptor is controlled by a PICK1/PKCα-dependent internalization mechanism — engaging the C-terminal PDZ-binding motif — that removes UNC5A from the growth cone and can be triggered by adenosine A2bR signaling to convert netrin-1 repulsion into attraction [PMID:14672991, PMID:17995930]. Downstream of netrin-1, UNC5A drives spatiotemporally regulated Rac1 and RhoA activation governing neurite outgrowth, and forms a complex with the t-SNARE syntaxin-1 that is required for netrin-1-induced macropinocytosis and chemorepulsion [PMID:19755150, PMID:37829513]. In cancer, UNC5A behaves as a tumor suppressor: it restrains ERα/EGFR-driven luminal-to-basal breast cancer plasticity and metastasis [PMID:29720215], its loss permits netrin-1-driven NF-κB/c-Myc activation and glioma proliferation [PMID:28710382], and it is epigenetically silenced by O-GlcNAcylated EZH2 in colon cancer [PMID:33126652]. UNC5A is also embedded in stress and antiviral responses, being downregulated by the unfolded protein response to favor survival and restricting HCV through DAPK-dependent autophagy regulation [PMID:28783179, PMID:29277614].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-5357801 Programmed Cell Death, R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-5653656 Vesicle-mediated transport
- **partners:** NRAGE, PICK1, PRKCA, STX1A, FANCC, TP53, DAPK1
- **complexes:** UNC5A/PICK1/PKC complex, UNC5A-syntaxin-1 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | UNC5H1 (UNC5A) interacts with NRAGE (a MAGE family protein) via its ZU-5 domain and adjacent PEST sequence to mediate apoptosis. Chimeric UNC5H2/UNC5H3 receptors containing the UNC5H1 ZU-5 domain and PEST sequence gained NRAGE binding and increased apoptosis. UNC5H1-induced apoptosis requires endogenous NRAGE expression and is abrogated when NRAGE is downregulated. | PMID:12598531 | The Journal of biological chemistry |
| 2003 | High | Surface expression of UNC5H1 (UNC5A) on neurons is regulated by PICK1 and PKC. The C-terminal PDZ-binding motif of UNC5H1 interacts with the PDZ domain of PICK1. PKC activation induces formation of UNC5H1/PICK1/PKC complexes and specifically removes UNC5H1 (but not DCC) from the neuronal cell surface, inhibiting netrin-1-dependent growth cone collapse. | PMID:14672991 | The Journal of neuroscience |
| 2006 | High | UNC5A promotes neuronal apoptosis in the developing spinal cord in a netrin-1-independent manner. Unc5a knockout mice showed decreased apoptosis and increased neuron number in the spinal cord, while loss of netrin-1 did not affect spinal cord apoptosis levels. | PMID:16829956 | Nature neuroscience |
| 2007 | Medium | Adenosine A2b receptor (A2bR) activation triggers PKCα-dependent removal of UNC5A from the cell surface in a netrin-1-independent manner, reducing growth cone collapse in response to netrin-1 and converting repulsion to attraction. Netrin-1 itself does not bind A2bR or stimulate PKCα-dependent UNC5A surface loss. | PMID:17995930 | Journal of neurochemistry |
| 2009 | Medium | UNC5A activates RhoA and Rac1 downstream of netrin-1 to regulate neurite outgrowth. In N1E-115 neuroblastoma cells, UNC5A induces neurite outgrowth in a netrin-1- and Rac1-dependent manner; FRET imaging showed Rac1 is transiently activated at the leading edge during neurite initiation, while RhoA is active in the cell body and at the base of the leading process during later neurite extension. A UNC5A cytoplasmic tail deletion mutant still mediated neurite outgrowth, suggesting an extracellular/transmembrane-dependent component. | PMID:19755150 | Cellular signalling |
| 2010 | High | UNC5A is a direct transcriptional target of tumor suppressor p53. p53 binds to the UNC5A promoter (shown by ChIP), drives p53-dependent transcriptional activity (reporter assay), and UNC5A in turn induces caspase-3-dependent apoptosis in multiple cancer cell lines. In vivo, gamma irradiation induces UNC5A mRNA in p53+/+ but not p53−/− mice. | PMID:20372800 | International journal of oncology |
| 2017 | Medium | Netrin-1 promotes glioma cell proliferation by activating NF-κB (p65 Ser536 phosphorylation) and c-Myc expression through UNC5A receptor; knockdown of UNC5A significantly inhibited netrin-1-induced NF-κB activation, c-Myc upregulation, and cell proliferation. | PMID:28710382 | Scientific reports |
| 2017 | Medium | UNC5A impedes autophagy and promotes HCV restriction through specific impact on virion infectivity in a cell death-independent, DAPK-dependent manner. Proximity ligation assays, kinase assays, knockdown, and forced expression experiments established this mechanism. HCV suppresses UNC5A both transcriptionally (from UNC5A promoter) and translationally (via UNC5A 5'UTR). | PMID:28783179 | Oncogene |
| 2017 | Medium | UNC5A is downregulated by the unfolded protein response (UPR) at both transcriptional and translational levels (via its 5'UTR). Decreased polysome association of UNC5A mRNA during UPR shifts cells toward pro-survival outcomes. RNAi and forced expression experiments showed UNC5A modulates cell death during ER stress. | PMID:29277614 | Biochemical and biophysical research communications |
| 2018 | High | UNC5A restrains luminal-to-basal breast cancer plasticity and metastasis. UNC5A knockdown (shRNA/CRISPR) in ERα+ breast cancer cells led to ligand-independent ERα activity, altered ERα phosphorylation turnover, upregulation of basal/stem markers (ΔNp63, CD44, CD49f, EGFR), acquisition of KRT14+/KRT19+ bipotent luminal progenitor phenotype, and E2-independent tumorigenesis with multiorgan metastasis in xenograft models. | PMID:29720215 | Breast cancer research : BCR |
| 2018 | Low | FANCC interacts with UNC5A, co-localizes with UNC5A at regions of neurite outgrowth, delays UNC5A-mediated apoptosis, and appears required for UNC5A expression. Absence of FANCC is associated with neurite outgrowth in differentiating neuronal cells. | PMID:30213274 | BMC research notes |
| 2020 | Medium | O-GlcNAcylated EZH2 epigenetically represses UNC5A transcription in human colon cancer cells. Pharmacological inhibition or RNAi knockdown of O-GlcNAc transferase/EZH2, promoter luciferase assays, and CUT&RUN experiments demonstrated that the O-GlcNAcylated form of EZH2 acts on the UNC5A promoter to suppress its transcription. | PMID:33126652 | Cancers |
| 2020 | Low | UNC5A negatively regulates the PI3K/Akt signaling pathway in non-small cell lung cancer cells; knockdown promoted proliferation/migration/invasion while overexpression suppressed these, with corresponding changes in PI3K/Akt pathway protein levels. | PMID:33100860 | Saudi journal of biological sciences |
| 2023 | Medium | UNC5A (along with UNC5B and UNC5C) forms a protein complex with the t-SNARE syntaxin-1. Syntaxin-1 is required for netrin-1/UNC5-dependent macropinocytosis (but not clathrin-mediated endocytosis) and chemorepulsion in cerebellar granule cells, as demonstrated using botulinum neurotoxins, shRNA knockdown, and Stx1A/B knockout mice. | PMID:37829513 | Frontiers in molecular neuroscience |

## Citations

- PMID:12598531
- PMID:14672991
- PMID:16829956
- PMID:17995930
- PMID:19755150
- PMID:20372800
- PMID:28710382
- PMID:28783179
- PMID:29277614
- PMID:29720215
- PMID:30213274
- PMID:33100860
- PMID:33126652
- PMID:37829513
