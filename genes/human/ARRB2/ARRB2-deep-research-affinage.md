---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARRB2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P32121
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 21
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARRB2 (human)

## Current model (mechanistic narrative)

ARRB2 (β-arrestin 2) is a multifunctional cytoplasmic scaffolding protein that assembles multi-protein complexes downstream of activated G protein-coupled receptors to both dampen and redirect signaling [PMID:32035036]. Structurally, it couples to dimeric family C GPCRs through combined 'tail' and 'core' interactions, supporting receptor desensitization. As a negative regulator of inflammatory signaling, ARRB2 is recruited together with TRAF6 and PP2A to the DRD5 receptor via specific motifs, where it impairs TRAF6-mediated NF-κB activation and pro-inflammatory gene expression [PMID:32035036], and it binds the NLRP3 inflammasome to suppress its activation until competed away by SUMOylated TRPC1 [PMID:39921112]. ARRB2 also sequesters JNK in the cytoplasm of sensory neurons to restrain mu-opioid receptor-driven JNK signaling in a ligand-specific manner [PMID:22491351], and participates in an AKT/ARRB2/PDE4 lipid-raft complex that degrades cAMP [PMID:26549736]. Beyond suppression, ARRB2 directly binds and activates ERK1/2 and AKT to scaffold proliferative and pro-survival MAPK signaling across endothelial progenitor cells, prostate cancer, and GPR54/KISS1R-dependent neuroprotection [PMID:32863967, PMID:38341429, PMID:33989759]. Physiologically, ARRB2 counterbalances GPCR signaling to control fluid homeostasis and blood pressure in salt-sensitive hypertension in an isoform-specific manner [PMID:36215165], and its loss hyperactivates Akt-mTOR signaling with impaired autophagy and mitochondrial function [PMID:36796753]. ARRB2 expression is itself tightly controlled, being transcriptionally driven by STAT5B and Egr1 (the latter repressed via WDR4-DDX20) [PMID:38341429, PMID:37783676].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0140096 catalytic activity, acting on a protein, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System, R-HSA-5357801 Programmed Cell Death
- **partners:** TRAF6, PP2A, PDE4, AKT, ERK1/2, JNK, NLRP3, TRPC1
- **complexes:** AKT/ARRB2/PDE4 complex, DRD5-ARRB2-TRAF6-PP2A complex, NLRP3/ARRB2 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | Dopamine receptor DRD5, via EFD and IYX(X)I/L motifs in its C-terminal and IC3 loop, directly recruits both TRAF6 and ARRB2 to form a multi-protein complex also containing TAK1, IKKs, and PP2A. Within this complex, ARRB2 acts as a negative regulator of TRAF6, and the DA-DRD5-ARRB2-PP2A signaling axis impairs TRAF6-mediated activation of NF-κB and expression of pro-inflammatory genes. | PMID:32035036 | Molecular cell |
| 2015 | Medium | ARRB2 directly participates in an AKT/ARRB2/PDE4 trimeric complex that is recruited into the lipid raft to degrade cAMP. miR-150 represses ARRB2 (and PDE4) expression and prevents this complex from entering the lipid raft, thereby interrupting cAMP degradation and inhibiting IL-2 and TNF production via the NF-κB pathway. | PMID:26549736 | Immunology letters |
| 2023 | High | Loss of BMPR2 in pulmonary artery smooth muscle cells (PASMC) causes upregulation of ARRB2 via a pERK1/2-pP38-pSMAD2/3 cascade. Elevated ARRB2 in turn activates pAKT-mediated inactivation of GSK3-beta, drives CTNNB1 (β-catenin) nuclear translocation, and reduces RHOA and RAC1, producing a hypocontractile, hyperproliferative phenotype. Genetic reduction of ARRB2 in BMPR2-deficient PASMC restores normal signaling and contractility and prevents persistent pulmonary hypertension in mice with inducible SMC-specific BMPR2 loss. | PMID:36744494 | Circulation research |
| 2012 | High | β-arrestin 2 (ARRB2/β-arr2) sequesters JNK in the cytoplasm of dorsal root ganglion neurons; deletion of β-arr2 results in altered intracellular distribution of JNK and phospho-cJun, and unmasks morphine-specific (but not fentanyl-specific) activation of the JNK cascade. JNK inhibitors reverse the enhanced analgesia, reduced locomotion, and enhanced sensitization phenotypes of β-arr2-/- mice to wild-type levels, placing ARRB2 as a negative regulator of JNK signaling downstream of mu-opioid receptor activation. | PMID:22491351 | Neuropsychopharmacology |
| 1994 | Medium | The human ARRB2 gene was chromosomally mapped to band 17p13 by fluorescence in situ hybridization (FISH), establishing its physical genomic location. | PMID:7695743 | Genomics |
| 2021 | Medium | In endothelial progenitor cells (EPCs), ARRB2 physically interacts with and activates ERK1/2 and AKT signaling pathways, promoting EPC proliferation, migration, adhesion, tube formation, and protection from hypoxia-induced apoptosis. ARRB2-overexpressing EPCs transplanted into ischemic hind-limb mice showed significantly improved blood flow restoration and capillary density. | PMID:32863967 | Theranostics |
| 2021 | Medium | ARRB2 induces hepatic lipid metabolism disorders and lipid accumulation through the AMPK pathway in alcoholic fatty liver, increasing both fatty acid and cholesterol synthesis; knockdown of Arrb2 in mouse liver in vivo and in AML-12 cells in vitro reversed lipid accumulation, and LC-MS metabolomics identified primary bile acids as the most significantly altered hepatic lipid metabolites. | PMID:33871024 | Clinical science |
| 2021 | Low | ARRB2 promotes colorectal cancer cell growth, motility, and apoptosis resistance by regulating the expression of Wilms tumor 1 associated protein (WTAP); knockdown of ARRB2 decreased WTAP expression and attenuated cancer pathway activation. | PMID:33367479 | Acta biochimica et biophysica Sinica |
| 2021 | Medium | GPR54 (KISS1R) requires ARRB2 as a functional adaptor to mediate neuroprotective effects of kisspeptin-54 (KP54); ARRB2 siRNA knockout offsets the neuroprotective effects of KP54, and the pathway operates through ARRB2/AKT/GSK3β to reduce oxidative stress and neuronal apoptosis after subarachnoid hemorrhage. | PMID:33989759 | Free radical biology & medicine |
| 2025 | Medium | SUMOylated TRPC1 in microglia facilitates interaction between TRPC1 and ARRB2; normally ARRB2 binds to NLRP3 to suppress inflammasome activation. SUMOylation of TRPC1 disrupts the NLRP3/ARRB2 complex by competing for ARRB2 binding (ARRB2 binds residues 46–61 of TRPC1 N-terminus), thereby activating NLRP3 signaling and exacerbating neuroinflammation after stroke. | PMID:39921112 | Neurobiology of disease |
| 2023 | Medium | WDR4 acts as an adaptor that promotes nuclear localization of DDX20 and bridges DDX20 with transcription factor Egr1, thereby inhibiting Egr1-promoted transcriptional expression of ARRB2. This WDR4-mediated transcriptional suppression of ARRB2 contributes to bladder cancer progression and lymph node metastasis. | PMID:37783676 | Oncogenesis |
| 2024 | Medium | STAT5B acts as a transcription factor that directly drives ARRB2 transcription downstream of PRL/PRLR signaling; ARRB2 in turn physically binds ERK1/2, enhancing phosphorylation of ERK1/2 and activating the MAPK pathway to promote prostate cancer progression. | PMID:38341429 | Cell death & disease |
| 2022 | Medium | ARRB2 deficiency (global knockout) in mice causes elevated saline intake at baseline and exacerbated fluid intake and pressor response under DOCA-salt hypertension, indicating that ARRB2 counterbalances canonical GPCR signaling to regulate fluid homeostasis and blood pressure in salt-sensitive hypertension. ARRB1 knockout did not produce the same saline intake phenotype, indicating ARRB2 specificity. | PMID:36215165 | Hypertension |
| 2023 | Medium | Deletion of Arrb2 in mice causes hyperactivation of Akt-mTOR signaling in the hippocampus, resulting in decreased autophagy (reduced LC3B), and mitochondrial dysfunction characterized by reduced membrane potential and ATP production and increased ROS in hippocampal neurons. | PMID:36796753 | Neuroscience |
| 2025 | Medium | REG3A functions as an exocytosis protein that binds to GPR54, increasing membrane localization of GPR54, which then engages ARRB2 as a scaffolding molecule to activate ERK1/2 signaling and suppress gemcitabine-induced apoptosis in pancreatic cancer cells. | PMID:40935160 | Biochemical pharmacology |
| 2022 | Low | ARRB2 is the direct target of miR-361, and the lncRNA GATA3-AS1 acts as a ceRNA to sequester miR-361, thereby indirectly upregulating ARRB2. ARRB2 activates the Src/Akt pathway in endometrial carcinoma cells, promoting invasion and migration. | PMID:35788718 | Journal of molecular medicine |
| 2025 | Low | ARRB2 stabilizes CDC25A mRNA through IGF2BP1 in an m6A-dependent manner; CDC25A in turn promotes FOXO3 phosphorylation and cytoplasmic retention, enabling Snail1 transcription and EMT, thereby facilitating cervical cancer proliferation and metastasis. | PMID:40119070 | NPJ precision oncology |
| 2025 | Low | METTL3-dependent m6A methylation of ARRB2 mRNA upregulates ARRB2 protein expression in intrahepatic cholangiocarcinoma; elevated ARRB2 then promotes YAP nuclear translocation and activates the Raf-MEK-ERK signaling axis to drive ICC malignant progression and resistance to pemigatinib. | PMID:41986296 | Cell death & disease |
| 2025 | Medium | In Treg cells, β2-AR agonist terbutaline increases ARRB2 expression and phospho-ERK1/2 levels; ARRB2 gene silencing reduces this pERK1/2 increase and impairs TGF-β and IL-10 production, while ARRB2 overexpression enhances these effects. Adoptive transfer of ARRB2-overexpressing Treg cells into CIA mice reduces joint inflammation and Th17 cytokine production, placing the β2-AR/ARRB2/ERK1/2 axis as a non-canonical signaling pathway that enhances Treg suppressive function. | PMID:41107955 | Arthritis research & therapy |
| 2025 | Medium | Cryo-EM structures of mGluR8 with β-arr1 and molecular dynamics simulations reveal that β-arrestin (including β-arr2 as part of mGluR/β-arr1/β-arr2 megacomplexes identified by combinatorial mutagenesis) couples to dimeric family C GPCRs with 2:1 or 2:2 stoichiometry via 'tail' and 'core' interactions, and that β-arr-bound mGluR8 adopts a transducer-specific active state; steric interaction with both subunits and lipid bilayer supports a desensitization mechanism. | — | bioRxiv |
| 2026 | Low | In hepatocytes, Arrb2 remodels bile acid metabolism by upregulating Cyp7a1, increasing levels of the bile acid metabolite 6-ketoLCA; 6-ketoLCA in turn activates TGR5 on macrophages to promote M2 polarization, thereby attenuating hepatic ischemia-reperfusion injury. The drug dutasteride was identified as an enhancer of the Arrb2 promoter that upregulates Arrb2 expression. | PMID:42043875 | Hepatology communications |

## Citations

- PMID:22491351
- PMID:26549736
- PMID:32035036
- PMID:32863967
- PMID:33367479
- PMID:33871024
- PMID:33989759
- PMID:35788718
- PMID:36215165
- PMID:36744494
- PMID:36796753
- PMID:37783676
- PMID:38341429
- PMID:39921112
- PMID:40119070
- PMID:40935160
- PMID:41107955
- PMID:41986296
- PMID:42043875
- PMID:7695743
