---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GPR176
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: Q14439
self_evaluation_pairwise: win
n_discoveries: 12
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GPR176 (human)

## Current model (mechanistic narrative)

GPR176 is a constitutively active, SCN-enriched orphan class-A GPCR that suppresses cAMP signalling in an agonist-independent manner by coupling to the atypical Gz G-protein subclass, thereby setting the pace of circadian behaviour [PMID:26882873]. This Gz–cAMP activity operates in parallel to the Vipr2 pathway in the SCN [PMID:26882873] and is also embedded in a regulatory circuit with the neuropeptides Nmu/Nms that tunes light-induced phase shifts [PMID:35908898]. Efficient cell-surface expression of functional GPR176 depends on N-linked glycosylation at four conserved N-terminal asparagine residues, loss of which lowers protein levels and indirectly attenuates its cAMP-repressive output [PMID:32157140]. Beyond the clock, GPR176 functions as a pro-fibrotic and pro-tumorigenic effector: it drives fibroblast-to-myofibroblast transition through Smad2 phosphorylation and induction of αSMA, fibronectin, and collagen, and promotes fibrosis across multiple organs [PMID:38694958, PMID:39047914]. In cancer it physically engages the G-protein GNAS via its transmembrane helix 3–intracellular loop 2 region to activate cAMP/PKA signalling and repress mitophagy through the BNIP3L axis, promoting colorectal cancer progression [PMID:36905238], a process antagonized by exosomal miR-382-5p that downregulates GPR176 and disrupts the GPR176–GNAS interaction [PMID:40578589]. GPR176 is transcriptionally activated by E2F4 and confers ferroptosis resistance by suppressing mitophagy in esophageal cancer [PMID:42253509]. In the prefrontal cortex it is expressed in parvalbumin-positive interneurons where it constrains their firing output [PMID:41188983].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-9909396 Circadian clock, R-HSA-1643685 Disease
- **partners:** GNAS
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | High | GPR176 is an SCN-enriched orphan GPCR that represses cAMP signalling in an agonist-independent (constitutively active) manner, and couples to the unique G-protein subclass Gz (not canonical Gi) to reduce cAMP production and set the pace of circadian behaviour. | PMID:26882873 | Nature Communications |
| 2016 | Medium | GPR176 acts independently of and in parallel to the Vipr2 GPCR pathway in the SCN, as established by genetic epistasis in knockout animals. | PMID:26882873 | Nature Communications |
| 2020 | High | GPR176 undergoes N-linked glycosylation at four conserved asparagine residues in its N-terminal region; mutation of these residues reduces protein expression and attenuates cAMP-repressive activity in cells, establishing N-glycosylation as a prerequisite for efficient expression of functional GPR176. | PMID:32157140 | Scientific Reports |
| 2020 | Medium | N-glycosylation of GPR176 is required for proper cell-surface expression; deficient N-glycosylation does not directly compromise the intrinsic agonist-independent cAMP-repressive activity but reduces it indirectly by lowering total protein levels. | PMID:32157140 | Scientific Reports |
| 2022 | Medium | Gpr176 knockout in mice leads to upregulation of Nmu and Nms mRNA in the SCN; triple knockout of Nmu/Nms/Gpr176 results in enhanced light-induced phase shifts and reduced Per1 and cFos induction by light, indicating a functional interaction among Nmu, Nms, and Gpr176 in modulating light-induced circadian phase shifts. | PMID:35908898 | Biological & Pharmaceutical Bulletin |
| 2023 | Medium | GPR176 physically interacts with G protein GNAS intracellularly via its transmembrane helix 3–intracellular loop 2 domain; this GPR176/GNAS complex activates the cAMP/PKA signalling pathway and inhibits mitophagy via the cAMP/PKA/BNIP3L axis to promote colorectal cancer progression. | PMID:36905238 | Advanced Science |
| 2024 | Medium | GPR176 is induced in activated hepatic stellate cells (HSCs) and plays a profibrotic role: siRNA-mediated knockdown reduces fibrogenic characteristics in primary mouse HSCs and precision-cut liver slices; Gpr176 knockout mice develop less severe fibrosis in CCl4 and bile duct ligation models. | PMID:38694958 | JHEP Reports |
| 2024 | Medium | GPR176 promotes fibroblast-to-myofibroblast transition in fibrosis: Gpr176 expression is increased in fibrotic lungs, kidneys, liver, and heart; siRNA knockdown of Gpr176 in rat renal fibroblasts reduces TGFβ1-induced expression of αSMA, fibronectin, and collagen, and attenuates Smad2 phosphorylation, without being itself regulated by TGFβ1. | PMID:39047914 | Biochimica et Biophysica Acta – Molecular Cell Research |
| 2024 | Low | A cell-based assay (GzESTY) detected the presence of endogenous ligands for GPR176 in brain extracts, providing functional evidence that endogenous activating ligands for GPR176 exist in brain tissue. | PMID:bio_10.1101_2024.07.26.605282 | bioRxiv (preprint) |
| 2025 | Medium | Exosomal miR-382-5p downregulates GPR176 expression and disrupts its interaction with GNAS in the liver, thereby reducing CXCR1/CXCR2 levels and suppressing angiogenesis and vascular permeability in colorectal cancer liver metastasis models. | PMID:40578589 | Cellular Signalling |
| 2025 | Medium | Gpr176 is expressed predominantly in parvalbumin-positive (PV+) interneurons of the prefrontal cortex; knockdown of Gpr176 increases firing output of PV+ interneurons by altering membrane potential changes during the repolarizing phase of action potentials, without affecting synaptic activity. | PMID:41188983 | Molecular Brain |
| 2026 | Medium | E2F4 directly binds the GPR176 promoter and transcriptionally activates GPR176 expression; elevated GPR176 suppresses mitophagy and confers resistance to ferroptosis in esophageal cancer cells, and GPR176 overexpression abrogates the enhanced mitophagy and ferroptosis induced by E2F4 depletion. | PMID:42253509 | Human Mutation |

## Citations

- PMID:26882873
- PMID:32157140
- PMID:35908898
- PMID:36905238
- PMID:38694958
- PMID:39047914
- PMID:40578589
- PMID:41188983
- PMID:42253509
- PMID:bio_10.1101_2024.07.26.605282
