---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BACH2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9BYV9
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 53
citation_count: 54
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BACH2 (human)

## Current model (mechanistic narrative)

BACH2 is a BTB-bZIP transcriptional repressor that enforces quiescence and restrains terminal differentiation across lymphoid lineages by competing with activating transcription factors at shared regulatory elements [PMID:23728300, PMID:27158840, PMID:32515782]. It binds Maf recognition elements (MAREs) as a heterodimer with small Maf proteins such as MafK and recruits co-repressor machinery — SMRT, and an HDAC3-containing NCoR1/NCoR2/TBL1X/RIF1 complex that deacetylates histones at target loci — to silence transcription [PMID:9755173, PMID:17046816, PMID:26786103]. In B cells BACH2 represses the plasma-cell master regulator Blimp-1 (Prdm1) by binding MAREs in the Prdm1 promoter and intron 5, delaying Blimp-1 induction to create the time window required for class switch recombination and somatic hypermutation; genetic loss of Blimp-1 restores class switching in Bach2-deficient B cells, placing BACH2 upstream of this network [PMID:15152264, PMID:17046816, PMID:20953163, PMID:26786103], and the BLIMP1–BACH2 balance dictates memory B cell versus plasma cell fate [PMID:38969872]. In T cells BACH2 represses effector differentiation programs and is required for regulatory T cell formation, maintaining naive and Treg quiescence by occupying enhancers and attenuating AP-1, BATF-IRF4, and IRF4-driven TCR-induced transcription [PMID:23728300, PMID:27581382, PMID:31937752, PMID:32515782]; it likewise establishes stem-like CD8+ T cell programs and suppresses terminal exhaustion during chronic infection [PMID:33574619], restrains T follicular helper differentiation by repressing Bcl-6, Cxcr5, and c-Maf [PMID:30833348, PMID:30971440, PMID:31552021], represses CD25/IL-2R signaling in Tregs [PMID:33979619], and acts as an intrinsic brake on NK cell maturation [PMID:36178457, PMID:36190189]. BACH2 activity is controlled post-translationally: PI3K-Akt-mTORC1 phosphorylates BACH2 (notably at S535, and at S521 downstream of BCR/ABL) to drive CRM1-dependent nuclear export and cytoplasmic sequestration [PMID:10809773, PMID:17018862, PMID:26620562, PMID:28993481], SENP3-mediated deSUMOylation promotes nuclear retention [PMID:30089837], heme binds an intrinsically disordered Cys-Pro-motif region to inhibit DNA binding and reduce stability [PMID:21444915, PMID:25444856], and oxidative stress abrogates nuclear export, driving PML-body-associated repression and apoptosis [PMID:10809773, PMID:11923289, PMID:15060166]. BACH2 haploinsufficiency, through mutations that disrupt homodimerization or cause aggregation, causes a syndrome of immunodeficiency and autoimmunity (BRIDA) [PMID:28530713]. Beyond immune cells, BACH2 functions at the erythro-myeloid bifurcation in a mutual-repression network with C/EBPβ to promote erythropoiesis and B-cell development [PMID:25344725, PMID:28273455, PMID:30250186], and acts as a regulator of pancreatic β-cell survival and type 2 diabetes cell states [PMID:34907913, PMID:24608439].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-74160 Gene expression (Transcription), R-HSA-1266738 Developmental Biology, R-HSA-4839726 Chromatin organization
- **partners:** MAFK, BCL6, BATF, HDAC3, NCOR1, SMRT, SENP3, IRF4
- **complexes:** BACH2-small Maf (MafK) heterodimer, HDAC3/NCoR1-NCoR2-TBL1X-RIF1 co-repressor complex, BACH2-BATF complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | BACH2 forms heterodimers with small Maf proteins (e.g., MafK) and binds Maf recognition elements (MAREs) in the immunoglobulin heavy chain 3' enhancer, acting as a negative regulator of that enhancer. BACH2 also binds the co-repressor SMRT. | PMID:9755173 | The EMBO journal |
| 2000 | High | BACH2 undergoes leptomycin B-sensitive (CRM1/exportin-1-dependent) nuclear export via a C-terminal cytoplasmic localization signal (CLS). Oxidative stress abolishes CLS activity, causing nuclear accumulation of BACH2 and silencing of MARE-dependent transcription. | PMID:10809773 | The Journal of biological chemistry |
| 2002 | Medium | Upon oxidative stress, BACH2 accumulates in the nucleus and forms nuclear foci that associate with PML nuclear bodies, promoting apoptosis. This apoptosis-inducing function is specific to BACH2 (not shared by Bach1) and requires nuclear accumulation beyond what leptomycin B alone provides. | PMID:11923289 | The Journal of biological chemistry |
| 2004 | High | Transcription activity associated with PML nuclear bodies is selectively repressed upon recruitment of BACH2 around PML bodies following oxidative stress. BACH2 shows rapid turnover in nuclear foci (FRAP). The BTB domain is essential for focus formation, and SUMOylation of BACH2 is required for its recruitment around PML bodies. | PMID:15060166 | Molecular and cellular biology |
| 2004 | High | BACH2 is required for class switch recombination (CSR) and somatic hypermutation (SHM) of immunoglobulin genes in activated B cells. In the absence of Bach2, B cells expressed Blimp-1 and XBP-1 and differentiated into IgM plasma cells but failed to undergo CSR. | PMID:15152264 | Nature |
| 2006 | High | BACH2 represses expression of Blimp-1 (encoded by Prdm1) in B cells by binding, as a heterodimer with MafK, to a MARE in the Prdm1 promoter upstream region and within intron 5. Knockdown of BACH2 accelerates Blimp-1 induction upon BCR stimulation. | PMID:17046816 | The Journal of biological chemistry |
| 2006 | High | BCR/ABL signaling phosphorylates BACH2 on serine 521 via the PI3K/S6 kinase pathway, promoting cytoplasmic retention. Substitution S521A leads to nuclear accumulation of BACH2 and greater impairment of CML cell growth. BACH2 transcriptionally represses heme oxygenase-1 (HO-1). | PMID:17018862 | Blood |
| 2007 | Medium | SMRT recruits HDAC4 to BACH2, and HDAC4 facilitates retention of BACH2 in nuclear foci within the nuclear matrix, enhancing local transcription repression of a chromosomally integrated MARE-driven reporter. | PMID:17383980 | Journal of biochemistry |
| 2008 | Medium | BACH2 and BCL6 cooperate to repress the Prdm1 (Blimp-1) gene in B cells. BACH2 (via MafK heterodimer) binds the MARE in intron 5 of Prdm1; BACH2 and BCL6 interact with each other in B cells in a BTB-domain-independent manner. | PMID:18256039 | International immunology |
| 2010 | High | BACH2 delays Blimp-1 induction in B cells, creating a time window for CSR. Genetic loss of Blimp-1 in Bach2-deficient B cells is sufficient to restore CSR, placing BACH2 upstream of a Blimp-1-dependent GRN. | PMID:20953163 | The EMBO journal |
| 2011 | High | Heme binds to BACH2 and inhibits its DNA-binding activity in vitro. Heme reduces BACH2 half-life in B cells and promotes plasma cell differentiation toward the IgM isotype. Heme oxygenase-1 is repressed by both BACH2 and BACH1 in B cells. | PMID:21444915 | Blood |
| 2011 | High | Crystal structure of the human BACH2 POZ domain at 2.1 Å resolution reveals a dimer that resembles other POZ zinc-finger transcription factors. Dimerization does not require the N-terminal extension implicated in BACH1 dimerization. An intersubunit disulfide bond is present in solution and in eukaryotically expressed protein, suggesting redox regulation of the POZ domain. | PMID:22194330 | Acta crystallographica. Section D, Biological crystallography |
| 2013 | High | BACH2 represses effector differentiation programs in CD4+ T cells and is required for efficient formation of Foxp3+ regulatory T (Treg) cells. In the absence of BACH2, Treg polarization results in inappropriate diversion to effector lineages. BACH2 also constrains full effector differentiation in Th1, Th2, and Th17 lineages. | PMID:23728300 | Nature |
| 2013 | High | BACH2 activates p53 to mediate negative selection of pre-B cells that fail productive VH-DJH rearrangement. Pre-BCR signaling ends BACH2-mediated negative selection through BCL6-mediated repression of p53. BACH2 competes with BCL6 for promoter binding and reverses BCL6-mediated repression of p53 and cell cycle checkpoint genes. | PMID:23852341 | Nature medicine |
| 2013 | High | BACH2 suppresses effector memory-related genes (e.g., CCR4, ST-2, Blimp-1) in naive T cells to maintain their naive state. ChIP-seq identified direct BACH2 target genes including S100a, HO-1, and PHD3. | PMID:23754397 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | High | BACH2-MAFK complex binds to regulatory regions of plasma cell genes in germinal center B cells, including PRDM1. BCL6 modulates BACH2 protein stability and their levels are positively correlated in GC B cells. Double heterozygous Bcl6+/-Bach2+/- mice show profound GC reduction, demonstrating cooperative repression. | PMID:24277074 | Blood |
| 2013 | Medium | Repression of BACH2 by antigen experience (not simply IgG expression) predisposes IgG1 memory B cells to rapidly differentiate into plasma cells upon rechallenge. | PMID:23850379 | Immunity |
| 2014 | High | Heme binds to an intrinsically disordered region (residues 331–520) of BACH2 containing three Cys-Pro motifs, inducing conformational changes (detected by CD, DLS, SAXS) and altering protein interactions mediated by this region. Heme binding involves both 5- and 6-coordinated modes. | PMID:25444856 | Archives of biochemistry and biophysics |
| 2014 | Medium | Menin binds to the Bach2 locus and maintains histone acetylation there, controlling Bach2 expression. T cell-specific Menin deficiency leads to decreased Bach2 expression and premature CD4+ T cell senescence. | PMID:24694524 | Nature communications |
| 2014 | High | BACH2 represses myeloid genes in common lymphoid progenitors (CLPs) to promote B cell development, functioning with BACH1 and EBF1. BACH2 and BACH1 bind to presumptive regulatory regions of myeloid genes. | PMID:25344725 | Nature immunology |
| 2015 | High | BACH2 is phosphorylated at multiple sites in B cells via the PI3K-Akt-mTOR pathway (specifically mTORC1 phosphorylates BACH2 in vitro). Serine 535 is the critical site: a single S535 mutation abolishes cytoplasmic accumulation and promotes nuclear localization. S509 plays an auxiliary role. | PMID:26620562 | The Journal of biological chemistry |
| 2016 | High | BACH2 is recruited to enhancers in naive CD8+ T cells where it limits expression of TCR-driven genes by attenuating availability of AP-1 sites to Jun family transcription factors. Upon effector differentiation, reduced BACH2 expression and its phosphorylation enable unrestrained TCR-driven effector programs. | PMID:27158840 | Nature immunology |
| 2016 | High | BACH2 forms a complex with BATF and binds regulatory regions of Th2 cytokine gene loci, antagonizing recruitment of the BATF-IRF4 complex to AP-1 motifs and suppressing Th2 cytokine production. Bach2 also suppresses Batf and Batf3 expression through two distinct pathways: direct binding to their gene loci and inhibition of IL-4 production. | PMID:27581382 | Nature communications |
| 2016 | High | BACH2 haploinsufficiency causes a syndrome of immunodeficiency and autoimmunity (BRIDA). Disease-causing mutations disrupt protein stability by interfering with homodimerization or causing protein aggregation. Analogous lymphocyte defects observed in Bach2-heterozygous mice. | PMID:28530713 | Nature immunology |
| 2016 | High | BACH2 epigenetically represses the Prdm1 locus by interacting with HDAC3-containing co-repressor complexes (including NCoR1, NCoR2, TBL1X, and RIF1). HDAC3 deacetylates histones H3/H4 at the Prdm1 intron 5 MARE. Knockdown of HDAC3 or NCoR1 in B cells increases Prdm1 expression. | PMID:26786103 | The Journal of biological chemistry |
| 2017 | High | mTORC1 inhibits BACH2 nuclear accumulation and reduces its stability in pre-B cells; mTORC2 inhibits FoxO1, reducing Bach2 mRNA expression. The mTOR-Bach2 cascade regulates cell cycle (via Ccnd3/cyclin D3 as a direct BACH2 target) and class switch recombination. | PMID:28993481 | Molecular and cellular biology |
| 2017 | Medium | HIV-1 insertions within the BACH2 locus (upstream of the start codon, same transcriptional orientation) generate chimeric viral-BACH2 mRNAs predicted to encode full-length BACH2. Overexpression of BACH2 in primary T regulatory cells increases their proliferation and survival, providing selective advantage. | PMID:28887441 | Nature communications |
| 2017 | High | In B cells, IL-2 signals through ERK/ELK1 to repress BACH2 transcription via an active regulatory region within the BACH2 super-enhancer under ELK1 control. Enforced BACH2 repression in activated B cells unlocks the plasma cell transcriptional program. | PMID:29129929 | Nature communications |
| 2017 | High | BACH2 promotes tumor immunosuppression through Treg-mediated inhibition of intratumoral CD8+ T cells and IFN-γ. Bach2-deficient mice show markedly impaired tumor growth coinciding with intratumoral activation of adaptive immunity. | PMID:26731475 | The Journal of clinical investigation |
| 2017 | Medium | Ikaros directly binds both BCL6 and BACH2 promoters, suppressing BCL6 and promoting BACH2 expression in B-ALL cells. CK2 inhibitors increase Ikaros function, thus regulating BCL6/BACH2 balance. | PMID:28030830 | Oncotarget |
| 2017 | Medium | BACH2 represses AP-1-driven interleukin-2 gene transcription in CD4+ T cells by binding to MARE-like sites in the IL-2 proximal promoter in a manner competitive with AP-1. | PMID:28855027 | BMB reports |
| 2017 | High | Bach2 and C/EBPβ form a mutual repression gene regulatory network in multipotent hematopoietic progenitors: Bach2 represses Cebpb and its target Csf1r; C/EBPβ represses Bach2 and activates Csf1r. Bach2 and C/EBPβ bind overlapping regulatory regions at myeloid target genes. | PMID:28273455 | Cell reports |
| 2018 | High | SENP3-mediated deSUMOylation of BACH2 prevents its nuclear export. SUMOylated BACH2 is exported from the nucleus; SENP3 removes SUMO from BACH2, retaining it in the nucleus where it represses effector T cell differentiation genes and stabilizes Treg gene signatures. SENP3 accumulates in response to ROS. | PMID:30089837 | Nature communications |
| 2018 | High | Bach2 and Bach1 promote erythropoiesis by repressing C/EBPβ and its myeloid target genes in erythroid-committed cells and at the erythro-myeloid bifurcation. They bind regulatory regions also bound by C/EBPβ. Knockdown of BACH1 or BACH2 in human CD34+ HSPCs impairs erythroid differentiation. | PMID:30250186 | Nature immunology |
| 2018 | High | Bach2 is required for BCR-induced B cell proliferation and survival. Bach2-deficient B cells show reduced BrdU incorporation, increased apoptosis, reduced Bcl-xL expression, and elevated cyclin-dependent kinase inhibitor (Cdkn1a, Cdkn2a, Cdkn2b) expression. ChIP showed Bach2 binds directly to CKI family gene loci. | PMID:29540581 | Journal of immunology |
| 2019 | Medium | In T follicular helper cells, BACH2 directly suppresses Bcl-6 transcription by binding to the Bcl-6 promoter, displacing an activating BATF-IRF4 complex. This is mechanistically distinct from GC B cells where BACH2 and BCL6 cooperate. | PMID:30833348 | Journal of immunology |
| 2019 | Medium | Bach2 directly suppresses CXCR5 expression via a novel regulatory element in the CXCR5 locus that negatively regulates CXCR5 promoter activity in a Bach2-dependent manner, controlling Tfh cell differentiation. | PMID:30971440 | Journal of immunology |
| 2019 | Medium | Bach2 directly suppresses Cxcr5 and c-Maf transcription in CD4+ T cells, restraining Tfh cell differentiation. Bach2 deficiency in T cells (but not B cells) results in humoral autoimmunity and Tfh expansion. BCL6 directly suppresses Bach2 expression in Tfh cells. | PMID:31552021 | Frontiers in immunology |
| 2020 | High | BACH2 counteracts IRF4 DNA-binding activity and limits chromatin accessibility at IRF4-dependent loci in Treg cells, thereby attenuating TCR-driven IRF4-dependent transcription and controlling inducible Treg differentiation. Deletion of IRF4 promotes inducible Treg differentiation and rescues pTreg deficiency in Bach2-null mice. | PMID:31937752 | Nature communications |
| 2020 | High | In resting Treg cells, BACH2 binds to enhancers of genes involved in activated Treg differentiation and represses their TCR-driven induction by competing with AP-1 factors for DNA binding, maintaining Treg quiescence. | PMID:32515782 | The Journal of experimental medicine |
| 2021 | High | BACH2 establishes the transcriptional and epigenetic programs of stem-like CD8+ T cells during chronic infection. BACH2 overexpression enforces stem-like cell fate; BACH2 deficiency impairs stem-like CD8+ T cell differentiation. BACH2 suppresses the terminal exhaustion program via transcriptional repression and epigenetic silencing. | PMID:33574619 | Nature immunology |
| 2021 | High | BACH2 directly represses CD25 (IL-2Rα) in Treg cells, attenuating IL-2R signaling and controlling quiescence, survival, and maintenance of resting Tregs. BACH2 deficiency in Tregs upregulates CD25/IL-2R signaling, partially counteracting poor survival. BACH2 suppression of CD25/IL-2R signaling in T follicular regulatory cells is required for their differentiation. | PMID:33979619 | Cell reports |
| 2021 | High | BACH2 inhibition or knockout in T2D islets reverses cellular features of disease and restores insulin secretion. A BACH inhibitor lowers glycemia and increases plasma insulin in diabetic mice. BACH2 is identified as a master regulator driving T2D cell states in pancreatic islets. | PMID:34907913 | The Journal of clinical investigation |
| 2021 | Medium | BACH2 interacts directly with autophagy proteins Beclin-1, Atg3, Atg7, and LC3 in fibroblasts (shown by co-IP). BACH2 modulates UVA-induced senescence through regulation of autophagy; BACH2 knockdown decreases autophagy-related gene expression and enhances senescence. | PMID:33882335 | Free radical biology & medicine |
| 2022 | High | BACH2 acts as an intrinsic negative regulator of NK cell maturation and function. BACH2 is expressed in developing and mature NK cells, peaks in immature CD27+CD11b+ cells, and restricts their maturation. BACH2 loss causes accumulation of terminally differentiated, cytotoxically active NK cells and augments control of pulmonary cancer metastasis. | PMID:36178457, PMID:36190189 | The Journal of experimental medicine |
| 2024 | High | BACH2 promotes immunomodulatory non-pathogenic Th17 programs and restrains proinflammatory TH1-like programs in TH17 cells, both in vitro and in vivo. BACH2 regulates diversification of regulatory vs. proinflammatory chromatin states in TH17 cells. | PMID:39009838 | Nature immunology |
| 2024 | High | The relative balance between BLIMP1 and BACH2 determines memory B cell fate upon recall: MBC subsets preferentially producing secondary GCs express comparatively higher BACH2 but lower BLIMP1. Skewing the BLIMP1-BACH2 balance switches fate preferences. IRF4 induces graded PC-specifying epigenetic imprints that progressively shift the balance toward BLIMP1. | PMID:38969872 | Nature immunology |
| 2016 | Medium | The NF-κB subunit c-Rel directly binds the BACH2 gene in transformed human B cells (shown by ChIP-seq), and c-Rel/RelA deletion or NF-κB/IKK pathway inhibition causes loss of BACH2 expression, revealing BACH2 as an NF-κB target gene in B cells. | PMID:26522720 | Oncogene |
| 2012 | Medium | Transcriptional suppression of BACH2 by BCR-ABL is mediated by PAX5 acting as an intermediate effector: BCR-ABL kinase activity reduces PAX5 trans-activation of the BACH2 promoter via a PAX5 binding site, as demonstrated by promoter deletion analysis, transfection assays, and ChIP. | PMID:22858985 | Leukemia |
| 2011 | Medium | The aryl hydrocarbon receptor (AHR), activated by TCDD, directly binds within intron 1 of the Bach2 gene and induces Bach2 expression, leading to increased Bach2 binding to the intron 5 MARE of Prdm1, repression of Prdm1, and suppression of B cell differentiation. | PMID:21296099 | Toxicology and applied pharmacology |
| 2014 | Medium | BACH2 inhibition in pancreatic β-cells exacerbates cytokine-induced apoptosis via activation of JNK1 through upregulation of MKK7 and downregulation of PTPN2, leading to phosphorylation of pro-apoptotic BIM. BACH2 overexpression has protective effects. | PMID:24608439 | Diabetes |
| 2017 | Medium | Bach2 promotes AID-mediated immunoglobulin gene conversion and somatic hypermutation in DT40 B cells by increasing AID expression, in a Blimp-1-independent manner. | PMID:28301039 | European journal of immunology |
| 2025 | High | BACH2 shapes gut tissue-resident memory CD4+ T cells (Trms) into long-lived memory and restrains interferon-driven effector function. BACH2 ablation shifts long-lived central memory T cells to effector memory. HIV-1 preferentially infects and persists in BACH2-high gut Trms. | PMID:40845842 | Immunity |

## Citations

- PMID:10809773
- PMID:11923289
- PMID:15060166
- PMID:15152264
- PMID:17018862
- PMID:17046816
- PMID:17383980
- PMID:18256039
- PMID:20953163
- PMID:21296099
- PMID:21444915
- PMID:22194330
- PMID:22858985
- PMID:23728300
- PMID:23754397
- PMID:23850379
- PMID:23852341
- PMID:24277074
- PMID:24608439
- PMID:24694524
- PMID:25344725
- PMID:25444856
- PMID:26522720
- PMID:26620562
- PMID:26731475
- PMID:26786103
- PMID:27158840
- PMID:27581382
- PMID:28030830
- PMID:28273455
- PMID:28301039
- PMID:28530713
- PMID:28855027
- PMID:28887441
- PMID:28993481
- PMID:29129929
- PMID:29540581
- PMID:30089837
- PMID:30250186
- PMID:30833348
- PMID:30971440
- PMID:31552021
- PMID:31937752
- PMID:32515782
- PMID:33574619
- PMID:33882335
- PMID:33979619
- PMID:34907913
- PMID:36178457
- PMID:36190189
- PMID:38969872
- PMID:39009838
- PMID:40845842
- PMID:9755173
