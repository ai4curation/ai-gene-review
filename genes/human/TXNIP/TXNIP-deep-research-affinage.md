---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TXNIP
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q9H3M7
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for TXNIP (human)

## Current model (mechanistic narrative)

TXNIP is a redox-responsive α-arrestin scaffold that couples cellular oxidative and metabolic state to glucose handling, antioxidant capacity, inflammation, and cell-fate decisions [PMID:38329960, PMID:27437069]. Its defining redox switch is the C247 disulfide bond with thioredoxin: this cysteine-dependent inhibition of thioredoxin oxidoreductase drives pro-oxidative, cytotoxic outcomes, and a cardiomyocyte C247S knock-in limits infarct size with reduced ROS [PMID:33652022]. Rising ROS releases TXNIP from thioredoxin and redirects it through its C-terminal arrestin (C-ARR) domain and di-leucine endocytic motif onto class I glucose transporters GLUT1–4, which TXNIP internalizes (binding GLUT1 in a 1:1, PI(4,5)P2-dependent manner) and routes to lysosomal degradation, thereby restraining glucose uptake, glycolysis, the hexosamine and pentose phosphate pathways [PMID:34478732, PMID:38329960]. TXNIP additionally acts as a tumor suppressor: it is required in vivo to prevent hepatocellular carcinoma, stabilizes p27(kip1) by blocking JAB1/CSN5-mediated nuclear export, promotes pVHL/CRM1-dependent nuclear export and degradation of HIF1α to suppress invasion, and restrains genome-wide Myc occupancy [PMID:16607285, PMID:15930262, PMID:18062927, PMID:36930677]. Under oxidative stress TXNIP relocates and directly binds NLRP3 to activate the inflammasome and downstream caspase-1/IL-1β release, linking it to gout, glucocorticoid/corticosterone, and high-glucose inflammatory responses [PMID:30833078, PMID:31586460, PMID:36881408]. It also engages signaling and stability partners including AMPK (driving mTORC1 inactivation, TFEB nuclear translocation, autophagy and fatty acid oxidation), STAT3, TAK1, and CHOP, the last stabilized by TXNIP to promote ER-stress apoptosis [PMID:33190588, PMID:33781783, PMID:38169654, PMID:37153733]. TXNIP abundance is set by extensive transcriptional control via glucose-6-phosphate/MondoA-Mlx, ChREBP, FoxO1, the glucocorticoid receptor, and SIRT6/SIRT1-dependent histone deacetylation, and by post-translational stability control through ERK phosphorylation at Thr349, NEDD4L-mediated ubiquitination, and USP5-mediated deubiquitination [PMID:31993438, PMID:33748706, PMID:16301999, PMID:35562171, PMID:37742607, PMID:31320475, PMID:37153733, PMID:37534934].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity, GO:0038024 cargo receptor activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005739 mitochondrion, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-168256 Immune System, R-HSA-1640170 Cell Cycle, R-HSA-8953897 Cellular responses to stimuli, R-HSA-74160 Gene expression (Transcription), R-HSA-392499 Metabolism of proteins, R-HSA-9612973 Autophagy
- **partners:** GLUT1, NLRP3, JAB1, VHL, AMPK, STAT3, TAK1, CHOP
- **complexes:** NLRP3 inflammasome, PLZF/FAZF/HDAC1 transcriptional repressor complex, pVHL-HIF1α complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | Medium | VDUP1/TXNIP interacts with promyelocytic leukemia zinc-finger (PLZF), Fanconi anemia zinc-finger (FAZF), and histone deacetylase 1 (HDAC1), forming a transcriptional repressor complex that suppresses IL-3 receptor and cyclin A2 promoter activity, causing G0/G1 cell-cycle arrest. | PMID:12821938 | Oncogene |
| 2005 | Medium | VDUP1/TXNIP interacts with JAB1 (CSN5) and blocks JAB1-mediated nuclear-to-cytoplasm translocation of p27(kip1), thereby stabilizing p27 and inhibiting cell proliferation. VDUP1-/- fibroblasts show reduced p27 and increased proliferation. | PMID:15930262 | Cancer research |
| 2005 | High | VDUP1/TXNIP is required for NK cell development in vivo; VDUP1-/- mice show profound reduction in NK cell numbers and decreased NK activity, with reduced CD122 expression demonstrating that VDUP1 is required for CD122 expression and NK maturation. | PMID:15723808 | Immunity |
| 2006 | High | TXNIP is a glucocorticoid receptor primary response gene; a functional glucocorticoid response element (GRE) in the TXNIP promoter mediates dexamethasone-induced transcription, and TXNIP expression is sufficient to induce apoptosis in T lymphoma cells; RNAi knockdown of TXNIP inhibits glucocorticoid-induced apoptosis. | PMID:16301999 | Oncogene |
| 2006 | High | Txnip deficiency in mice (HcB-19 strain with spontaneous Txnip mutation) causes spontaneous hepatocellular carcinoma (~40% incidence), with increased alpha-fetoprotein and p53, demonstrating Txnip is a tumor suppressor gene required in vivo to prevent HCC. | PMID:16607285 | Oncogene |
| 2007 | Medium | VDUP1/TXNIP associates with the beta-domain of pVHL, enhances the pVHL–HIF1α interaction, and promotes CRM1-dependent nuclear export and degradation of HIF1α, suppressing cell invasiveness and tumor metastasis. Blocking VDUP1 nuclear export with leptomycin B or NES mutation inhibits HIF1α destabilization. | PMID:18062927 | Biochimica et biophysica acta |
| 2016 | High | IL-1β down-regulates TXNIP transcription via inhibition of carbohydrate response element binding protein (ChREBP) activity, while IFNγ increases TXNIP post-transcriptionally by inducing ER stress, activating IRE1α, and suppressing miR-17, a microRNA that targets TXNIP mRNA. miR-17 knockdown mimics IFNγ effects on TXNIP; miR-17 overexpression blunts IFNγ-induced TXNIP elevation. | PMID:26858253 | The Journal of biological chemistry |
| 2018 | High | Hyaluronan/ECM remodeling triggers receptor tyrosine kinase-mediated induction of the mRNA decay factor ZFP36, which targets TXNIP transcripts for degradation; acute TXNIP decline enriches GLUT1 at the plasma membrane because TXNIP normally promotes internalization (endocytosis) of GLUT1, thereby increasing glycolysis and cell migration. | PMID:30197082 | Cell |
| 2019 | Medium | TXNIP directly interacts with and positively regulates phosphorylated AMPK (p-PRKAA), leading to inactivation of mTORC1 and nuclear translocation of TFEB, which promotes autophagy and fatty acid oxidation. Txnip-KO mice show impaired autophagy and fatty acid oxidation; rapamycin rescues this phenotype. | PMID:33190588 | Autophagy |
| 2019 | High | ERK MAPK phosphorylates TXNIP at Thr349 within a PXTP motif in its C-terminal α-arrestin domain, triggering ubiquitination and proteasomal degradation of TXNIP, thereby releasing thioredoxin oxidoreductase activity; ERK inhibition augments intracellular ROS and S-nitrosothiols. | PMID:31320475 | The Journal of biological chemistry |
| 2019 | Medium | TXNIP interacts with and shifts intracellularly from the nucleus to mitochondria under oxidative stress (MSU crystals); TXNIP directly binds NLRP3 under these conditions to activate the NLRP3 inflammasome and NF-κB signaling; antioxidants and TXNIP siRNA block this interaction and suppress inflammasome activation. | PMID:30833078 | Biochemical and biophysical research communications |
| 2019 | Medium | TXNIP nucleoprotein complex: TXNIP forms redox-sensitive high molecular weight complexes (~1000–1300 kDa) in the nuclear fraction, partially dissolved by DTT; binding partners identified by tandem affinity purification and proteomics include HSP90, HSP70, and Prp31. | PMID:31669268 | Archives of biochemistry and biophysics |
| 2021 | High | TXNIP interacts with GLUT1 in a 1:1 ratio, and this interaction requires phosphatidylinositol 4,5-bisphosphate (PI(4,5)P2); TXNIP acts as an adaptor for GLUT1 in clathrin-mediated endocytosis to reduce glucose uptake, using its C-terminal arrestin domain and di-leucine endocytic motif. | PMID:34478732 | Biochimica et biophysica acta. Biomembranes |
| 2021 | High | Txnip C247S mutation abolishes disulfide bond formation with thioredoxin; cardiomyocyte-specific C247S knock-in mice have smaller infarct sizes after myocardial infarction with reduced ROS, demonstrating that Txnip's inhibition of thioredoxin via C247 disulfide is required for its pro-oxidative, cytotoxic effects in the heart. | PMID:33652022 | Journal of molecular and cellular cardiology |
| 2021 | Medium | Txnip directly binds STAT3 (confirmed by co-immunoprecipitation) and activates the STAT3 signaling pathway in renal tubular epithelial cells, thereby promoting a profibrotic response and accelerating renal aging; STAT3 inhibitor blocks TXNIP-mediated fibrosis. | PMID:33781783 | Mechanisms of ageing and development |
| 2021 | Medium | Corticosterone (chronic stress hormone) increases TXNIP protein and TXNIP–NLRP3 binding in microglia; CRISPR/Cas9 knockout of Txnip inhibits corticosterone-induced caspase-1 activity and IL-1β release, placing Txnip upstream of the NLRP3 inflammasome in corticosterone-induced neuroinflammation. | PMID:31586460 | Neurochemistry international |
| 2022 | Medium | SIRT6 transcriptionally suppresses TXNIP by deacetylating H3K9ac and H3K56ac at the TXNIP locus (confirmed by ChIP), reducing TXNIP expression and thereby inhibiting microglial activation and promoting angiogenesis in cerebral ischemia. | PMID:35562171 | Cell death & disease |
| 2022 | Medium | PIAS3 interacts with SMAD2/3 to activate TGF-β signaling, increasing TXNIP expression; TXNIP is required downstream of PIAS3 for ferroptotic cell death in hepatocellular carcinoma cells. TXNIP knockdown reduces PIAS3-overexpression-induced ferroptosis; forced TXNIP re-expression restores ferroptosis sensitivity. | PMID:37689128 | Pharmacological research |
| 2022 | Medium | SIRT1 acts as an upstream negative regulator of TXNIP/NLRP3 inflammasome activity in lens epithelial cells under high glucose; si-SIRT1 and LV-SIRT1 had inverse effects on NLRP3 inflammasome activation, and TXNIP knockdown inhibited NLRP3-induced IL-1β secretion. | PMID:36881408 | Investigative ophthalmology & visual science |
| 2022 | High | TXNIP suppresses the osteochondrogenic transition of vascular smooth muscle cells (VSMCs) by inhibiting BMP signaling; smooth-muscle-specific Txnip knockout (Tagln-Cre; Txnip-flox) recapitulates increased atherosclerotic calcification and expanded osteochondrogenic clusters; BMP inhibitor K02288 abrogates the effect of TXNIP suppression on osteodifferentiation. | PMID:36448450 | Circulation research |
| 2023 | High | NEDD4L is the E3 ubiquitin ligase responsible for TXNIP ubiquitination and proteasomal degradation in hepatocytes; decreased NEDD4L in NASH leads to impaired TXNIP ubiquitination and accumulation of TXNIP protein. TXNIP C-terminus associates with the α-helix domain N-terminus of CHOP, decreasing CHOP ubiquitination and stabilizing CHOP protein to drive ER stress-mediated apoptosis. | PMID:37153733 | Theranostics |
| 2023 | High | TXNIP shuttles between thioredoxin (TRX) and class I GLUTs (GLUT1–4) depending on intracellular ROS levels; elevated ROS shifts TXNIP from TRX to GLUTs via the C-terminal arrestin (C-ARR) domain; TXNIP then promotes lysosomal degradation of GLUTs through its di-leucine endocytic motif, reducing glucose uptake and suppressing glycolysis, hexosamine biosynthesis, and the pentose phosphate pathway. | PMID:38329960 | PloS one |
| 2023 | Medium | USP5 deubiquitylase interacts with TXNIP (confirmed by co-immunoprecipitation) and stabilizes TXNIP by removing its ubiquitin modifications; USP5 knockdown reduces TXNIP levels, increases cell viability, and decreases inflammasome/apoptotic signaling in LPS-treated hepatocytes. | PMID:37534934 | Hepatology communications |
| 2023 | Medium | SIRT1 deacetylates H3K9 at the TXNIP promoter (demonstrated by ChIP-qPCR) to repress TXNIP transcription; exenatide (exendin-4) upregulates SIRT1, which reduces TXNIP H3K9ac and decreases XBP1s recruitment to the TXNIP promoter, lowering TXNIP expression and protecting against diabetic kidney disease. | PMID:37742607 | Biomedicine & pharmacotherapy |
| 2019 | Medium | Txnip BioID proximity labeling identified 31 interacting proteins; many interactions were disrupted by C247S mutation, demonstrating redox-dependent binding; hyperglycemia dynamically alters Txnip interactions, revealing that Txnip's pleiotropic functions are mediated through distinct, condition-specific protein complexes. | PMID:27437069 | Oxidative medicine and cellular longevity |
| 2018 | High | Oncogenic Ras suppresses TXNIP protein synthesis by reducing ribosome transit rate along the TXNIP mRNA coding region (translational elongation); the N-terminal nascent TXNIP polypeptide is the target for Ras-dependent translational repression, independent of codon usage, mRNA secondary structure, or miRNAs. | PMID:30037981 | Molecular and cellular biology |
| 2021 | Medium | ChREBP and FoxO1 both up-regulate TxNIP expression in hepatocytes; genetic studies in mice with liver-specific deletion of ChREBP or FoxO1 show that both transcription factors are required for full TxNIP induction in response to glucose and fasting, respectively. | PMID:33748706 | iScience |
| 2020 | Medium | Glucose-6-phosphate (G6P) directly activates the transcription factor heterodimer MondoA/Mlx to upregulate TXNIP expression; EMSA and endogenous knockdown confirmed G6P (not glucose itself) as the activating metabolic intermediate. Mutational analysis of MondoA identified GKL139-141 residues as mediating G6P binding. | PMID:31993438 | Frontiers in molecular biosciences |
| 2023 | High | MondoA-induced TXNIP transcription is activated by lactic acid via SENP1-dependent deSUMOylation of MondoA; in CD8+ T cells, the MondoA–TXNIP axis impairs TCR/CD28 signaling-induced activation by reducing glucose uptake and glycolysis; in Treg cells, TXNIP promotes immunosuppressive function. | PMID:40846790 | Nature metabolism |
| 2024 | Medium | TXNIP interacts with TAK1 (transforming growth factor β-activated kinase 1) in liver sinusoidal endothelial cells (LSECs) and suppresses the TAK1 pathway, thereby maintaining nitric oxide (NO) production; endothelial Txnip deletion leads to sinusoidal capillarization, reduced NO, increased pro-inflammatory cytokines, and aggravated alcohol-associated liver disease. | PMID:38169654 | International journal of biological sciences |
| 2019 | Medium | Elevated TXNIP in RPE cells undergoes downregulation under oxidative stress; TXNIP knockdown induces autophagic flux causing nuclear localization of p53, enhanced AMPK phosphorylation, disruption of tight junctions (via Src kinase phosphorylation), and increased HIF-1α leading to VEGF secretion from RPE cells. | PMID:31615975 | Experimental & molecular medicine |
| 2023 | High | TXNIP loss in MDA-MB-231 TNBC cells increases global Myc genome occupancy, allowing Myc to invade promoters and enhancers of additional target genes, expanding the Myc-dependent transcriptome without increasing Myc protein levels or Myc's intrinsic transcriptional activity. | PMID:36930677 | PLoS biology |

## Citations

- PMID:12821938
- PMID:15723808
- PMID:15930262
- PMID:16301999
- PMID:16607285
- PMID:18062927
- PMID:26858253
- PMID:27437069
- PMID:30037981
- PMID:30197082
- PMID:30833078
- PMID:31320475
- PMID:31586460
- PMID:31615975
- PMID:31669268
- PMID:31993438
- PMID:33190588
- PMID:33652022
- PMID:33748706
- PMID:33781783
- PMID:34478732
- PMID:35562171
- PMID:36448450
- PMID:36881408
- PMID:36930677
- PMID:37153733
- PMID:37534934
- PMID:37689128
- PMID:37742607
- PMID:38169654
- PMID:38329960
- PMID:40846790
