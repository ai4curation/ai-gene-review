---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BMAL2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WYA1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 27
citation_count: 27
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BMAL2 (human)

## Current model (mechanistic narrative)

BMAL2 (ARNTL2) is a bHLH-PAS transcription factor that heterodimerizes with CLOCK, NPAS2/MOP4, and HIF1α to drive E-box-dependent transcription of circadian and clock-controlled genes, functioning as a core but dose-sensitive component of the molecular clock [PMID:10864977, PMID:11554928]. It is structurally related to BMAL1 and is sufficient to substitute for it: constitutive BMAL2 expression rescues the circadian locomotor and metabolic defects of Bmal1-knockout mice, establishing functional redundancy between the two paralogs [PMID:20153195]. Its transcriptional output is tuned at multiple levels — alternative splicing generates isoforms of graded activity, high BMAL2 levels switch it from an activator to a repressor of E-box transcription, and PER2 binds and inhibits CLOCK:BMAL2 more potently than CLOCK:BMAL1 while CRY2 preferentially inhibits CLOCK:BMAL1 [PMID:12055078, PMID:11554928, PMID:19605937]. Genetic deletion in mice shortens free-running period and disrupts SCN metabolic gene rhythms, food-anticipatory activity, and energy balance, producing increased adiposity, hepatic steatosis, and insulin resistance [PMID:38531632, PMID:40983272]. BMAL2 expression is itself regulated by inflammatory and nutrient signaling, including NF-κB-driven induction downstream of TNF and stabilization by mTOR/MAPK signaling, and it feeds back to restrain adipogenesis by promoting BMAL1 degradation and suppressing the MAPK–C/EBPβ and KLF15 programs [PMID:30210560, PMID:36329012]. In cancer, BMAL2 acts as a direct promoter-binding transcriptional regulator of metabolic and survival genes — it transactivates ACOT7, MRPL15, SLC7A11, SLC31A1/ENO1, and ANXA2 to support glycolysis and suppress ferroptosis, represses AMOTL2 to enhance YAP nuclear activity, stabilizes HIF1A while destabilizing HIF2A downstream of KRAS, and sustains RAD51-dependent homologous recombination repair [PMID:37003979, PMID:41075325, PMID:40753759, PMID:39147318, PMID:41243277, PMID:38956029, PMID:36993718, PMID:41933240]. In immune cells it binds the Il21 and PD-L1 promoters to control IL-21 production, thymocyte apoptosis, and macrophage endotoxin tolerance [PMID:24520124, PMID:27671790, PMID:38938563]. BMAL2 protein is targeted for ubiquitin-proteasome degradation by melatonin and by a high-affinity small-molecule ligand, providing pharmacological handles on its activity [PMID:40753759, PMID:41933240].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140097 catalytic activity, acting on DNA
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-9909396 Circadian clock, R-HSA-74160 Gene expression (Transcription), R-HSA-1430728 Metabolism, R-HSA-1643685 Disease, R-HSA-168256 Immune System, R-HSA-73894 DNA Repair
- **partners:** CLOCK, NPAS2, HIF1A, PER2, CRY2, BMAL1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | Medium | BMAL2 (MOP9) forms transcriptionally active heterodimers with CLOCK, MOP4/NPAS2, and HIF1α, and is co-expressed with CLOCK in the suprachiasmatic nucleus, consistent with a role as a biologically relevant partner of these circadian and hypoxia factors. | PMID:10864977 | The Journal of neuroscience |
| 2000 | Medium | BMAL2 encodes a bHLH-PAS transcription factor with 49% overall identity to BMAL1; its mRNA expression is restricted to fetal brain and adult liver in humans, distinct from BMAL1 expression in brain and skeletal muscle. | PMID:10964693 | Biochemical and biophysical research communications |
| 2001 | Medium | Chicken BMAL2 forms heterodimers with cCLOCK and activates E-box-dependent transcription; co-expression of cCLOCK, cBMAL1 and cBMAL2 cooperatively activates E-box transcription, but higher levels of cBMAL2 inhibit this activation, suggesting BMAL2 acts as a bidirectional regulator. cBMAL2 overexpression also disrupts circadian melatonin rhythms in pineal cells. | PMID:11554928 | Genes to cells |
| 2002 | Medium | Alternative splicing of BMAL2 generates multiple isoforms with high, medium, low, or no transcriptional activity when assayed as CLOCK:BMAL2 heterodimers on Per1, vasopressin, and PAI-1 promoters, indicating that alternative splicing regulates the amplitude of CLOCK:BMAL2-driven transcription. | PMID:12055078 | American journal of physiology. Cell physiology |
| 2003 | Medium | Both CLOCK:BMAL1 and CLOCK:BMAL2 heterodimers activate the human PAI-1 promoter through proximal and distal E-box enhancers in transfected endothelial cells. CLOCK:BMAL1 and CLOCK:BMAL2 make additive contributions. Period and cryptochrome proteins inhibit both heterodimers equivalently, and this inhibition is redox independent. | PMID:12738229 | Journal of molecular and cellular cardiology |
| 2003 | Medium | Antisense overexpression of BMAL2 in 293EBNA cells reduces cell cycle time, increases colony formation in soft agar, diminishes TNF-α-induced caspase-3 activity, and shifts cells from G2 to S phase, indicating BMAL2 normally suppresses cell proliferation. | PMID:12917632 | Oncogene |
| 2009 | High | PER2 preferentially inhibits BMAL2-CLOCK-mediated E-box transcription more strongly than BMAL1-CLOCK. PER2 shows greater binding affinity for BMAL2 than for BMAL1 by co-immunoprecipitation. CRY2 inhibits BMAL1-CLOCK more strongly than BMAL2-CLOCK. BMAL2 siRNA knockdown blunts cellular circadian rhythms as monitored by Bmal1 promoter-driven bioluminescence. | PMID:19605937 | The Journal of biological chemistry |
| 2010 | High | Constitutive expression of BMAL2 from a non-circadian promoter rescues the clock and metabolic phenotypes of Bmal1-knockout mice, including rhythmic locomotor activity, rhythmic metabolism, low body weight, and enhanced fat deposition, demonstrating that BMAL2 and BMAL1 are functionally redundant. Bmal1 knockout downregulates Bmal2, effectively creating a functional double knockout. | PMID:20153195 | Current biology : CB |
| 2014 | Medium | ARNTL2 binds in an allele-specific manner to the RNA polymerase binding site of the Il21 promoter and inhibits IL21 expression; mice with C3H alleles at Idd6.3 carrying higher ARNTL2 produce lower numbers of CD4+IL21+, CD4+, and CD8+ T cells compared to NOD allele carriers. | PMID:24520124 | Diabetes |
| 2016 | High | Arntl2 is required for metastatic ability of lung adenocarcinoma cells in vivo and for clonal growth in cell culture. Arntl2 drives metastatic self-sufficiency by orchestrating expression of a pro-metastatic secretome; CLOCK is identified as an Arntl2 binding partner in this context; Smoc2 is validated as a pro-metastatic secreted factor downstream of Arntl2. | PMID:27150038 | Cancer cell |
| 2016 | High | Arntl2 knockout (B6 allele) decreases thymocyte apoptosis and proliferation. ARNTL2 (C3H and B6 alleles) inhibits transcription of Il21; IL-21 injection abolishes the B6 allele-mediated decrease in apoptosis/proliferation and increases thymic Th17 cells, placing ARNTL2 upstream of IL-21 in thymocyte apoptosis control. | PMID:27671790 | Mammalian genome |
| 2017 | Medium | The ARNTL2/NPAS2 dimer is a weaker inducer of PER3 and DBP expression than the ARNTL1/NPAS2 dimer. TNF promotes ARNTL2 nuclear localization and upregulates ARNTL2 and NPAS2 expression via NF-κB (blocked by IKK-2 inhibitor IMD-0354) in human fibroblasts. | PMID:30210560 | Journal of circadian rhythms |
| 2022 | Medium | ARNTL2 protein is induced during adipogenic differentiation and inhibits adipogenesis by facilitating degradation of ARNTL1, inhibiting KLF15 gene expression, and downregulating the MAPK-C/EBPβ axis. ARNTL2 protein stability is maintained cooperatively by mTOR and MAPK signaling, and ARNTL2 itself inhibits both pathways, forming a feedback mechanism. | PMID:36329012 | Cell death discovery |
| 2023 | Medium | ARNTL2 directly binds to the ACOT7 gene promoter (validated by dual luciferase and ChIP-qPCR) and potentiates ACOT7 transcription; ACOT7 upregulation by ARNTL2 promotes fatty acid synthesis and suppresses lipid peroxidation, thereby inhibiting ferroptosis and apoptosis to support NSCLC cell proliferation. | PMID:37003979 | BMC molecular and cell biology |
| 2024 | High | BMAL2 deletion in mice (B2KO) produces shorter free-running circadian period (−14 min/cycle), loss of rhythmicity of metabolic regulators (Lipoprotein lipase, Uncoupling protein 2) in SCN, altered bimodal feeding pattern, increased adiposity, fasted hyperinsulinemia, and near-complete prevention of food-anticipatory activity, with downregulation of orexigenic neuropeptides (NPY, AgRP) in mediobasal hypothalamus. | PMID:38531632 | The Journal of neuroscience |
| 2024 | Medium | ARNTL2 negatively regulates AMOTL2 transcription by directly binding to the AMOTL2 promoter, reducing AMOTL2 recruitment to LATS1/2 kinases, thereby enhancing YAP nuclear translocation through suppression of LATS-dependent YAP phosphorylation, promoting NPC invasion and metastasis. | PMID:38956029 | Cell death & disease |
| 2024 | Medium | ARNTL2 promotes bladder cancer glycolysis and proliferation by upregulating SLC31A1 and ENO1, with SLC31A1 enhancing ENO1 enzymatic activity; ARNTL2 drives transcription of SLC31A1 and ENO1 as shown by luciferase assay. | PMID:39147318 | Life sciences |
| 2024 | Medium | eCIRP upregulates BMAL2 expression via TREM-1 in macrophages; BMAL2 induction correlates with increased PD-L1 expression; computational modeling and BIAcore binding assay identified a putative BMAL2 binding region in the PD-L1 promoter, suggesting BMAL2 drives PD-L1 transcription to promote macrophage endotoxin tolerance. | PMID:38938563 | Frontiers in immunology |
| 2024 | Low | In NSCLC/AML cells, BMAL2 promotes aerobic glycolysis by enhancing HIF1A expression, and BMAL2 knockdown reduces glucose uptake and lactate production. | PMID:38660843 | Zhongguo shi yan xue ye xue za zhi |
| 2024 | Medium | LINC01232 interacts with p300 to enhance H3K27ac levels at the ARNTL2 promoter, promoting ARNTL2 transcriptional activity; ARNTL2 overexpression reverses the pro-ferroptotic effect of LINC01232 knockdown in colorectal cancer cells. | PMID:39268727 | Epigenomics |
| 2025 | Medium | ARNTL2 directly binds to the SLC7A11 promoter (ChIP assay) and enhances its transcription; ARNTL2 also influences SLC7A11 mRNA stability through PHGDH. This ARNTL2-SLC7A11 axis promotes resistance to 5-FU by suppressing ferroptosis in colon cancer. Melatonin degrades ARNTL2 via the ubiquitination-proteasome pathway. | PMID:40753759 | Redox biology |
| 2025 | High | BMAL2 depletion in OCCC cells reduces RAD51 expression (a core HR pathway enzyme), leading to DNA double-strand break accumulation, decreased cell viability, and reduced tumor growth. GW833972A (cannabinoid receptor agonist) binds BMAL2 with high affinity and facilitates its protein degradation, reducing RAD51 and accumulating DNA damage. | PMID:41933240 | EMBO molecular medicine |
| 2025 | Medium | BMAL2 promotes NSCLC tumorigenesis by directly binding to the MRPL15 promoter (luciferase reporter and ChIP-qPCR) and enhancing MRPL15 transcription; MRPL15 upregulation accelerates cell cycle progression and inhibits ferroptosis and apoptosis. | PMID:41075325 | Translational oncology |
| 2025 | Medium | ARNTL2 (with CLOCK) is recruited to the ANXA2 promoter (ChIP and dual-luciferase assay) and activates ANXA2 transcription; ANXA2 protein binds the 3'UTR of C-MYC mRNA (RIP and RNA pulldown) and stabilizes C-MYC protein, promoting esophageal cancer malignant phenotypes. | PMID:41243277 | Cancer biology & therapy |
| 2025 | Medium | BMAL2 is required for stabilization of HIF1A under hypoxic conditions while simultaneously destabilizing HIF2A in PDAC cells; BMAL2 knockout reduces cancer cell viability, invasion, and glycolysis, particularly under hypoxia, and impairs in vivo xenograft tumor growth. BMAL2 acts downstream of KRAS signaling. | PMID:36993718 | bioRxiv |
| 2025 | High | Bmal2 deletion in mice leads to increased body weight gain during diet-induced obesity, increased Tnfα expression, modified adipocyte progenitor fate, reduced lipid storage in WAT, increased ectopic liver storage, hepatic steatosis, and insulin resistance in liver and WAT. | PMID:40983272 | Metabolism: clinical and experimental |
| 2024 | Medium | ARNTL2/E2F1 axis-mediated cellular glycolysis activates the PI3K/AKT signaling pathway, sensitizing pancreatic cancer cells to erlotinib treatment; ARNTL2 inhibition reduces erlotinib efficacy while ARNTL2 overexpression improves sensitivity, validated in patient-derived xenograft models. | PMID:38459558 | Molecular cancer |

## Citations

- PMID:10864977
- PMID:10964693
- PMID:11554928
- PMID:12055078
- PMID:12738229
- PMID:12917632
- PMID:19605937
- PMID:20153195
- PMID:24520124
- PMID:27150038
- PMID:27671790
- PMID:30210560
- PMID:36329012
- PMID:36993718
- PMID:37003979
- PMID:38459558
- PMID:38531632
- PMID:38660843
- PMID:38938563
- PMID:38956029
- PMID:39147318
- PMID:39268727
- PMID:40753759
- PMID:40983272
- PMID:41075325
- PMID:41243277
- PMID:41933240
