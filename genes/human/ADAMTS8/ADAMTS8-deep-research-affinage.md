---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ADAMTS8
affinage_run_date: 2026-06-09T22:02:41
uniprot_accession: Q9UP79
self_evaluation_pairwise: 
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ADAMTS8 (human)

## Current model (mechanistic narrative)

ADAMTS8 is a secreted zinc-dependent metalloproteinase containing a pro-metalloprotease domain, a disintegrin-like domain, and thrombospondin type-1 repeats [PMID:10438512, PMID:10610729]. Defined biochemically, it cleaves osteopontin at multiple sites, with cleavage inhibited by TIMP-3 and, uniquely among ADAMTS members, by TIMP-2; it undergoes autolysis at six sites within its spacer domain and, unlike ADAMTS4/5, is not cleared by LRP1-mediated endocytosis and lacks significant activity against aggrecan, versican, and biglycan [PMID:34687701, PMID:38006215]. Functionally, ADAMTS8 is an anti-angiogenic factor that inhibits FGF-2- and VEGF-induced vascularization and selectively suppresses endothelial cell proliferation [PMID:10438512], and it acts as a tumor suppressor by antagonizing EGFR signaling with reduced MEK and ERK phosphorylation, disrupting actin stress fibers, and inducing apoptosis [PMID:24184540]. In the cardiovascular system, ADAMTS8 operates as a paracrine driver of disease: it promotes pulmonary artery smooth muscle proliferation via AMPK downregulation and induces mitochondrial fragmentation through suppression of DRP-1 Ser637 phosphorylation and the pro-fusion genes Mfn1/Mfn2, while tissue-specific knockout attenuates pulmonary hypertension and right-ventricular failure [PMID:31556812]; in the heart it mediates cardiomyocyte-to-fibroblast signaling to drive cardiac fibrosis via EGFR/PI3K-Akt/MAPK/YAP activation [PMID:35224040]. Its expression is repressed by SP1 promoter binding and by DNMT3A-mediated promoter methylation—the latter relieving EGFR-MEK-ERK suppression in breast cancer—and induced by IL-6 through STAT-3, ELK-1, and c-Jun [PMID:39969607, PMID:41506596, PMID:40323963].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** GO:0005576 extracellular region, GO:0031012 extracellular matrix
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-1643685 Disease, R-HSA-162582 Signal Transduction
- **partners:** TIMP3, TIMP2, SPP1, DNMT3A, SP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | METH-2 (ADAMTS8) is a secreted protein with metalloprotease, disintegrin-like, and thrombospondin type-1 repeat domains that inhibits FGF-2-induced corneal vascularization and VEGF-induced angiogenesis in the chorioallantoic membrane assay, and selectively inhibits endothelial cell proliferation but not fibroblast or smooth muscle cell growth. | PMID:10438512 | The Journal of biological chemistry |
| 1999 | High | ADAMTS8 (ADAM-TS8) encodes a zinc metalloendopeptidase with a pre-pro-metalloprotease domain, disintegrin-like domain, and two thrombospondin-like modules, mapped to mouse chromosome 9 (~11 cM) and human chromosome 11q25. | PMID:10610729 | Genomics |
| 2004 | Medium | ADAMTS-8 cleaves aggrecan at the aggrecanase-susceptible Glu373-Ala374 peptide bond, demonstrating aggrecanase activity. | PMID:15296936 | Matrix biology : journal of the International Society for Matrix Biology |
| 2013 | Medium | ADAMTS8 functions as a tumor suppressor by inhibiting EGFR signaling with decreased levels of phosphorylated MEK and ERK, disrupting actin stress fiber organization, and inhibiting tumor cell motility and clonogenicity through inducing apoptosis; its silencing in carcinomas is mediated by CpG promoter methylation. | PMID:24184540 | Molecular cancer research : MCR |
| 2014 | Medium | Adamts8 is specifically expressed in a subset of cortical parvalbumin fast-spiking interneurons (PV-MP cluster) that are enwrapped by the perineuronal net (PNN), suggesting its role in reshaping the PNN in the brain. | PMID:25510509 | Molecular psychiatry |
| 2018 | Medium | ADAMTS8 suppresses hepatocellular carcinoma cell proliferation and migration and induces apoptosis; this is associated with decreased ERK phosphorylation, without significant changes in STAT3 or AKT phosphorylation. | PMID:30464505 | OncoTargets and therapy |
| 2019 | High | ADAMTS8 promotes pulmonary artery smooth muscle cell (PASMC) proliferation by downregulating AMPK, and its deletion in vascular smooth muscle cells (ADAMTSΔSM22 mice) attenuates hypoxia-induced pulmonary hypertension; ADAMTS8 also induces mitochondrial fragmentation by suppressing DRP-1 phosphorylation at Ser637 and downregulating pro-fusion genes Mfn1/Mfn2. Additionally, recombinant ADAMTS8 induces endothelial dysfunction and matrix metalloproteinase activation in an autocrine/paracrine manner. Cardiomyocyte-specific ADAMTS8 knockout (ADAMTS8ΔαMHC) ameliorates RV failure and promotes RV angiogenesis. | PMID:31556812 | Circulation research |
| 2019 | Medium | ADAMTS8 overexpression in normal fibroblasts induces myofibroblast markers, contributing to a pro-fibrotic phenotype in linear morphoea; the LM fibroblast phenotype (altered migration, proliferation, collagen processing) is driven by an altered secretome including upregulated ADAMTS8. | PMID:30367460 | The British journal of dermatology |
| 2020 | Medium | ADAMTS8 overexpression in colorectal cancer cells inhibits proliferation, induces apoptosis, suppresses invasion/migration, and causes G2/M cell cycle arrest; mechanistically it decreases BCL-XL, phospho-GSK3β, β-catenin, and c-Myc, and increases cleaved caspase-9, Bax, and PARP. | PMID:32033751 | Biochemical and biophysical research communications |
| 2021 | High | ADAMTS8 undergoes autolysis at six sites within its spacer domain; it is not regulated by LRP1-mediated endocytosis (in contrast to ADAMTS4/5); it lacks significant proteolytic activity against aggrecan, versican, and biglycan; instead, it cleaves osteopontin at multiple sites identified by LC-MS/MS; osteopontin cleavage is inhibited by TIMP-3 and, uniquely among ADAMTS family members, also by TIMP-2. | PMID:34687701 | The Journal of biological chemistry |
| 2022 | Medium | ADAMTS8 promotes cardiac fibrosis by acting as a paracrine mediator between cardiomyocytes and fibroblasts; it damages mitochondrial function in cardiac fibroblasts and activates PI3K-Akt, MAPK pathways, and YAP expression, with EGFR upstream of this pathway. | PMID:35224040 | Frontiers in cardiovascular medicine |
| 2022 | Medium | ADAMTS8 overexpression in lung cancer cells suppresses VEGFA mRNA and protein expression, inhibits HUVEC tube formation and migration induced by tumor conditioned medium, and reduces tumor growth and CD31/VEGFA in xenografts. | PMID:35149432 | Biochemical and biophysical research communications |
| 2024 | Medium | Recombinant ADAMTS8 can be expressed in HEK293T cells and purified for in vitro proteolytic activity assays; osteopontin (OPN) is validated as a substrate for recombinant ADAMTS8. | PMID:38006215 | Methods in molecular biology (Clifton, N.J.) |
| 2025 | Medium | IL-6 increases ADAMTS-8 promoter activity, mRNA, and protein expression in SW480 colorectal cancer cells via p38/MAPK, NF-κB, PI3K, and SAPK/JNK pathways; transcription factors STAT-3, ELK-1, and c-Jun functionally bind to the ADAMTS-8 promoter as shown by ChIP-qPCR and EMSA. | PMID:39969607 | Molecular biology reports |
| 2025 | Medium | DNMT3A directly binds ADAMTS8 (Co-IP), mediates methylation of the ADAMTS8 promoter, suppresses ADAMTS8 expression, and consequently activates the EGFR-MEK-ERK signaling pathway to promote breast cancer cell proliferation, migration, and invasion. | PMID:40323963 | PloS one |
| 2026 | Medium | SP1 directly binds the ADAMTS-8 promoter region (-56/+17) and transcriptionally represses ADAMTS-8 expression in colorectal cancer and osteosarcoma cells; SP1 overexpression suppresses ADAMTS-8 and promotes cell proliferation and migration, an effect reversible by Mithramycin A. | PMID:41506596 | Biochimica et biophysica acta. Gene regulatory mechanisms |

## Citations

- PMID:10438512
- PMID:10610729
- PMID:15296936
- PMID:24184540
- PMID:25510509
- PMID:30367460
- PMID:30464505
- PMID:31556812
- PMID:32033751
- PMID:34687701
- PMID:35149432
- PMID:35224040
- PMID:38006215
- PMID:39969607
- PMID:40323963
- PMID:41506596
