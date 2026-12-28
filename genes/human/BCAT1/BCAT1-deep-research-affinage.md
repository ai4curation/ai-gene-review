---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BCAT1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54687
self_evaluation_pairwise: loss
faith_pct: 100.0
n_discoveries: 36
citation_count: 36
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BCAT1 (human)

## Current model (mechanistic narrative)

BCAT1 (BCATc) is a cytosolic branched-chain amino acid transaminase that initiates BCAA catabolism by transferring amino groups from BCAAs to α-ketoglutarate (αKG), thereby consuming αKG, generating glutamate and branched-chain α-keto acids (BCKAs), and serving as a central regulator of intracellular αKG homeostasis across cancer and immune contexts [PMID:23793099, PMID:29144447]. By depleting αKG, BCAT1 restrains αKG-dependent dioxygenases—reducing TET activity to cause DNA hypermethylation that mimics IDH mutation [PMID:29144447], impairing KDM histone demethylases to elevate H3K9me3 and suppress ATM-dependent DNA repair [PMID:38340163], and reciprocally driving promoter H3K4me3 at inflammatory genes [PMID:40530920]—and stabilizing HIF1α by limiting EGLN1 activity [PMID:29144447]. Its catabolic products feed anabolic signaling: BCKA and leucine sustain mitochondrial metabolism, nucleotide biosynthesis, and mTORC1 activity, with αKG supplementation producing synthetic lethality in BCAT1-null glioblastoma [PMID:35499760, PMID:24847056]. BCAT1 also exerts catalysis-independent functions through a conserved CXXC redox motif that metabolizes H2O2, buffers ROS, and—during mitosis—promotes Aurora kinase B localization to centromeres to maintain chromosome segregation fidelity [PMID:36260995, PMID:35453368]. Beyond transamination, BCAT1 directly binds RhoC to elevate its GTPase activity, an interaction reinforced by BCKA binding to RhoC, thereby promoting cell motility [PMID:37337119]. BCAT1 expression is driven transcriptionally by c-Myc and NOTCH1 promoter binding and by DOT1L-mediated H3K79 methylation [PMID:23758864, PMID:39234857, PMID:26783998], while its protein stability is controlled by BCKDK phosphorylation and SIRT5 desuccinylation that antagonize STUB1/CHIP-mediated K48 ubiquitination and proteasomal degradation [PMID:38621458, PMID:39075053, PMID:40195331]. Through these axes BCAT1 supports proliferation, stemness, and therapy resistance in multiple cancers, lymphocyte and osteoclast function, and is induced in neurons and astrocytes consistent with a role in glutamate metabolism [PMID:15329886, PMID:15233768, PMID:39234857, PMID:40924473].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0016209 antioxidant activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol, GO:0005764 lysosome, GO:0005694 chromosome
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-4839726 Chromatin organization, R-HSA-162582 Signal Transduction, R-HSA-1640170 Cell Cycle, R-HSA-168256 Immune System, R-HSA-392499 Metabolism of proteins
- **partners:** RHOC, STUB1, BCKDK, SIRT5, IRE1, ZNF423, HUR, PLK4
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | BCAT1 initiates catabolism of branched-chain amino acids (BCAAs) in glioblastoma; suppression of BCAT1 in glioma cell lines blocked glutamate excretion and reduced proliferation and invasiveness in vitro, and decreased tumor growth in xenograft models. BCAT1 expression was dependent on α-ketoglutarate substrate concentration and could be suppressed by ectopic overexpression of mutant IDH1 in immortalized human astrocytes, linking IDH1 function to BCAT1 expression. | PMID:23793099 | Nature medicine |
| 2017 | High | BCAT1 is a critical regulator of intracellular α-ketoglutarate (αKG) homeostasis in AML stem cells: it transfers α-amino groups from BCAAs to αKG, consuming αKG. Knockdown of BCAT1 caused αKG accumulation, leading to EGLN1-mediated HIF1α protein degradation and growth/survival defects. Overexpression of BCAT1 decreased intracellular αKG and caused DNA hypermethylation through reduced TET enzyme activity, mimicking IDH mutation effects. | PMID:29144447 | Nature |
| 2017 | Medium | BCAT1 promotes mitochondrial biogenesis, ATP production, and represses mitochondrial ROS in breast cancer cells by activating mTOR (but not AMPK or SIRT1) signaling. Knockdown of BCAT1 repressed cell growth and colony formation. | PMID:28235484 | Biochemical and biophysical research communications |
| 2014 | High | TCR activation of CD4+ T cells triggers expression of cytosolic BCATc (BCAT1), which increases leucine transamination and lowers intracellular leucine. BCATc(-/-) T cells have higher intracellular leucine, elevated mTORC1 activation (increased phospho-S6 and 4EBP-1), and higher glycolytic rates than wild-type T cells. BCATc induction by TCR is blocked by the calcineurin/NFAT inhibitor cyclosporin A, placing NFAT upstream of BCAT1 expression. | PMID:24847056 | The Journal of biological chemistry |
| 2013 | High | c-Myc directly binds to the c-Myc binding site in the BCAT1 promoter and upregulates BCAT1 expression in nasopharyngeal carcinoma (NPC). Knockdown of c-Myc downregulates BCAT1, and BCAT1 knockdown reduces NPC cell proliferation, migration, and invasion. | PMID:23758864 | Molecular cancer |
| 2020 | Medium | In pancreatic cancer stroma, TGF-β–SMAD5 axis directly targets BCAT1 in cancer-associated fibroblasts (CAFs), dictating internalization of extracellular matrix to supply amino-acid precursors for BCKA secretion, which is then utilized by adjacent cancer cells. | PMID:32694827 | Nature metabolism |
| 2004 | Medium | BCATc (BCAT1) is expressed exclusively in neurons in the adult rat brain. In glutamatergic neurons (e.g., granule cells of cerebellum and dentate gyrus), BCATc localizes to axons and nerve terminals; in GABAergic neurons (Purkinje cells, hippocampal pyramidal basket cells), it is concentrated in cell bodies. BCATc is strongly expressed in the mossy fiber pathway. This localization supports a role in modulating glutamate availability for neurotransmitter release or GABA synthesis. | PMID:15329886 | The Journal of comparative neurology |
| 2022 | High | BCAT1 localizes to mitotic structures and has a non-metabolic function as a mitotic regulator. The BCAT1 CXXC redox motif controls cysteine sulfenylation specifically in mitotic cells, promotes Aurora kinase B localization to centromeres, and is required for accurate chromosome segregation in cancer and iPSC cells. Loss of BCAT1 causes mitotic errors; rescue requires the intact CXXC motif, not catalytic BCAA transaminase activity. | PMID:36260995 | Cell reports |
| 2022 | High | The BCAT1 CXXC motif can metabolize H2O2 in vitro (novel antioxidant activity), whereas CXXC-mutant BCAT1 or wild-type BCAT2 cannot. In AML cells, overexpression of wild-type BCAT1 reduces intracellular ROS compared to CXXS mutant, reduces myeloid differentiation markers, and protects against apoptosis, implicating the BCAT1 CXXC motif in redox buffering and myeloid differentiation block. | PMID:35453368 | Antioxidants (Basel, Switzerland) |
| 2023 | High | BCAT1 directly interacts with RhoC (identified by co-IP/pulldown), leading to elevation of RhoC GTPase activity. Additionally, the BCAA-derived metabolite branched-chain α-keto acid (BCKA) directly binds to RhoC and promotes its activity. A gain-of-function BCAT1 E61A mutation (enriched in gastric cancer) confers higher enzymatic activity, boosting BCAA catabolism, cell motility, and tumor development. BCAT1 KO-suppressed cell motility is rescued by BCAT1E61A expression or BCKA supplementation. | PMID:37337119 | Nature metabolism |
| 2022 | High | Loss of BCAT1 in IDH-wildtype GBM cells increases NAD+/NADH ratio but impairs oxidative phosphorylation, mTORC1 activity, and nucleotide biosynthesis. Supplementing αKG in BCAT1-loss cells causes synthetic lethality (not seen with loss of BCAT2, BCKDHA, or GPT2). Synthetic lethality is prevented by supplementation with BCKA (downstream BCAT1 products), placing BCAT1 in the pathway supplying BCKA for mitochondrial metabolism and biosynthesis. | PMID:35499760 | Cancer research |
| 2021 | Medium | BCAT1 enzymatic activity is required for osteoclast maturation: selective inhibition with gabapentin or expression of enzymatically dead BCAT1 (active-site mutant) abrogated RANKL-induced osteoclast differentiation. Valine was the most critical BCAA for osteoclast maturation, and BCAT1 activity sustains BCAA catabolism needed for this process. | PMID:35760874 | Experimental & molecular medicine |
| 2020 | Medium | BCAT1 binds the RNA-binding protein ZNF423 via AU-rich elements in the BCAT1 mRNA 3'-UTR (posttranscriptional regulation). BCAT1 protein then binds IRE1 on the ER to activate the IRE1–XBP-1–RIDD axis, leading to upregulation of BECN1 and Atg5 and autophagy activation in hypoxic pulmonary artery smooth muscle cells. | PMID:32938905 | Cell death & disease |
| 2024 | Medium | BCKDK (branched chain ketoacid dehydrogenase kinase) phosphorylates BCAT1 at S5, S9, and T312, increasing its catalytic and antioxidant activity and stability. STUB1 (CHIP) is the E3 ubiquitin ligase for BCAT1, ubiquitinating it for proteasomal degradation. BCKDK also phosphorylates STUB1 at S19, which disrupts the STUB1–BCAT1 interaction and inhibits BCAT1 ubiquitin-mediated degradation. This BCKDK–STUB1–BCAT1 cross-talk promotes GBM proliferation and temozolomide resistance. | PMID:38621458 | Cancer letters |
| 2024 | Medium | CHIP (STUB1) acts as an E3 ubiquitin ligase for BCAT1, interacting via its coiled-coil domain with BCAT1 to promote K48-linkage ubiquitin degradation via the proteasome at Lys360. CHIP-mediated BCAT1 degradation induces metabolic reprogramming, reduces glutathione (GSH) synthesis, increases oxidative stress, and sensitizes glioma cells to temozolomide. | PMID:39075053 | Cell death & disease |
| 2025 | Medium | SIRT5-mediated desuccinylation of BCAT1 at K39 inhibits BCAT1's interaction with the E3 ubiquitin ligase CHIP, preventing BCAT1 proteasomal degradation. BCAT1 stabilization by SIRT5 promotes glioma cell proliferation and ferroptosis resistance. BCAT1 overexpression rescues the proliferation inhibition and ferroptosis sensitivity caused by SIRT5 knockdown. | PMID:40195331 | Cell death & disease |
| 2016 | Medium | DOT1L histone methyltransferase regulates BCAT1 expression through H3K79 methylation at the BCAT1 locus in breast cancer cells. BCAT1 was identified as a DOT1L target gene responsible for DOT1L-mediated sphere formation and cell migration. | PMID:26783998 | Biochimie |
| 2021 | Medium | BCAT1 depletion of αKG in lung cancer cells promotes expression of SOX2, a transcription factor regulating cancer cell stemness and metastasis. shRNA-mediated BCAT1 knockdown reduced αKG levels, increased SOX2 expression, reduced cell migration in vitro, and inhibited metastasis to distal organs in nude mice. | PMID:34646394 | Theranostics |
| 2021 | Medium | BCAT1 decreases cisplatin sensitivity in cancer cells by inducing mTOR-mediated autophagy. Cisplatin upregulates BCAT1 expression; BCAT1 knockdown or leucine supplementation activates mTOR, inhibits autophagy, and increases cisplatin sensitivity. Chloroquine (autophagy inhibitor) phenocopies BCAT1 knockdown in vivo. | PMID:33568627 | Cell death & disease |
| 2024 | Medium | BCAT1-mediated BCAA catabolism generates leucine and other BCAAs that sustain SHOC2 (a leucine-rich repeat protein) expression, thereby maintaining the SHOC2-RAS-ERK signaling pathway and TNBC cell survival. Eupalinolide B (EB) directly binds and inhibits BCAT1 (confirmed by ABPP, pull-down, CETSA, MST), reducing BCAA synthesis, suppressing SHOC2-RAS-ERK signaling, and inducing apoptosis. | PMID:39490614 | Journal of advanced research |
| 2024 | High | NOTCH1 directly controls BCAT1 expression by binding to the BCAT1 promoter (ChIP validation). In a murine T-ALL model, Bcat1-deficient cells showed defects in developing leukemia. BCAT1 depletion in T-ALL cells redirected leucine metabolism toward production of 3-hydroxy butyrate (3-HB), an endogenous HDAC inhibitor, causing altered protein acetylation and sensitization to DNA-damaging agents. | PMID:39234857 | Haematologica |
| 2024 | Medium | In CD4+ T cells, BCAT1 generates β-hydroxy β-methylbutyric acid (HMB) as a metabolite from cytosolic leucine catabolism through BCAT1 and HPD/HPDL enzymes. HMB upregulates HIF1α mRNA, activating the mTORC1–HIF1α pathway and increasing IL-17 production in Th17 cells. BCAT1 inhibition (Bi2 or L-β-homoleucine) or silencing attenuates IL-17 production; HMB supplementation rescues this effect. In vivo, BCAT1 blockade mitigated EAE severity. | PMID:39085353 | Experimental & molecular medicine |
| 1999 | Medium | Overexpression of Bcat1/Eca39 in murine cells under serum deprivation leads to apoptotic cell death. The branched-chain keto acid α-ketoisocaproate (a product of BCAT1 leucine catabolism) can independently induce rapid apoptosis, suggesting BCAT1 promotes apoptosis via its metabolic products. | PMID:10471790 | FEBS letters |
| 2004 | Medium | Exogenous BDNF upregulates BCATc (BCAT1) mRNA and protein in astrocytes of the rat dorsal lateral geniculate nucleus following visual cortex lesion, as identified by mRNA fingerprinting and confirmed by RT-PCR and in situ hybridization. This upregulation is cell-type specific (astrocytes rather than neurons in this lesion context), suggesting that BDNF-mediated neuroprotection involves modulation of glutamate metabolism by astrocytes via BCATc. | PMID:15233768 | The European journal of neuroscience |
| 2022 | Medium | BCAT1 promotes osteoclast maturation through BCAA catabolism; enzymatic activity is required (enzymatically dead mutant abrogates maturation). BCAT1 loss or inhibition reduces mTORC1/S6K1 phosphorylation in osteoclast precursors, and ROS increase. mTORC1 stimulation rescues proliferation and reduces ROS in BCAT1 knockdown muscle cells, placing BCAT1 upstream of mTORC1–S6K1 signaling. | PMID:35562710 | BMC musculoskeletal disorders |
| 2022 | Medium | BCAT1 promotes AML by restricting αKG levels, leading to impaired αKG-dependent histone demethylase (KDM) activity, elevated H3K9me3, suppressed ATM expression, and impaired DNA damage repair. High BCAT1 AML cells have increased sensitivity to PARP inhibitors. | PMID:38340163 | Journal of molecular medicine |
| 2024 | Medium | BCAT1 in AML engages in bidirectional substrate reactions consuming BCAAs; BCAT1-driven leucine and αKG production activates mTOR (~2-fold higher p-S6K) in primary CLL cells with high BCAT1 expression. Disruption of BCAT1 in CLL-derived cell lines substantially reduces growth ex vivo. | PMID:39455853 | Leukemia |
| 2025 | High | In B cells, BCR/TLR9 costimulation highly induces BCAT1, which localizes to lysosomal membranes to support BCAA synthesis and mTORC1 activation. BCAT1 inhibition blunts BCR/TLR9-triggered (but not CD40L/IL-4-triggered) B cell proliferation, IL-10 expression, and lymphoma xenograft outgrowth. | PMID:40924473 | The Journal of clinical investigation |
| 2025 | Medium | BCAT1 activity in Müller cells is negatively regulated by polo-like kinase 4 (Plk4)-mediated phosphorylation at threonine 333. In diabetic conditions, elevated BCAT1 activity in Müller cells reduces intracellular αKG levels, increases H3K4me3 at promoters of inflammatory genes (IL-6, TNF-α), and boosts retinal inflammation. BCAT1 inhibitors reduce inflammatory gene expression and vascular leakage in diabetic retinas in vivo. | PMID:40530920 | Investigative ophthalmology & visual science |
| 2024 | Medium | BCAT1 is directly regulated by P2X1-mediated signaling: ATP–P2X1 signaling upregulates PBX3, which transactivates BCAT1. P2X1 phosphorylation at S387 and T389 is required for its leukemia-promoting effects. P2X1 deletion impairs leukemia-initiating cell (LIC) self-renewal in AML, an effect mediated through the PBX3–BCAT1 pathway. | PMID:36418376 | Leukemia |
| 2024 | Medium | BCAA/BCAT1 signaling enhances phosphorylation of CREB in TKI-resistant CML cells, which is required for maintenance of TKI-resistant leukemia. BCAT1 knockdown or BCAA deprivation abolishes CREB phosphorylation and leukemogenesis in a BCR-ABL T315I murine CML model. | PMID:39412615 | Cellular oncology |
| 2024 | Medium | Transcription factor EB (TFEB) directly regulates BCAT1 transcription to reprogram BCAA catabolism in pancreatic cancer cells. TFEB knockdown blocks BCAA catabolism by reducing BCAT1 expression, inhibiting proliferation and metastasis; combined BCAA deprivation and TFEB inhibition (eltrombopag) synergistically inhibits pancreatic cancer cell proliferation. | PMID:38938061 | Cell proliferation |
| 2024 | Medium | HuR RNA-binding protein directly interacts with BCAT1 mRNA, increasing its stability and translation, thereby upregulating BCAT1 protein and activating ERK5 signaling in castration-resistant prostate cancer. HuR KO or the HuR inhibitor KH-3 (which disrupts HuR–BCAT1 mRNA interaction) reduces BCAT1 expression and suppresses CRPC progression. | PMID:38369471 | Journal of translational medicine |
| 2019 | Medium | miR-124-3p directly targets the BCAT1 mRNA 3'-UTR, resulting in BCAT1 upregulation when miR-124-3p is suppressed. DNMT1-mediated promoter hypermethylation silences miR-124-3p expression, establishing a DNMT1→miR-124-3p→BCAT1 axis that promotes ESCC proliferation and migration. | PMID:31226958 | BMC cancer |
| 2021 | Medium | BCAT1 activates the PI3K/AKT/mTOR pathway in gastric cancer cells, and pharmacological blockade with LY294002 reverses tumor growth induced by BCAT1 overexpression. BCAT1 promotes angiogenesis, invasion, and proliferation through this pathway. | PMID:34164393 | Frontiers in cell and developmental biology |
| 2020 | Medium | BCATc (BCAT1) knockdown in TNBC cells significantly reduced insulin- and IGF-1-mediated proliferation, migration, and invasion. BCATc overexpression regulates proliferation through the PI3K/Akt axis while simultaneously attenuating the Ras/ERK pathway, ultimately increasing FOXO3a and Nrf2. | PMID:32523652 | Oncotarget |

## Citations

- PMID:10471790
- PMID:15233768
- PMID:15329886
- PMID:23758864
- PMID:23793099
- PMID:24847056
- PMID:26783998
- PMID:28235484
- PMID:29144447
- PMID:31226958
- PMID:32523652
- PMID:32694827
- PMID:32938905
- PMID:33568627
- PMID:34164393
- PMID:34646394
- PMID:35453368
- PMID:35499760
- PMID:35562710
- PMID:35760874
- PMID:36260995
- PMID:36418376
- PMID:37337119
- PMID:38340163
- PMID:38369471
- PMID:38621458
- PMID:38938061
- PMID:39075053
- PMID:39085353
- PMID:39234857
- PMID:39412615
- PMID:39455853
- PMID:39490614
- PMID:40195331
- PMID:40530920
- PMID:40924473
