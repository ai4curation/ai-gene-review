---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAMBI
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q13145
self_evaluation_pairwise: 
faith_pct: 100.0
n_discoveries: 32
citation_count: 32
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BAMBI (human)

## Current model (mechanistic narrative)

BAMBI is a transmembrane pseudoreceptor structurally related to TGF-β family type I receptors but lacking an intracellular kinase domain; it stably associates with TGF-β family receptors and inhibits BMP, activin, and TGF-β signaling through an intracellular domain that mimics the type I receptor homodimerization interface and blocks the assembly of functional receptor complexes [PMID:10519551, PMID:11064421]. Mechanistically, BAMBI cooperates with Smad7 to form an inhibitory ternary complex with the TGF-β type I receptor ALK5/TβRI, preventing Smad3 from engaging the receptor and thereby blocking Smad3 phosphorylation [PMID:19758997]. In endothelial cells it additionally restrains the alternative TGF-β route through ALK1, dampening SMAD1/5 and ERK1/2 phosphorylation to limit angiogenesis [PMID:22761782, PMID:25576053]. BAMBI expression is feedback-controlled by the very pathways it modulates: it is transcriptionally induced by TGF-β through tandem SMAD-binding elements bound directly by SMAD3/SMAD4 [PMID:15240101], by BMP via SMAD1/5 with SMAD4 [PMID:28578012], and by Wnt/β-catenin through TCF-4 [PMID:14660579]. Its expression is repressed by inflammatory signaling via an NF-κBp50/HDAC1 complex on the promoter [PMID:24448807] and by DNA promoter methylation in bladder and lung cancers [PMID:19326429, PMID:27197161], and is post-transcriptionally downregulated by miR-942 [PMID:30097701] and by m6A/YTHDF2-dependent mRNA decay [PMID:38099498]. Beyond receptor antagonism, BAMBI promotes Wnt/β-catenin signaling driving prosurvival, myogenic, trophoblast-invasive, and pro-differentiation programs [PMID:22406377, PMID:26247931, PMID:31786181]. Through these activities BAMBI shapes diverse processes including thrombus stability and endothelial anticoagulant function via thrombomodulin/TFPI [PMID:24627527, PMID:31351019], cardiac and renal fibrosis [PMID:23168040, PMID:32739209], adipogenesis [PMID:33158991], and tumor-associated TGF-β signaling [PMID:23034983, PMID:38099498].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-109582 Hemostasis, R-HSA-1266738 Developmental Biology
- **partners:** TGFBR1, ACVRL1, SMAD7, TGFBR2, SMAD2, SMAD3
- **complexes:** BAMBI-Smad7-ALK5 inhibitory ternary complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | BAMBI is a transmembrane pseudoreceptor structurally related to TGF-β family type I receptors but lacking an intracellular kinase domain. It stably associates with TGF-β family receptors and inhibits BMP, activin, and TGF-β signaling. Its inhibitory effect is mediated by its intracellular domain, which resembles the homodimerization interface of a type I receptor and prevents the formation of functional receptor complexes. | PMID:10519551 | Nature |
| 2000 | High | Zebrafish NMA (BAMBI ortholog) can associate with TGF-β type II receptors and bind to TGF-β ligand, and overexpression phenocopies inhibition of BMP signaling during development. | PMID:11064421 | Genesis |
| 2001 | Medium | Mouse Bambi expression is co-regulated with Bmp-4 and is induced in mouse embryonic fibroblasts by BMP-4, establishing a conserved BMP-4 synexpression group in mammals. | PMID:11165491 | Mechanisms of development |
| 2003 | High | BAMBI/NMA gene transcription is activated by the β-catenin/TCF-4 pathway in colorectal tumor cells; dominant-negative TCF-4 or a β-catenin–TCF interaction inhibitor represses BAMBI expression, and BAMBI overexpression inhibits TGF-β-mediated growth arrest. | PMID:14660579 | The Journal of biological chemistry |
| 2004 | High | TGF-β signaling directly induces BAMBI transcription through three tandem 13-bp SMAD-binding elements in the BAMBI promoter, with direct binding of SMAD3 and SMAD4 to this region. | PMID:15240101 | Biochemical and biophysical research communications |
| 2004 | Medium | NMA/BAMBI co-immunoprecipitates with TGF-β type I receptor (TGFβR-I) in gastric carcinoma cells and functions to block TGF-β-mediated growth inhibition and invasion suppression. | PMID:15138559 | Oncology reports |
| 2009 | High | Human BAMBI inhibits TGF-β signaling by: (1) interfering with type I/type II receptor complex formation, and (2) cooperating with Smad7 to form a ternary complex with the TGF-β type I receptor ALK5/TβRI, blocking Smad3 interaction with ALK5 and thus impairing Smad3 phosphorylation. | PMID:19758997 | The Journal of biological chemistry |
| 2009 | Medium | BAMBI gene promoter hypermethylation epigenetically silences BAMBI expression in a subset of high-grade bladder cancers. BAMBI overexpression in bladder cancer cells increases apoptosis and reduces TGF-β/BMP-induced cell migration. | PMID:19326429 | International journal of cancer |
| 2010 | High | BAMBI localizes to endothelial cells in the kidney. BAMBI mRNA is post-transcriptionally regulated via AU-rich elements in its 3' UTR (half-life ~60 minutes). BAMBI protein undergoes lysosomal/autolysosomal degradation; inhibition of lysosomes (bafilomycin) but not proteasomes prevents its degradation, and autophagy induction (rapamycin, serum starvation) promotes BAMBI degradation with co-localization in LC3+ autolysosomes. | PMID:20886049 | PloS one |
| 2010 | High | In BAMBI-knockout mice, elevated TGF-β family signaling in the spinal cord leads to nociceptive hyposensitivity that is reversible by the opioid antagonist naloxone, and is associated with increased POMC and proenkephalin mRNA in spinal cord; TGF-β family members (activin A, BMP-7) directly increase POMC/PENK mRNA in spinal cord explants, placing BAMBI as a negative regulator of TGF-β-driven endogenous opioid gene expression. | PMID:20107078 | The Journal of neuroscience |
| 2010 | Medium | BAMBI co-translocates with Smad2/3 to the nucleus upon TGF-β treatment in ovarian cancer cells, suggesting a nuclear function for BAMBI in modulating TGF-β signaling beyond receptor antagonism. | PMID:20189233 | Gynecologic oncology |
| 2012 | High | BAMBI expressed in endothelial cells modulates angiogenesis by inhibiting alternative TGF-β signaling (SMAD1/5 and ERK1/2 phosphorylation), most likely through the ALK1 receptor. BAMBI knockdown enhanced and overexpression reduced TGF-β-stimulated SMAD1/5 and ERK1/2 phosphorylation in HUVECs, and BAMBI-/- mice showed enhanced in vivo angiogenesis. | PMID:22761782 | PloS one |
| 2012 | High | BAMBI deletion in the heart leads to enhanced TGF-β signaling through both canonical (Smad2/3) and non-canonical (TAK1-p38, TAK1-JNK) pathways, resulting in exacerbated myocardial hypertrophy, fibrosis, and dysfunction under pressure overload. BAMBI deletion in primary cardiac fibroblasts exacerbated TGF-β-induced profibrotic responses, while BAMBI overexpression attenuated them. | PMID:23168040 | Biochimica et biophysica acta |
| 2012 | Medium | BAMBI functions as a negative regulator of adipogenesis and acts as a modulator of Wnt3a, TGF-β1, and BMP-4 anti- and pro-adipogenic effects in human preadipocytes. | PMID:22187378 | Diabetes |
| 2012 | High | BAMBI overexpression in human BM-MSCs inhibits TGF-β/Smad signaling and blocks differentiation to carcinoma-associated fibroblasts induced by tumor microenvironments, disrupting the cytokine network between MSCs and breast cancer cells and abolishing protumor effects in vitro and in vivo. | PMID:23034983 | Stem cells |
| 2012 | Medium | Metformin increases BAMBI expression in hepatic stellate cells (HSCs), which activates Wnt/β-catenin prosurvival signaling; siRNA knockdown of BAMBI in HSCs induces cell death, while BAMBI overexpression partially rescues AICAR-induced cell death. | PMID:22406377 | Cancer prevention research |
| 2014 | High | TLR4 and TNF-α signaling represses BAMBI transcription in hepatic stellate cells through binding of the NF-κBp50/p50 homodimer and HDAC1 to the BAMBI promoter (at -3166 bp upstream). NF-κBp50 silencing abolishes LPS-mediated BAMBI downregulation; a mutation in the NF-κBp50 binding site in the reporter prevents repression. | PMID:24448807 | The Journal of biological chemistry |
| 2014 | Medium | BAMBI promotes β-catenin nuclear translocation and inhibits adipogenesis in porcine preadipocytes via a feedback loop with Wnt/β-catenin signaling (BAMBI→β-catenin nuclear translocation→BAMBI). BAMBI knockdown reduces β-catenin accumulation and increases adipogenesis; BAMBI overexpression has the opposite effect. | PMID:24798646 | Biochemistry and cell biology |
| 2015 | High | Genetic deletion of BAMBI in mice leads to enhanced alternative TGF-β signaling (ERK1/2 and Smad1/5) in glomeruli, causing exacerbated albuminuria and glomerular injury in diabetes. MEK inhibition prevents TGF-β-induced Vegfr2 downregulation in BAMBI-/- glomeruli, placing BAMBI upstream of ERK1/2 in glomerular endothelial TGF-β signaling. | PMID:25576053 | Diabetes |
| 2015 | Medium | BAMBI promotes C2C12 myogenic differentiation through Wnt/β-catenin signaling: BAMBI knockdown reduces nuclear β-catenin translocation and Axin2 transcription, inhibiting differentiation, and LiCl activation of Wnt/β-catenin rescues the BAMBI knockdown phenotype. | PMID:26247931 | International journal of molecular sciences |
| 2016 | High | BAMBI is epigenetically silenced in NSCLC by DNA methylation. Reconstitution of BAMBI expression in NSCLC cells reduces TGF-β-induced EMT, migration, and invasion in vitro, and reduces tumor burden in vivo. | PMID:27197161 | Cancer research |
| 2017 | High | BMP2 up-regulates BAMBI expression in human granulosa-lutein cells via ALK2/3 receptors and SMAD1/5 (with SMAD4), which in turn inhibits TGF-β1-induced SMAD2/3 phosphorylation and MMP2 upregulation, establishing BAMBI as a BMP-responsive negative feedback regulator of TGF-β signaling in the ovary. | PMID:28578012 | Cellular signalling |
| 2017 | Medium | BAMBI overexpression in porcine granulosa cells promotes aromatase (CYP19A1) and StAR expression and increases estradiol and progesterone production. BAMBI blocks TGF-β1-induced SMAD3 phosphorylation and TGF-β1-mediated suppression of steroidogenesis, placing BAMBI as a positive regulator of granulosa cell steroidogenesis by inhibiting TGF-β/SMAD3 signaling. | PMID:28708530 | Theriogenology |
| 2018 | Medium | BAMBI is a HIF1α-dependent gene whose expression is reduced by HIF1 depletion. BAMBI is required for hypoxia-induced TGF-β signaling activation and epithelial polarity disruption; BAMBI-depleted cells fail to activate TGF-β signaling and retain epithelial polarity under hypoxia. | PMID:29685894 | Journal of cell science |
| 2018 | High | TGF-β and LPS induce miR-942 expression in hepatic stellate cells via Smad2/3 and NF-κB/p50, respectively. Induced miR-942 directly degrades BAMBI mRNA, thereby sensitizing HSCs to TGF-β fibrogenic signaling and LPS-induced inflammation, placing BAMBI as a miR-942 target in liver fibrosis. | PMID:30097701 | Archives of toxicology |
| 2018 | Medium | BAMBI protein shuttles between cytosol and membrane in skeletal muscle: it is exclusively cytosolic in resting muscle and enriched on the plasma membrane during muscle growth and regeneration. BAMBI co-localizes with fast-twitch (glycolytic) but not slow-twitch (oxidative) fibers. | PMID:30580997 | Biochemical and biophysical research communications |
| 2019 | High | BMP2 induces BAMBI expression (via ALK2/3 → SMAD1/5) in human trophoblast cells, and BAMBI is required for BMP2-induced activation of Wnt/β-catenin signaling (GSK3β phosphorylation, active β-catenin accumulation, cyclin D1 upregulation) and trophoblast invasion. | PMID:31786181 | Cellular signalling |
| 2014 | High | Endothelial (vessel wall) BAMBI, rather than platelet BAMBI, is the critical positive regulator of thrombus formation and stability in vivo. Bambi-/- mice and radiation chimeras with Bambi-/- bone marrow transplanted into Bambi+/+ hosts both form unstable thrombi, while Bambi+/+ bone marrow into Bambi-/- hosts restores stability. | PMID:24627527 | Blood |
| 2019 | High | Endothelial BAMBI controls fibrin generation and thrombus stability by modulating thrombomodulin and TFPI anticoagulant function. Bambi-/- mice show profoundly defective fibrin deposition; elevated thrombomodulin and TFPI in Bambi-/- endothelial cells enhances protein C activation, and blocking both thrombomodulin and TFPI in vivo fully restores fibrin accumulation and thrombus stability in Bambi-/- mice. | PMID:31351019 | Journal of thrombosis and haemostasis |
| 2020 | High | Podocyte-specific BAMBI deletion in diabetic mice enhances Smad3 activation and podocyte injury/loss, while endothelial-specific BAMBI deletion enhances Smad1/5 activation and EC proliferation; both accelerate diabetic nephropathy progression, revealing glomerular cell-specific TGF-β signaling routes controlled by BAMBI. | PMID:32739209 | Kidney international |
| 2020 | Medium | Adipose-specific BAMBI knockout (BAMBI AKO) mice show increased Nox4 expression, elevated ROS in cytoplasm and mitochondria, increased C/EBPβ DNA-binding activity, and enhanced adipogenesis, establishing BAMBI as a regulator of adipogenesis through control of Nox4-mediated ROS production. | PMID:33158991 | The Journal of biological chemistry |
| 2023 | High | In myeloid-derived suppressor cells (MDSCs), ionizing radiation reduces BAMBI expression via NF-κB-dependent YTHDF2 binding to and degradation of Bambi transcripts in an m6A-dependent manner. BAMBI suppresses MDSC tumor-infiltrating capacity and suppressive function by inhibiting TGF-β signaling. | PMID:38099498 | The Journal of clinical investigation |

## Citations

- PMID:10519551
- PMID:11064421
- PMID:11165491
- PMID:14660579
- PMID:15138559
- PMID:15240101
- PMID:19326429
- PMID:19758997
- PMID:20107078
- PMID:20189233
- PMID:20886049
- PMID:22187378
- PMID:22406377
- PMID:22761782
- PMID:23034983
- PMID:23168040
- PMID:24448807
- PMID:24627527
- PMID:24798646
- PMID:25576053
- PMID:26247931
- PMID:27197161
- PMID:28578012
- PMID:28708530
- PMID:29685894
- PMID:30097701
- PMID:30580997
- PMID:31351019
- PMID:31786181
- PMID:32739209
- PMID:33158991
- PMID:38099498
