---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ERBB4
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q15303
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 37
citation_count: 37
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ERBB4 (human)

## Current model (mechanistic narrative)

ERBB4/HER4 is a neuregulin-activated receptor tyrosine kinase that couples extracellular EGF-family ligand binding to both canonical cytoplasmic signaling and a distinctive nuclear/mitochondrial signaling mode, with essential roles in cardiac and neural development, GABAergic circuit function, and tissue homeostasis [PMID:7902537, PMID:7477376]. Ligand binding drives formation of an asymmetric kinase-domain dimer structurally identical to that of activated EGFR, which is required for kinase activation and autophosphorylation [PMID:18334220, PMID:20022944], and cryo-EM of near-full-length HER4 homodimers and HER2/HER4 heterodimers shows that glycan modifications and interface dynamics distinguish these dimer states [PMID:38498590]. Activated ERBB4 engages the Shc-MAPK pathway and, in an isoform-dependent manner, PI3K-Akt: the CYT-1 cytoplasmic isoform activates PI3K-Akt and supports survival and chemotaxis whereas CYT-2 does not [PMID:7759543, PMID:11343971]. Uniquely among ErbB receptors, the JM-a isoform undergoes sequential TACE/ADAM17-mediated ectodomain shedding followed by presenilin/γ-secretase cleavage to release a soluble intracellular domain (4ICD); blocking γ-secretase cleavage abolishes nuclear translocation, STAT5A-driven transcription, mitochondrial accumulation, and apoptosis [PMID:10744726, PMID:15746097]. In the nucleus 4ICD potentiates STAT5A activity through direct serine phosphorylation events and coactivates ERα at estrogen-responsive promoters, forming an autocrine loop with estrogen-induced ERBB4 [PMID:15863494, PMID:16912174], while at mitochondria 4ICD acts as a BH3-only protein requiring an intact BH3 domain and BAK to trigger cytochrome c release and apoptosis, an activity suppressed by BCL-2 [PMID:15746097, PMID:18676864]. In the nervous system ErbB4 mediates NRG1 signaling to control excitatory and inhibitory synapses and GABAergic interneuron function, governing hippocampal-prefrontal synchrony and attention [PMID:17521571, PMID:29628188]; it also promotes inhibitory synapse formation through a kinase-independent trans-adhesive interaction with Slitrk3 via its extracellular RLD domain [PMID:34226493]. Timeline evidence links ERBB4 mutations that reduce NRG1-stimulated autophosphorylation to amyotrophic lateral sclerosis (ALS19) [PMID:24119685].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060089 molecular transducer activity, GO:0140110 transcription regulator activity, GO:0098631 cell adhesion mediator activity, GO:0140313 molecular sequestering activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death, R-HSA-74160 Gene expression (Transcription), R-HSA-112316 Neuronal System, R-HSA-1266738 Developmental Biology
- **partners:** NRG1, SHC1, STAT5A, ESR1, BAK1, BCL2, SLITRK3, PTPN21
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1993 | High | Heregulin (neuregulin) is a specific ligand for HER4/ErbB4 that directly activates HER4's intrinsic tyrosine kinase activity and induces tyrosine phosphorylation; heregulin fails to phosphorylate HER2 in the absence of HER4, indicating HER4 is required for heregulin signal transduction. | PMID:7902537 | Nature |
| 1995 | High | ErbB4 is an essential in vivo receptor for neuregulins in cardiac muscle differentiation (myocardial trabeculation) and axon guidance in the CNS hindbrain; ErbB4-null mice die mid-embryogenesis from failed ventricular trabeculation. | PMID:7477376 | Nature |
| 1995 | Medium | Heregulin-induced HER4 activation leads to tyrosine phosphorylation of Shc adaptor proteins, implicating Shc as a downstream signaling molecule in HER4-mediated signal transduction. | PMID:7759543 | The Journal of biological chemistry |
| 1998 | Medium | ErbB4 homodimerization at high expression levels is required for neuregulin-stimulated, IL-3-independent cell proliferation; low ErbB4 expression allows neuregulin-induced phosphorylation but is insufficient to couple activated ErbB4 to mitogenic cellular signaling. | PMID:9699674 | Cancer research |
| 2000 | High | TACE (tumor necrosis factor-alpha-converting enzyme/ADAM17) is the metalloprotease required for regulated ectodomain shedding of the HER4 JM-a isoform; the juxtamembrane sequence specific to JM-a confers susceptibility to TACE-mediated cleavage, while JM-b is resistant. | PMID:10744726 | The Journal of biological chemistry |
| 2000 | Medium | The two cytoplasmic ErbB4 isoforms (CYT-1 and CYT-2) differ in signaling: both couple to the Shc-MAPK pathway, but only CYT-1 activates PI3K-Akt signaling; CYT-2 isoform is defective in stimulating cellular survival and chemotaxis, while both can stimulate proliferation. | PMID:11343971 | Trends in cardiovascular medicine |
| 2005 | High | Presenilin-dependent gamma-secretase processing of ErbB4 is required to release the 4ICD intracellular domain; the gamma-secretase-resistant transmembrane mutant ERBB4-V673I retains normal cell-surface signaling but fails to translocate to the nucleus, cannot activate STAT5A-driven beta-casein promoter, and fails to accumulate in mitochondria or induce apoptosis. | PMID:15746097 | The Journal of biological chemistry |
| 2005 | High | ERBB4 potentiates STAT5A transcriptional activity through phosphorylation of STAT5A at Ser-127/Ser-128 (required for subsequent Tyr-694 phosphorylation and DNA binding) and Ser-779 (required for stable interaction with ERBB4 and gene activation); ERBB4 expression is required in vivo for STAT5A Ser-779 phosphorylation in mammary gland. | PMID:15863494 | The Journal of biological chemistry |
| 2006 | High | Ligand-activated ERBB4 undergoes proteolytic processing to release 4ICD, which accumulates in mitochondria and promotes cytochrome c efflux; 4ICD functions as a BH3-only protein requiring an intact BH3 domain and BAK (not BAX) to initiate mitochondrial apoptosis; BCL-2 interaction suppresses 4ICD-induced apoptosis. | PMID:16778220 | Cancer research |
| 2006 | High | Estrogen promotes association between estrogen receptor alpha (ERα) and ERBB4; the proteolytically processed 4ICD translocates to the nucleus in a ligand-bound ER-dependent manner and the nuclear ER/4ICD complex selectively coactivates estrogen-inducible promoters (PgR, SDF-1 but not pS2); ERBB4 is itself an estrogen-inducible gene, establishing an autocrine loop. | PMID:16912174 | Cancer research |
| 2006 | Medium | An activating transmembrane mutation (I658E) in ERBB4 increases receptor tyrosine phosphorylation ~5-fold, enhances nuclear translocation and STAT5A-driven beta-casein promoter activation, and potentiates proapoptotic function in multiple cancer cell lines while untransformed cells are resistant. | PMID:16832345 | Oncogene |
| 2006 | High | Heregulin/HER4-induced growth inhibition and G2/M delay in breast cancer cells requires BRCA1 induction via JNK signaling; HER4 activates JNK to upregulate BRCA1 expression independent of HER2 and cell cycle phase; BRCA1 knockdown abolishes HER4-mediated mitotic delay. | PMID:16914727 | Molecular and cellular biology |
| 2007 | High | The CYT-2 ErbB4 ICD (ICD2) accumulates in the nucleus to a significantly greater extent than CYT-1 ICD (ICD1); ICD2 shows higher tyrosine phosphorylation and greater in vitro kinase activity than ICD1; kinase-dead ICD2 K751R mutation blocks tyrosine phosphorylation and significantly reduces nuclear translocation; ICD2 is more efficient than ICD1 in promoting STAT5 target gene beta-casein transcription. | PMID:17486069 | Oncogene |
| 2007 | High | ErbB4, as a postsynaptic target of NRG1, is recruited into excitatory synapses by synaptic activity; overexpressed ErbB4 selectively enhances AMPA synaptic currents and increases dendritic spine size; preventing NRG1/ErbB4 signaling destabilizes synaptic AMPA receptors and causes loss of synaptic NMDA currents and spines. | PMID:17521571 | Neuron |
| 2008 | High | Crystal structures of the ErbB4 kinase domain in active and lapatinib-inhibited forms reveal that active ErbB4 kinase adopts an asymmetric dimer conformation identical to that of activated EGFR/ErbB1; mutagenesis of intact ErbB4 in Ba/F3 cells confirms the functional importance of this asymmetric dimer for ErbB4 activation; lapatinib binds an inactive kinase conformation. | PMID:18334220 | Structure |
| 2008 | High | 4ICD functions as an ERα coactivator and, upon tamoxifen treatment, the ERα-4ICD interaction is disrupted while 4ICD accumulates in mitochondria as a proapoptotic BH3-only protein; BAK activation (independent of BAX) and BCL-2 inhibition of tamoxifen apoptosis support 4ICD involvement; HER4 with mutated BH3 domain fails to restore tamoxifen sensitivity in xenograft model. | PMID:18676864 | Cancer research |
| 2009 | High | Her4 kinase domain is activated ~40-fold upon nickel-liposome-mediated dimerization in a concentration-dependent, sigmoidal (cooperative) manner consistent with asymmetric dimer activation; Her3 activates Her2/neu but is a poor activator of Her4; mutation of Her3 C-lobe residues (952)ENI(954) to Her4-corresponding sequence enhances Her3-mediated Her4 activation, demonstrating sequence-specific heterodimerization requirements. | PMID:20022944 | The Journal of biological chemistry |
| 2010 | Medium | ErbB4 JM-a isoform promotes enhanced autophosphorylation and cell survival via release of soluble ICD that associates with transcription factor AP-2 to promote PDGFRA transcription; JM-b isoform cells undergo starvation-induced death; PDGFR-α and AP-2 are required for JM-a survival; cells expressing JM-b are rescued by PDGF-BB, identifying PDGFRA as an ErbB4 isoform-specific target gene. | PMID:20943952 | Molecular biology of the cell |
| 2010 | Medium | KRAB-associated protein 1 (Kap1) binds to multiple ErbB4 isoforms independently of ErbB4 kinase activity and is not an ErbB4 substrate; Kap1 reduces ERBB4 transcription; ErbB4 upregulation and MDM2 suppression jointly accelerate p21(CIP1) accumulation in response to DNA damage. | PMID:20858735 | Molecular cancer research |
| 2010 | Medium | ErbB4 promotes COX-2 expression in colon epithelial cells by increasing COX-2 mRNA stability through a Src- and PI3K-dependent mechanism; ErbB4 transactivates EGFR upon heregulin stimulation via heterodimerization, and COX-2 inhibition reverses ErbB4-mediated cell survival and soft-agar colony formation. | PMID:20585313 | Laboratory investigation |
| 2013 | High | ErbB4 associates with GABAA receptor α1 subunit (GABAR α1) in hippocampal interneurons; a NRG1-mediated ErbB4 signaling pathway, independent of its tyrosine kinase activity, reduces postsynaptic GABAA receptor currents on inhibitory interneurons via clathrin-mediated endocytosis and protein kinase C; ErbB4-null mice have diminished cortical GABAR α1 expression. | PMID:24218551 | PNAS |
| 2013 | Medium | ALS19-associated ERBB4 mutations (p.Arg927Gln in kinase domain; p.Arg1275Trp in C-terminal domain) reduce autophosphorylation of ErbB4 upon NRG-1 stimulation, establishing that loss of neuregulin-ErbB4 signaling underlies ALS pathogenesis. | PMID:24119685 | American Journal of Human Genetics |
| 2015 | Medium | ERBB4 activates the SREBP-2 cholesterol biosynthetic pathway via PI3K and mTORC1/2 (but not AKT or mTORC1 alone) signaling downstream; NRG1-activated ERBB4 ICD induces SREBP-2 target genes (HMGCR, HMGCS1, LDLR) to increase LDL uptake and cholesterol biosynthesis; SREBP site 1 protease inhibition or pan-ERBB inhibition (lapatinib) blocks NRG1-induced cholesterol gene expression. | PMID:26535009 | Science signaling |
| 2015 | Medium | Four activating ERBB4 mutations in lung adenocarcinoma (Y285C, D595V, D931Y, K935I) increase basal and ligand-induced ErbB4 phosphorylation, enhance ErbB4 dimerization and trans-activation in both homodimers and ErbB4-ErbB2 heterodimers, and markedly increase proteolytic release of signaling-competent ErbB4 ICD. | PMID:26050618 | Oncogene |
| 2017 | Medium | ErbB4 in pro-inflammatory macrophages localizes to mitochondria; NRG4-induced ErbB4 activation causes mitochondrial membrane potential loss and apoptosis requiring proteases that generate the cleaved ErbB4 ICD, consistent with mitochondrial pathway apoptosis; NRG4/ErbB4 signaling limits colitis by clearing pro-inflammatory macrophages. | PMID:28230865 | Cell death & disease |
| 2017 | Medium | ErbB4 deletion in the liver suppresses p53 expression by inhibiting TP53INP1 expression, establishing an ERBB4-TP53INP1-P53 axis in hepatocellular carcinoma suppression. | PMID:28334319 | Carcinogenesis |
| 2018 | High | ErbB4 promotes inhibitory synapse formation through kinase-independent trans-adhesion: ErbB4 interacts in trans with postsynaptic Slitrk3 via ErbB4's extracellular RLD domain; kinase-dead ErbB4 K751M knock-in mice have normal inhibitory synapse numbers (unlike ErbB4-null mice), confirming kinase-independent mechanism. | PMID:34226493 | Translational psychiatry |
| 2018 | Low | S100A4 neuroprotection depends on ErbB4 expression and ErbB2/Akt signaling downstream of ErbB4; S100A4 and S100A4-derived peptides interact with ErbB4 (as well as ErbB1 and ErbB3) and signal through ErbB receptors to promote neuronal survival. | PMID:30083275 | Theranostics |
| 2018 | High | Acute ErbB4 kinase inactivation (chemical genetics) and optogenetic inhibition of ErbB4+ interneurons in the hippocampus reduce GABAergic activity, impair hippocampal-prefrontal synchrony, and diminish top-down attention; ErbB4 inactivation in prefrontal cortex alters attention but not synchrony, establishing hippocampal ErbB4 as specifically required for hippocampal-prefrontal synchronization. | PMID:29628188 | Neuron |
| 2011 | Medium | TNF transactivates ErbB4 through TACE-dependent release of HB-EGF; MEK (but not Src or p38) is required for this transactivation; TACE inhibition or ErbB4 ligand-binding blockade reverses ErbB4-mediated protection of colonic epithelial cells from TNF-induced apoptosis. | PMID:21617117 | American journal of physiology. Gastrointestinal and liver physiology |
| 2012 | Medium | In adult rat ventricular myocytes (ARVM), ErbB4 localizes to the nucleus as a full-length protein (not requiring PKC or gamma-secretase), as only the non-cleavable JM-b isoform is expressed in ARVM; ErbB4 kinase activity is required for doxorubicin-induced p53 and p21 upregulation in cardiac myocytes. | PMID:22244893 | Biochemical and biophysical research communications |
| 2015 | Medium | PTPN21 de-phosphorylates ErbB4, leading to upregulation of ErbB4 downstream signaling; phosphatase-dead PTPN21 (C1108S) and kinase-dead ErbB4 (K751R) both impede PTPN21-dependent signaling; PTPN21 promotes NRG3 expression through Elk-1 activation downstream of ErbB4. | PMID:25681686 | The international journal of biochemistry & cell biology |
| 2019 | Medium | ErbB4 promotes malignant peripheral nerve sheath tumor (MPNST) proliferation and survival via Ras-independent signaling through STAT3, STAT5, and phospholipase-Cγ pathways; ErbB4 ablation reduces Ras-independent kinase cascades while broad-spectrum ErbB inhibitors suppress Ras activation, demonstrating distinct ErbB4-specific signaling. | PMID:31291965 | Cell communication and signaling |
| 2021 | Medium | ErbB4 mediates Aβ-induced neurotoxicity through JNK/tau pathway activation; Aβ activates JNK via ErbB4 (distinct from NRG1β1-ErbB4 signaling), and ErbB4 siRNA knockdown decreases JNK and tau phosphorylation at Ser396/Thr205, Bax expression, and PSD-95/synaptophysin loss. | PMID:34212389 | The Journal of comparative neurology |
| 2024 | High | Cryo-EM structures of near full-length HER2/HER4 heterodimers and full-length HER4 homodimers bound to NRG1β and BTC reveal: HER2/HER4 heterodimer interface is less dynamic than HER2/EGFR or HER2/HER3; HER4 homodimers exhibit more large-scale dynamics than HER2/HER4 heterodimers; multiple glycan modifications on HER4 ectodomains stabilize HER4 homodimer interfaces over HER2/HER4 heterodimer interfaces. | PMID:38498590 | eLife |
| 2025 | High | Small-molecule compounds (EF-1 to EF-8) can activate ERBB4 by inducing receptor dimerization; EF-1 reduces cardiomyocyte death and hypertrophy and decreases cardiac fibroblast collagen production in an ERBB4-dependent manner; in vivo, EF-1 inhibits angiotensin-II-induced fibrosis and reduces doxorubicin/MI-induced heart damage, with no effect in Erbb4-null mice. | PMID:39794341 | Nature communications |
| 2023 | Medium | Peripheral Nrg4 signals via ErbB4 in hypothalamic paraventricular nucleus (PVN) oxytocin neurons; ErbB4 overexpression in PVN protects against obesity while ErbB4 knockdown in oxytocin neurons accelerates obesity; Nrg4-ErbB4 signaling excites oxytocin release, and oxytocin neuron ablation attenuates Nrg4's effect on energy balance. | PMID:37060105 | Advanced science |

## Citations

- PMID:10744726
- PMID:11343971
- PMID:15746097
- PMID:15863494
- PMID:16778220
- PMID:16832345
- PMID:16912174
- PMID:16914727
- PMID:17486069
- PMID:17521571
- PMID:18334220
- PMID:18676864
- PMID:20022944
- PMID:20585313
- PMID:20858735
- PMID:20943952
- PMID:21617117
- PMID:22244893
- PMID:24119685
- PMID:24218551
- PMID:25681686
- PMID:26050618
- PMID:26535009
- PMID:28230865
- PMID:28334319
- PMID:29628188
- PMID:30083275
- PMID:31291965
- PMID:34212389
- PMID:34226493
- PMID:37060105
- PMID:38498590
- PMID:39794341
- PMID:7477376
- PMID:7759543
- PMID:7902537
- PMID:9699674
