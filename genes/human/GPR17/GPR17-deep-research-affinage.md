---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GPR17
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: Q13304
self_evaluation_pairwise: win
n_discoveries: 31
citation_count: 31
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GPR17 (human)

## Current model (mechanistic narrative)

GPR17 is a constitutively active, Gαi/o-coupled class A G protein-coupled receptor that functions as a cell-intrinsic brake on oligodendrocyte precursor cell (OPC) maturation and as a regulator of metabolic and neural circuit physiology [PMID:19838178, PMID:24150254, PMID:26180086]. In the oligodendrocyte lineage, GPR17 is transiently upregulated in newly post-mitotic NG2+ cells and downregulated upon terminal maturation; sustained expression impairs myelination while loss accelerates it, with the receptor acting through nuclear translocation of the differentiation inhibitors ID2 and ID4 [PMID:19838178, PMID:21956849, PMID:37935878]. Mechanistically, GPR17 inhibits adenylyl cyclase to lower cAMP and dampen PKA/EPAC/CREB signaling, blocking myelin basic protein expression and OPC differentiation, and additionally drives pro-apoptotic Xaf1 induction via PKA/c-Fos [PMID:21209081, PMID:26620557, PMID:27733608]. Its expression is set transcriptionally by Olig2 and FoxO1, and its activity is terminated by GRK2/GRK5-mediated, ligand-biased desensitization that is itself controlled by an mTOR–Mdm2–GRK2 axis, while surface levels are maintained by SNX27/retromer-dependent recycling through Rab4 endosomes [PMID:22682251, PMID:24613411, PMID:26228571, PMID:27733608, PMID:27270750, PMID:23288840]. Beyond myelination, GPR17 acts in AgRP and POMC neurons to control food intake and energy balance downstream of FoxO1, in enteroendocrine cells to suppress GLP-1 secretion, and in basolateral amygdala glutamatergic neurons to modulate anxiety-like behavior [PMID:22682251, PMID:26180086, PMID:31611548, PMID:34986353, PMID:39664418]. A cryo-EM structure of the GPR17–Gi complex shows extracellular loop 2 self-occupying the orthosteric pocket to drive constitutive activation [PMID:36105372]. The receptor also constitutively and ligand-independently suppresses CysLT1R signaling through physical association [PMID:19561298]. The endogenous ligand remains unresolved: original reports of activation by uracil nucleotides and cysteinyl leukotrienes have been contradicted by multiple multi-platform studies finding no such activation, while oxysterols including 24(S)-hydroxycholesterol have been identified as candidate activators [PMID:16990797, PMID:23908386, PMID:28254957, PMID:36214386].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005794 Golgi apparatus, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-112316 Neuronal System
- **partners:** CYSLTR1, SNX27, GRK2, GRK5, MDM2, CXCR2, CXCR4
- **complexes:** retromer (SNX27-associated)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | Medium | GPR17 is a Gi-coupled receptor that is activated by both uracil nucleotides (e.g., UDP-glucose, EC50 in micromolar range) and cysteinyl-leukotrienes (e.g., LTD4, EC50 in nanomolar range), leading to adenylyl cyclase inhibition and intracellular calcium increases, as measured by [35S]GTPγS binding in heterologous expression systems. | PMID:16990797 | The EMBO journal |
| 2009 | High | GPR17 acts as a negative regulator of CysLT1R in a ligand-independent, constitutive manner: co-transfection of GPR17 with CysLT1R abolishes CysLT1R-mediated calcium flux and [3H]LTD4 binding without reducing CysLT1R surface expression; GPR17 and CysLT1R co-immunoprecipitate and co-localize on monocyte cell surfaces; lentiviral knockdown of GPR17 in macrophages increases CysLT1R membrane expression and LTD4-evoked calcium flux. | PMID:19561298 | Proceedings of the National Academy of Sciences of the United States of America |
| 2009 | High | GPR17 is expressed in oligodendrocyte lineage cells and opposes oligodendrocyte maturation: transgenic mice with sustained Gpr17 expression show impaired myelination, while Gpr17 knockout mice exhibit early-onset myelination. The inhibitory mechanism involves upregulation and nuclear translocation of differentiation inhibitors ID2 and ID4. | PMID:19838178 | Nature neuroscience |
| 2009 | Medium | GPR17 (long isoform) couples to Gi and, to a lesser extent, Gq proteins, and its activation by uracil nucleotides and cysteinyl leukotrienes induces outward K+ currents in 1321N1 cells expressing the receptor, as measured by [35S]GTPγS binding and whole-cell patch-clamp recording. | PMID:19625605 | American journal of physiology. Cell physiology |
| 2010 | Medium | Both short and long GPR17 isoforms are constitutively active through Gαi. The short isoform is expressed more abundantly in brain, while the long isoform predominates in heart and kidney. The long isoform shows 50- to 170-fold lower potency for uracil nucleotides compared to the short isoform. Neither isoform was activated or bound by cysteinyl leukotrienes in this study. | PMID:20148890 | British journal of pharmacology |
| 2011 | High | GPR17 activation by uracil nucleotides or cysteinyl leukotrienes in purified oligodendrocyte precursor cells (OPCs) results in potent inhibition of intracellular cAMP formation; this effect is counteracted by GPR17 antagonists and receptor silencing with siRNAs. GPR17 marks two subsets of NG2+ OPCs at early differentiation stages and is absent from mature myelin. | PMID:21209081 | The Journal of biological chemistry |
| 2011 | Medium | In the postnatal cerebral cortex, GPR17 protein first accumulates in the Golgi apparatus of newly post-mitotic NG2+ cells, is then upregulated and distributed to processes of non-dividing premyelinating cells, and is downregulated upon terminal maturation. BrdU fate-mapping confirmed that newly generated OPCs transiently upregulate GPR17 during maturation. | PMID:21956849 | Glia |
| 2012 | High | FoxO1 transcriptionally targets Gpr17 in AgRP neurons; GPR17 mediates orexigenic signaling downstream of FoxO1. Intracerebroventricular injection of GPR17 agonists induces food intake, whereas the antagonist cangrelor reduces it; these effects are absent in Agrp-Foxo1 knockout mice. | PMID:22682251 | Cell |
| 2013 | High | GPR17 stimulation by MDL29,951 engages Gαi, Gαs, and Gαq subfamily G proteins as well as β-arrestins in primary oligodendrocytes, producing cAMP changes, inositol phosphate accumulation, Ca2+ flux, ERK1/2 phosphorylation, and label-free dynamic mass redistribution signals. MDL29,951 inhibits oligodendrocyte maturation in primary cells from wild-type but not GPR17 knockout mice. | PMID:24150254 | Science signaling |
| 2013 | Medium | GPR17 activation by UDP-glucose stimulates delayed rectifier K+ currents in OPCs and immature pre-oligodendrocytes (but not mature oligodendrocytes), in a concentration-dependent manner blocked by GPR17 antagonists (MRS2179, cangrelor) and TEA. GPR17 activation also stimulates OPC migration. | PMID:23640798 | Glia |
| 2013 | Medium | After agonist exposure, GPR17 undergoes internalization and traffics through early endosomes (co-localizing with transferrin receptor), is partially targeted to lysosomes (Lamp1+), and is partially recycled to the cell surface via Rab4+ short-loop recycling endosomes with minimal Rab11 involvement. | PMID:23288840 | The Journal of biological chemistry |
| 2013 | Medium | UDP, UDP-glucose, UDP-galactose, and LTC4 fail to activate GPR17 (no cAMP inhibition, no inositol phosphate accumulation, no internalization) in five different cell lines stably or transiently expressing the receptor, including C6, 1321N1, and CHO cells. GPR17 acts as a negative regulator of CysLT1R when co-expressed. | PMID:23908386 | The Journal of pharmacology and experimental therapeutics |
| 2014 | Medium | Cysteinyl leukotriene ligands primarily recruit GRK2 to desensitize GPR17 via a G protein-dependent mechanism, promoting transient β-arrestin binding, rapid ERK phosphorylation, and sustained nuclear CREB activation. Purinergic ligands exclusively recruit GRK5, inducing G protein-independent/β-arrestin-dependent stable receptor/β-arrestin association, slower ERK stimulation, and marginal CREB activation. | PMID:24613411 | Cellular signalling |
| 2015 | High | GPR17 activation by MDL29,951 decreases myelin basic protein expression primarily through Gαi/o signaling, reducing adenylyl cyclase-cAMP-PKA-CREB activity. GPR17 activation also diminishes EPAC stimulation, identifying PKA and EPAC as key downstream effectors of GPR17-mediated maturation blockade in oligodendrocytes. | PMID:26620557 | The Journal of biological chemistry |
| 2015 | Medium | GPR17 downregulation during OPC maturation involves phosphorylation/desensitization by GRK2; mTOR regulates GRK2 activity, and Mdm2 (an E3 ubiquitin ligase) intertwines mTOR with GRK2 by sequestering GRK2, thereby controlling GPR17 desensitization and OPC maturation. Rapamycin and Nutlin-3 (Mdm2 inhibitor) increase GRK2 sequestration by Mdm2, impairing GPR17 downregulation and blocking OPC maturation. | PMID:26228571 | Glia |
| 2015 | High | AgRP neuron-specific Gpr17 knockout mice (Agrp-Gpr17-/-) phenocopy FoxO1 knockouts in the same cell type: they show reduced food intake, increased relative energy expenditure, increased satiety, leanness, and increased CNS sensitivity to insulin and leptin, confirming Gpr17 as a functional effector of FoxO1 in AgRP neurons. | PMID:26180086 | Diabetes |
| 2016 | High | Olig2 transcriptionally targets the Gpr17 locus after lysolecithin injury (demonstrated by ChIP-seq). Gpr17 activation inhibits oligodendrocyte survival by reducing intracellular cAMP and inducing expression of pro-apoptotic gene Xaf1 via PKA/c-Fos signaling; Gpr17 inhibition elevates Epac1 expression and promotes differentiation. Loss of Gpr17 (global or oligodendrocyte-specific) leads to earlier remyelination. | PMID:27733608 | The Journal of neuroscience |
| 2016 | High | SNX27, a retromer complex protein, interacts with a PDZ-binding motif at the C-terminus of GPR17 and mediates its plasma membrane recycling. SNX27 knockdown reduces GPR17 surface recycling in differentiating oligodendrocytes and accelerates terminal maturation. In Ts65Dn (Down syndrome model) mice, reduced SNX27 correlates with decreased GPR17+ cells and hypomyelination. | PMID:27270750 | Glia |
| 2016 | Medium | GPR17 can be activated by SDF-1 (CXCL12), a ligand for chemokine receptors CXCR4 and CXCR7, as demonstrated by a classical GPCR reference pharmacological assay and in primary OPC maturation assays; the GPR17 orthosteric antagonist cangrelor blocks SDF-1-mediated GPR17 activation. | PMID:26971834 | Cellular signalling |
| 2017 | High | Uracil nucleotides and cysteinyl leukotrienes do not activate human, mouse, or rat GPR17 in any of eight distinct functional assay platforms (label-free biosensors, cAMP, IP1, Ca2+, β-arrestin, ERK), in various cellular backgrounds including primary cells. Cangrelor and ticagrelor are also reported not to antagonize GPR17 in this study. | PMID:28254957 | Molecular pharmacology |
| 2019 | Medium | GPR17 in oligodendrocytes regulates food intake and whole-body metabolism via a cAMP-PKA-lactate signaling axis: GPR17 downregulation activates cAMP-PKA signaling, upregulates PDK1 to promote lactate production, which then activates AKT and STAT3 in hypothalamic neurons, increasing Pomc and suppressing Agrp expression. Oligodendrocyte-specific GPR17 knockout mice have lean phenotypes on high-fat diet. | PMID:30865888 | Cell reports |
| 2019 | Medium | GPR17 plays an essential role in temporal regulation of Sonic hedgehog (Shh) signaling in neural tube development by modulating intracellular cAMP levels; GPR17 acts as a negative regulator of Shh signaling in ventral progenitor regions, partially inhibiting Gli activity negative feedback. GPR17 increases cAMP activity to inhibit Gli3 processing. | PMID:31444216 | Development (Cambridge, England) |
| 2019 | Medium | Gpr17 deficiency in POMC neurons leads to increased spontaneous action potentials in POMC neurons, increased POMC-derived alpha-MSH and beta-endorphin, and protects from HFD-induced metabolic impairment in a sex-dependent manner, identifying GPR17 as a regulator of POMC neuronal excitability and peptide processing. | PMID:31611548 | Nutrition & diabetes |
| 2021 | Medium | GPR17 inhibits transcription of RNF2 (a PRC1 complex component) through cAMP/PKA/NF-κB signaling, reducing histone H2A monoubiquitination. ChIP-seq and RNA-seq identify KLF9 as a direct downstream target of RNF2. This GPR17-cAMP-PKA-NF-κB-RNF2-KLF9 axis regulates glioma cell ROS production and survival. | PMID:34120140 | Cell death & disease |
| 2021 | Medium | Human GPR17 missense variants (G136S, V96M, D105N) show distinct signaling profiles: G136S loses cAMP, Ca2+, and β-arrestin signaling; V96M retains cAMP inhibition but shows impaired Ca2+ and β-arrestin signaling; D105N shows impaired cAMP and Ca2+ but unaffected β-arrestin recruitment. All nine variants tested have similar protein expression and subcellular localization as wild-type GPR17. | PMID:34144038 | The Journal of biological chemistry |
| 2022 | High | Cryo-EM structure of GPR17 in complex with Gi protein at 3.02 Å resolution reveals that extracellular loop 2 (ECL2) occupies the orthosteric binding pocket to promote self-activation. GPR17 engages Gi through key residues in TM3, amphipathic helix 8, and ICL3. Mutagenesis studies validated these interaction interfaces. | PMID:36105372 | MedComm |
| 2022 | Medium | Select oxysterols, including 24(S)-hydroxycholesterol (24S-HC), activate GPR17 in a cell-free [35S]GTPγS binding assay and in primary rat oligodendrocytes. A brain fraction containing 24S-HC from rat and pig brain extracts activates GPR17 in vitro. GPR17 and CYP46A1 (the enzyme producing 24S-HC) show correlated expression during mouse brain development. | PMID:36214386 | British journal of pharmacology |
| 2022 | High | Intestinal Gpr17 is co-expressed in GLP-1-expressing enteroendocrine cells (EECs). Acute genetic ablation of Gpr17 in intestinal epithelium improves glucose tolerance and increases GLP-1 (but not GIP) secretion in response to glucose or lipid. In an in vitro EEC model, GPR17 overexpression or agonism reduces voltage-gated calcium currents and decreases cAMP production, two factors critical for GLP-1 secretion. | PMID:34986353 | Cell reports |
| 2022 | Medium | GPR17 forms functional heterodimers with CXCR2 and CXCR4, as shown by co-immunoprecipitation and molecular dynamics simulations. GPR17-CXCR2 heterodimers functionally influence each other's signaling (mutual regulation of cAMP), while CXCR4 can influence GPR17 functionality but not vice versa. | PMID:36613703 | International journal of molecular sciences |
| 2023 | Medium | GPR17 inhibition in GPR17/ID2 axis in oligodendrocytes after subarachnoid hemorrhage: selective Gpr17 knockdown in oligodendrocytes via AAV reduces ID2 expression, promotes OPC differentiation, restores myelin sheath integrity, and improves cognitive deficits. Bidirectional modulation of ID2 confirmed that ID2 mediates downstream effects of GPR17. | PMID:37935878 | Translational stroke research |
| 2024 | Medium | GPR17 in BLA glutamatergic neurons regulates anxiety-like behaviors via the BLA-to-ventral hippocampal CA1 glutamatergic projection. CRS increases GPR17 expression in BLA neurons; GPR17 inhibition or knockdown in BLA reduces anxiety; overexpression increases anxiety susceptibility. GPR17 modulates BLA glutamatergic neuronal activity required for anxiolytic effects. | PMID:39664418 | Acta pharmaceutica Sinica. B |

## Citations

- PMID:16990797
- PMID:19561298
- PMID:19625605
- PMID:19838178
- PMID:20148890
- PMID:21209081
- PMID:21956849
- PMID:22682251
- PMID:23288840
- PMID:23640798
- PMID:23908386
- PMID:24150254
- PMID:24613411
- PMID:26180086
- PMID:26228571
- PMID:26620557
- PMID:26971834
- PMID:27270750
- PMID:27733608
- PMID:28254957
- PMID:30865888
- PMID:31444216
- PMID:31611548
- PMID:34120140
- PMID:34144038
- PMID:34986353
- PMID:36105372
- PMID:36214386
- PMID:36613703
- PMID:37935878
- PMID:39664418
