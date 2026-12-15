---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1A1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P05023
self_evaluation_pairwise: tie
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

# Affinage mechanistic annotation for ATP1A1 (human)

## Current model (mechanistic narrative)

ATP1A1 encodes the catalytic α1 subunit of the Na+/K+-ATPase, an ATP-driven plasma-membrane ion pump whose activity governs cation gradients, membrane potential, and—in mutant or ligand-bound states—intracellular signaling [PMID:23416519, PMID:24082052, PMID:30388404]. Somatic and germline missense mutations impair pump function and reduce Na+ and K+ binding affinities, producing abnormal cation permeabilities and membrane depolarization; structural modeling localizes representative substitutions (e.g. Gly99Arg) to the gateway of the ion-binding pocket [PMID:24082052, PMID:30388404]. This pump dysfunction underlies aldosterone-producing adrenal adenoma through inappropriate depolarization and autonomous aldosterone secretion [PMID:23416519, PMID:24082052], and additional pathogenic variants cause renal hypomagnesemia with seizures [PMID:30388404], axonal Charcot-Marie-Tooth neuropathy where ATP1A1 localizes to the axolemma and Schmidt-Lanterman incisures [PMID:29499166], hereditary spastic paraplegia [PMID:31705535], and a neurodevelopmental phenotype with intellectual disability [PMID:38504481]. CMT-causing variants act not through haploinsufficiency—protein-null heterozygosity is tolerated in mice and humans—but require a malfunctioning dominant protein product, in some cases destabilized by proteasomal degradation [PMID:31373411, PMID:37659504]. Beyond ion transport, ATP1A1 functions as a signaling receptor: cardiotonic steroids or natural-product ligands bind it (with a defined binding site at residue T804 and resistance residues Gly98/Gly99) to trigger Src kinase activation, EGFR transactivation, and downstream ERK/AKT and Ca2+ signaling that regulates cell proliferation, junctional integrity, and EMT [PMID:28203706, PMID:31114755, PMID:34681640, PMID:39227746, PMID:39754293]. This Src-coupled receptor function is exploited by multiple viruses—coronaviruses, RSV, PEDV, and PRRSV—which engage ATP1A1 as an attachment/entry factor driving macropinocytic and caveolae-mediated uptake [PMID:25653449, PMID:31381610, PMID:36835408, PMID:41773865]. ATP1A1 also acts as an unconventional secretion factor, recruiting FGF2 at the inner plasma-membrane leaflet via a direct cytoplasmic-domain interaction [PMID:25533462], and mediates heterocellular tumor-fibroblast contact through homophilic ATP1A1 binding that promotes invasion [PMID:35618735]. ATP1A1 protein abundance is controlled by ubiquitin-dependent turnover involving GPR37, TRIM8/LAPTM4B, and UBQLN4, linking its stability to AKT/mTOR and lysosomal signaling [PMID:39730361, PMID:40665639, PMID:41362742].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0001618 virus receptor activity, GO:0060089 molecular transducer activity, GO:0098631 cell adhesion mediator activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease, R-HSA-5653656 Vesicle-mediated transport
- **partners:** FGF2, SRC, EGFR, GPR37, LAPTM4B, TRIM8, UBQLN4, FXYD1
- **complexes:** Na+/K+-ATPase (α1/β heterodimer)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | Somatic hotspot mutations in ATP1A1 (encoding the Na+/K+-ATPase α1 subunit) cause loss of pump activity and strongly reduced affinity for potassium, leading to inappropriate membrane depolarization in adrenal cells and autonomous aldosterone secretion. | PMID:23416519 | Nature genetics |
| 2013 | High | The ATP1A1 Gly99Arg mutation (somatic, found in APA) severely impairs ATPase activity, reduces apparent Na+ affinity for phosphorylation and K+ affinity for dephosphorylation (indicating decreased Na+ and K+ binding), and causes membrane depolarization when overexpressed in adrenal cells; structural modeling indicates the substitution interferes with the gateway to the ion binding pocket. | PMID:24082052 | Hypertension (Dallas, Tex. : 1979) |
| 2015 | High | ATP1A1 is required for coronavirus (MHV, FIPV, MERS-CoV) and VSV entry into host cells; cardiotonic steroid binding to ATP1A1 (at nanomolar concentrations that do not inhibit ion transport) activates Src signaling that inhibits virus entry at an early stage, causing virion accumulation near the cell surface and reduced membrane fusion. | PMID:25653449 | Journal of virology |
| 2014 | High | ATP1A1 (α1-chain of Na/K-ATPase), but not the β1- or β3-chains (ATP1B1/ATP1B3), is required for efficient unconventional secretion of FGF2; in the absence of β-chains, a direct protein-protein interaction between the cytoplasmic domain of ATP1A1 and FGF2 occurs with submicromolar affinity, suggesting ATP1A1 acts as a recruitment factor for FGF2 at the inner leaflet of the plasma membrane. | PMID:25533462 | The Journal of biological chemistry |
| 2018 | High | De novo mutations in ATP1A1 (catalytic α1 subunit of Na+/K+-ATPase) cause not only loss of pump function but also abnormal cation permeabilities leading to membrane depolarization, underlying renal hypomagnesemia and refractory seizures. | PMID:30388404 | American journal of human genetics |
| 2018 | High | Missense mutations in ATP1A1 cause autosomal-dominant CMT2 (axonal peripheral neuropathy); two-electrode voltage clamp in Xenopus oocytes demonstrated significant reduction in Na+ current activity in some ouabain-insensitive ATP1A1 mutants, indicating loss-of-function of the Na+/K+ pump. ATP1A1 localizes to the axolemma of myelinated sensory and motor axons and to Schmidt-Lanterman incisures. | PMID:29499166 | American journal of human genetics |
| 2019 | High | ATP1A1 is required for macropinocytic entry of RSV into respiratory epithelial cells; RSV triggers clustering of ATP1A1 in the plasma membrane (dependent on viral attachment glycoprotein G), activating c-Src kinase signaling that transactivates EGFR at Tyr845, culminating in macropinosome formation and RSV uptake. | PMID:31381610 | PLoS pathogens |
| 2012 | Medium | In zebrafish brain ventricle development, Atp1a1 (Na,K-ATPase α subunit) regulates neuroepithelial permeability and CSF production downstream; RhoA acts downstream of Atp1a1 (and its regulatory subunit Fxyd1) in neuroepithelium formation and permeability modulation, while CSF production requires Atp1a1 but not Fxyd1 or RhoA. | PMID:22683378 | Developmental biology |
| 2017 | Medium | ATP1A1 in Sertoli cells regulates tight junctions (claudin 11) and gap junctions (connexin 43) through the Src-EGFR-ERK1/2-CREB signaling pathway; 50 nM ouabain (signaling dose) activates this pathway and increases transepithelial electrical resistance, while 1 mM ouabain (pump-inhibitory dose) has opposite effects; Src and MAPK pathway inhibitors abolish ouabain-induced junctional regulation. | PMID:28203706 | Biology of reproduction |
| 2022 | Medium | ATP1A1 overexpressed in tumor cells binds homophilically to ATP1A1 on fibroblasts (heterocellular contact), inducing calcium oscillations, NF-κB activation, and activin A secretion in fibroblasts, which promotes EMT in tumor cells and myofibroblast activation; silencing ATP1A1 or neutralizing activin A suppresses tumor invasion. | PMID:35618735 | Nature communications |
| 2019 | Medium | ATP1A1 knockdown in glioma stem cells inhibits ERK1/2 and AKT pathway activation through suppression of Src phosphorylation, reducing cell proliferation, survival, and causing G1 arrest; rescue of ATP1A1 expression restores proliferation, placing ATP1A1 upstream of Src in this signaling axis. | PMID:31114755 | Frontiers in oncology |
| 2021 | Medium | ATP1A1 L104R mutation (APA-associated) stimulates cell proliferation and increases intracellular Ca2+ (measured by Fluo-4), enhances Src phosphorylation, and increases NKA expression in adrenal cells; low-concentration ouabain further potentiates Src phosphorylation in mutant cells. | PMID:34681640 | International journal of molecular sciences |
| 2019 | Medium | ATP1A1 mutations causing intermediate CMT disease lead to proteasomal degradation of the ATP1A1 protein (loss-of-function), without affecting mRNA levels; the mutations (p.S207F and p.G877S) downregulate protein levels by promoting proteasomal turnover. | PMID:31373411 | Human mutation |
| 2023 | Medium | GPR37 interacts with ATP1A1 and promotes its ubiquitination-induced proteasomal degradation, thereby limiting activation of the AKT/mTOR signaling pathway; GPR37 knockdown stabilizes ATP1A1 and increases AKT/mTOR activity. | PMID:39730361 | Cell death & disease |
| 2025 | Medium | LncDARS-AS1 directly binds ATP1A1 protein, preventing its interaction with UBQLN4 and subsequent proteasomal degradation, thereby enhancing Na+/K+-ATPase activity and promoting osteosarcoma metastasis; digoxin targeting NKA inhibits tumor growth. | PMID:40665639 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) |
| 2024 | High | Periplogenin (PPG) directly binds ATP1A1 at residue T804 (forming a hydrogen bond); T804A substitution abolishes PPG binding and confers resistance to PPG's cytotoxic activity both in vitro and in vivo in xenograft models. | PMID:39227746 | Scientific reports |
| 2023 | Medium | ATP1A1 serves as a receptor/attachment factor for PEDV; the CT structural domain of ATP1A1 interacts with PEDV S1 protein; knockdown or inhibition of ATP1A1 significantly reduces PEDV attachment; ATP1A1 co-localizes with PEDV S1 at the cell surface in early infection. | PMID:36835408 | International journal of molecular sciences |
| 2023 | Medium | ATP1A1-linked CMT disease requires a malfunctioning (dominant-negative or gain-of-abnormal-function) protein product from one allele; haploinsufficiency (protein-null heterozygosity) alone is not sufficient to cause disease in Atp1a1+/- mice up to 18 months, and a human carrier of a protein-null truncation variant (p.Y148*) was phenotypically normal. | PMID:37659504 | Biochimica et biophysica acta. Molecular cell research |
| 2019 | Medium | The ATP1A1 Pro600Ala mutation (CMT2-causing) is associated with defective in vitro neuronal differentiation of patient-derived iPSCs; ATP1A1 protein is undetectable in the few neurons derived from CMT iPSCs, and electrophysiological properties of derived neurons are less mature compared to controls. | PMID:31707753 | Journal of the peripheral nervous system : JPNS |
| 2022 | Medium | In a pancreatic ductal adenocarcinoma context, resibufogenin (RB) binds ATP1A1, activating Na+-K+-ATPase as a signaling receptor that triggers the intracellular MAPK/ERK pathway and Ca2+-mediated Src/FAK/Paxillin focal adhesion pathway, leading to G2/M arrest and inhibition of invasion. | PMID:35656311 | Frontiers in pharmacology |
| 2017 | Low | shRNA screen identified ATP1A1 knockdown as conferring sensitivity to aurilide B (a mitochondria-mediated apoptosis inducer); combined ATP1A1 inhibition with ouabain potentiated aurilide B sensitivity, suggesting ATP1A1 regulates mitochondria-mediated apoptosis. | PMID:28515454 | Scientific reports |
| 2023 | Low | ATP1A1 regulates tumor progression in colon cancer through the ERK5 signaling pathway; ATP1A1 knockdown suppresses cell proliferation, migration, and invasion and induces apoptosis, with microarray revealing altered expression of EGFR, MAP2K5, MAPK7, FOS, MYC, and BAD. | PMID:37407874 | Annals of surgical oncology |
| 2022 | Low | In ATP1A1 mutant APA, the VDR gene promoter is hypomethylated compared to non-functioning adenoma, leading to high VDR expression; VDR suppression abrogates ATP1A1 mutation-mediated cell proliferation in HAC15 cells, placing VDR downstream of ATP1A1 mutation in the proliferative signaling cascade. | PMID:35257799 | Molecular and cellular endocrinology |
| 2017 | Low | ATP1A1 overexpression in RCC cells inhibits proliferation and migration by increasing ROS production and suppressing the Raf/MEK/ERK signaling pathway, while downregulation of ATP1A1 promotes cancer development. | PMID:28484360 | Clinical proteomics |
| 2023 | Medium | LAPTM4B interacts with ATP1A1 and prevents its TRIM8-mediated K63-linked ubiquitination and proteasomal degradation, stabilizing ATP1A1 to enhance lysosomal acidification and promote EGFR-TKI resistance in NSCLC. | PMID:41362742 | International journal of biological sciences |
| 2025 | Medium | ATP1A1 is required for PRRSV-2 attachment and internalization; PRRSV glycoprotein GP4 interacts with the fourth extracellular region (ER4) of ATP1A1 (dependent on GP4 C-terminus); ATP1A1-Src signaling activates EGFR and caveolin-1 to enable viral uptake via macropinocytosis and caveolae/raft-mediated endocytosis; internalized virions traffic to ATP1A1/CD163-positive early endosomes for uncoating. | PMID:41773865 | mBio |
| 2025 | Medium | ATP1A1 directly binds odoamide (marine natural product); mutations at Gly98 and Gly99 of ATP1A1 confer resistance to odoamide cytotoxicity; ATP1A1 was identified as the specific binding protein by affinity chromatography with an odoamide probe, and odoamide-induced apoptotic cell death is critically dependent on interaction with ATP1A1. | PMID:39754293 | Chembiochem : a European journal of chemical biology |
| 2004 | Medium | Mouse embryos homozygous for a null mutation in the Na/K-ATPase α1-subunit (Atp1a1) are able to undergo compaction and cavitation (blastocyst formation), demonstrating that the α1-isozyme is not strictly required for trophectoderm fluid transport during preimplantation development; other Na/K-ATPase isoforms provide functional redundancy. | PMID:15147760 | Mechanisms of development |
| 2023 | Medium | Calcium oxalate crystal deposition decreases ATP1A1 expression in renal cells and activates the ATP1A1/Src/ROS/p38/JNK/NF-κB signaling pathway; overexpression of ATP1A1 or treatment with pNaKtide (specific inhibitor of ATP1A1/Src complex) inhibits this signaling cascade and reduces crystal-cell adhesion and stone formation. | PMID:36871182 | Redox biology |
| 2023 | Medium | ATP1A1 loss-of-function variant Gly903Arg (p.G903R) causes significantly reduced HEK cell viability in an ouabain resistance assay, demonstrating loss of ATPase function; variant is associated with developmental delay, intellectual disability, and autism. | PMID:38504481 | Annals of clinical and translational neurology |
| 2019 | Low | Hereditary spastic paraplegia (HSP) is caused by a de novo ATP1A1 variant (p.L337P); functional studies in heterologous expression systems and homology modeling provide evidence for pathogenicity of this variant affecting Na+/K+-ATPase function. | PMID:31705535 | Clinical genetics |
| 2026 | Medium | Combined knockdown of ATP1A1 (Na/K-ATPase) and GJA5 (connexin 40) in iPSC-derived atrial myocardium induces significant beat irregularity and increased conduction heterogeneity, establishing these two factors as cooperative drivers of arrhythmogenesis; this is consistent with an inflammation-driven AF mechanism where both intercellular connectivity and ion flux are disrupted. | PMID:41868610 | Frontiers in immunology |

## Citations

- PMID:15147760
- PMID:22683378
- PMID:23416519
- PMID:24082052
- PMID:25533462
- PMID:25653449
- PMID:28203706
- PMID:28484360
- PMID:28515454
- PMID:29499166
- PMID:30388404
- PMID:31114755
- PMID:31373411
- PMID:31381610
- PMID:31705535
- PMID:31707753
- PMID:34681640
- PMID:35257799
- PMID:35618735
- PMID:35656311
- PMID:36835408
- PMID:36871182
- PMID:37407874
- PMID:37659504
- PMID:38504481
- PMID:39227746
- PMID:39730361
- PMID:39754293
- PMID:40665639
- PMID:41362742
- PMID:41773865
- PMID:41868610
