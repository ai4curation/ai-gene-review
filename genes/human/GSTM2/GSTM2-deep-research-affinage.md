---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GSTM2
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: P28161
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 20
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GSTM2 (human)

## Current model (mechanistic narrative)

GSTM2 is a dimeric class-mu glutathione S-transferase that conjugates glutathione to electrophilic substrates and, beyond detoxification, acts as a regulator of intracellular Ca2+ handling and redox-coupled signaling [PMID:8182750, PMID:2034681, PMID:18308613]. Crystallographic and kinetic analyses established its catalytic core: the active site binds glutathione first and releases chloride first in a steady-state ordered bi-bi mechanism, with a hydrophobic substrate pocket distinct from rodent orthologs [PMID:8182750, PMID:2034681]. In cardiac muscle GSTM2 localizes to the sarcoplasmic reticulum lumen, where it binds the luminal domain of the ryanodine receptor and modulates channel activity; its C-terminal helix 6 region, and specifically residues F157 and Y160, are necessary and sufficient to inhibit RyR2-mediated Ca2+ release and suppress cardiomyocyte contractility and Ca2+ transients independently of GSH binding [PMID:18308613, PMID:19168034, PMID:27612301]. GSTM2 transcription is controlled by Nrf2, which is required for both constitutive and inducible expression [PMID:11991805]. GSTM2 protein abundance is set by competing modifications at Cys174: SMURF1-mediated K48-linked ubiquitination at this residue drives proteasomal degradation, while Cys174 sulfenylation blocks that ubiquitination and stabilizes the protein, linking redox state to protein turnover [PMID:40772306, PMID:41637880]. Through these activities GSTM2 limits oxidative and DNA-damage-associated stress in multiple settings—suppressing STAT3 phosphorylation and Drp1-driven mitochondrial fission via direct STAT3 binding in astrocytes [PMID:41916017], and protecting against high-glucose-induced endothelial senescence [PMID:41637880]—and its elevation confers cytoprotective, therapy-resistant phenotypes in cancer, including AhR-driven, p38 MAPK-mediated resistance to androgen receptor inhibitors in prostate cancer [PMID:36038661].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0016787 hydrolase activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-8953897 Cellular responses to stimuli, R-HSA-392499 Metabolism of proteins, R-HSA-1643685 Disease
- **partners:** RYR2, RYR1, STAT3, SMURF1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | Crystal structure of human GSTM2-2 was determined in three crystal forms at resolutions of 1.85–3.5 Å. The active site that binds hydrophobic substrates differs significantly from the rat class mu GST3-3 ortholog, with a 2 Å shift in a helix C-terminus and heterogeneity in the last 15 residues of the carboxy terminus. Electron density confirmed glutathione (but not the dinitrobenzene portion of the ligand) binds in the active site. | PMID:8182750 | Journal of molecular biology |
| 1991 | High | GSTM2 (product of the GST4 locus) encodes a class-mu glutathione S-transferase expressed in human muscle. Kinetic product-inhibition studies established a steady-state ordered bi-bi reaction mechanism: glutathione is the first substrate bound, and chloride ion is the first product released. Chloride ion also acts as an inhibitor of the muscle enzyme. | PMID:2034681 | Proceedings of the National Academy of Sciences of the United States of America |
| 2002 | High | Nrf2 transcription factor is required for constitutive and inducible hepatic expression of GSTM2. Nrf2 knockout mice showed constitutive GSTM2 protein and mRNA reduced to 3–60% of wild-type levels, and BHA-induced upregulation of GSTM2 was attenuated in knockouts. | PMID:11991805 | The Biochemical journal |
| 2008 | Medium | GSTM2-2 protein is localized to the lumen of the sarcoplasmic reticulum (SR) in cardiac muscle (but not skeletal muscle), where it modifies ryanodine receptor (RyR) activity by binding to the luminal domain of the RyR channel complex. Luminal GSTM2-2 activates both cardiac RyR2 and skeletal RyR1 by increasing open probability and conductance in a manner independent of luminal Ca2+ concentration. | PMID:18308613 | The international journal of biochemistry & cell biology |
| 2009 | High | The C-terminal half of GSTM2-2 (lacking the GSH binding site) is sufficient for inhibition of cardiac RyR2 but not activation of skeletal RyR1. The C-terminal helix 6 sequence is the critical structural element: fragments containing helix 6 inhibited Ca2+ release from cardiac SR, while fragments containing helices 5–8 cross-linked to RyR2 but not RyR1. Helical structure in the helix 6 region is required for efficacy. | PMID:19168034 | Biochemical pharmacology |
| 2016 | High | The C-terminal domain of GSTM2 (GSTM2C) enters neonatal rat ventricular cardiomyocytes, reduces spontaneous contraction frequency, decreases myocyte shortening, reduces Ca2+ transient amplitude, and prolongs Ca2+ transient rise time. Mutations F157A and Y160A within GSTM2C abolished these effects, demonstrating that these residues are required for RyR2 inhibitory activity in intact cardiomyocytes. | PMID:27612301 | PloS one |
| 2001 | Medium | The murine GSTM2 gene consists of 8 exons. The transcription start site is 40 bp upstream of the initiating AUG. Maximal promoter activity resides in a 170 bp 5'-flanking region; deletion analysis revealed repressor elements between −170 and −402 bp. An SP1 site at −38 is essential for promoter activity (deletion abolished activity). The promoter contains eight putative Myb responsive elements and is transcriptionally activated by t-Myb but not c-Myb. | PMID:11404019 | Gene |
| 2013 | Medium | GSTM2 can functionally compensate for absent GSTM1 activity in GSTM1-null individuals. GSTM2 shows maximum structural homology to GSTM1 in silico; total plasma GST activity is similar regardless of GSTM1 genotype; and transient knockdown of GSTM1 in HeLa cells leads to upregulation of GSTM2 protein, which is confirmed by GSTM2 overexpression rescue experiments. | PMID:24048194 | Scientific reports |
| 2022 | Medium | GSTM2 mediates resistance to second-generation androgen receptor inhibitors (enzalutamide, apalutamide, darolutamide) in prostate cancer. Elevated GSTM2 in enzalutamide-resistant cells is driven by the upstream transcription factor aryl hydrocarbon receptor (AhR). Mechanistically, GSTM2 protects cells from oxidative stress-associated damage and activates the p38 MAPK pathway to antagonize enzalutamide effects. Overexpression of GSTM2 in sensitive cells converted them to a resistant phenotype. | PMID:36038661 | Oncogene |
| 2023 | Medium | GSTM2 overexpression in a TAC-induced heart failure mouse model reduced cardiac hypertrophy progression. GSTM2 attenuated DNA damage and extrachromosomal circular DNA (eccDNA) production in cardiomyocytes, thereby reducing interferon-I-stimulated macrophage inflammation in heart tissue. | PMID:38037116 | Cell & bioscience |
| 2024 | Medium | GSTM2 delivered via fibroblast-derived extracellular vesicles to aging skin alleviates oxidative stress in dermal fibroblasts by modulating mitochondrial oxidative phosphorylation, and promotes fibroblasts to secrete NACA (Nascent Polypeptide-Associated Complex Alpha subunit) by paracrine signaling, which in turn regulates epidermal cell turnover through the ROS-ERK-ETS-Cyclin D pathway. | PMID:38825668 | Journal of nanobiotechnology |
| 2025 | Medium | SMURF1 acts as an E3 ubiquitin ligase that targets GSTM2 for ubiquitin-mediated proteasomal degradation in gastric cancer cells. SMURF1 overexpression suppressed GSTM2 protein levels and enhanced cell proliferation, migration, and invasion, while SMURF1 silencing reduced GSTM2 ubiquitination and stabilized GSTM2 protein. | PMID:40772306 | Histology and histopathology |
| 2026 | Medium | GSTM2 protein is stabilized by sulfenylation at Cys174, which inhibits K48-linked ubiquitination at the same residue and prevents proteasomal degradation. The small molecule HCY-NBD promotes this Cys174 sulfenylation, thereby stabilizing GSTM2 and protecting vascular endothelial cells from high-glucose-induced senescence and calcification in vitro and in db/db mice in vivo. | PMID:41637880 | Redox biology |
| 2026 | Medium | GSTM2 directly interacts with STAT3 in astrocytes, suppressing STAT3 phosphorylation and thereby downregulating Drp1 signaling, which protects against mitochondrial fragmentation and oxidative stress in diabetes-associated cognitive dysfunction. Identified by immunoprecipitation-mass spectrometry and validated by surface plasmon resonance. | PMID:41916017 | Redox biology |
| 2025 | Medium | YTHDF1 (an m6A reader protein) regulates GSTM2 mRNA and protein levels in malignant rhabdoid tumor cells. YTHDF1 knockout reduced both GSTM2 mRNA and protein, increased susceptibility to ferroptosis, and impaired the glutathione-related signaling pathway. GSTM2 overexpression in YTHDF1 KO cells partially restored the oncogenic phenotype. | PMID:40481948 | Cell biology and toxicology |
| 2020 | Medium | GSTM2 expression is induced by gemcitabine treatment in pancreatic cancer cell lines. siRNA-mediated knockdown of GSTM2 increased apoptosis and decreased viability of gemcitabine-treated pancreatic cancer cells. shRNA-induced GSTM2 downregulation enhanced gemcitabine sensitivity in an orthotopic pancreatic tumor mouse model. | PMID:33341341 | Pancreatology |
| 2000 | Low | EGCG (epigallocatechin gallate) specifically induces GSTM2 subunit expression in rat liver in a dose- and time-dependent manner (~2-fold at protein and mRNA levels), without substantially affecting GSTA1/2 or GSTM1 subunits at the same doses. The induction originates near hepatic veins and spreads outward over time. | PMID:10927022 | Biochemical pharmacology |
| 2003 | Low | Butyrate specifically induces GSTM2 protein and mRNA expression in human colon cancer HT29 cells (GSTM2 undetectable in controls, induced ~14-fold at mRNA level after 24 h) and in colon fibroblasts (1.7-fold protein induction). GSTM1 and GSTT1 were not induced by butyrate in the same cells. | PMID:12896903 | Carcinogenesis |
| 2016 | Low | GSTM2 knockdown in swine testis cells suppresses phosphorylation of STAT1 (consistent with GSTM2 binding to STAT1), which in turn regulates expression of uterus receptivity-related genes (CCLs, IRF9, IFITs, MXs, OAS). GSTM2 was also found to affect SRC, OPN, and SLC expression. | PMID:27905550 | Scientific reports |
| 2025 | Low | GSTM2-targeted small molecules (NBDHEX analogues) selectively inhibit GSTM2 enzymatic activity in vitro, activate the JNK pathway, and induce apoptosis in breast cancer and pancreatic cancer cell lines. Compound 5b combined with gemcitabine significantly reduced tumor growth in vivo in an NSG mouse model, overcoming gemcitabine resistance. | PMID:bio_10.1101_2025.10.20.683468 | bioRxiv |

## Citations

- PMID:10927022
- PMID:11404019
- PMID:11991805
- PMID:12896903
- PMID:18308613
- PMID:19168034
- PMID:2034681
- PMID:24048194
- PMID:27612301
- PMID:27905550
- PMID:33341341
- PMID:36038661
- PMID:38037116
- PMID:38825668
- PMID:40481948
- PMID:40772306
- PMID:41637880
- PMID:41916017
- PMID:8182750
- PMID:bio_10.1101_2025.10.20.683468
