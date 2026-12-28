---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP6AP2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75787
self_evaluation_pairwise: win
faith_pct: 80.0
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP6AP2 (human)

## Current model (mechanistic narrative)

ATP6AP2, also known as the (pro)renin receptor ((P)RR), is a multifunctional membrane protein that couples local renin-angiotensin signalling to vacuolar H⁺-ATPase (V-ATPase) function and developmental/metabolic control [PMID:23844810, PMID:20409904]. As an essential V-ATPase accessory protein, it is required for endosomal/lysosomal acidification and lysosomal biogenesis, and its loss compromises autophagy flux [PMID:bio_10.1101_2025.08.26.671788]; this V-ATPase function is also necessary for Wnt3a-driven induction of Tcf/Lef-responsive genes, while full-length (P)RR overexpression represses Wnt signalling through Dvl independently of β-catenin status [PMID:23022225]. Distinct from these roles, (P)RR also acts as an adaptor that drives a separate transcriptional programme through the transcription factor PLZF, and knockdown studies resolve the non-overlapping gene sets controlled by its V-ATPase versus PLZF-adaptor functions [PMID:23469216]. Binding of prorenin or renin non-proteolytically activates prorenin and triggers angiotensin-II-independent intracellular signalling, with receptor overexpression alone sufficient to cause end-organ renal damage [PMID:20409904]. Tissue-specific genetic studies establish physiological roles in energy homeostasis and development: adipose-specific deletion reduces fat mass and improves insulin sensitivity [PMID:27689008], (P)RR is required for trophoblast proliferation, migration, invasion and placental labyrinth development [PMID:37588662], and tubular overexpression produces V-ATPase-dependent hypertension and urinary alkalinization [PMID:35008728].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005764 lysosome, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-382551 Transport of small molecules, R-HSA-9612973 Autophagy
- **partners:** RENIN, DVL, PLZF, ATP6AP1, SEC61
- **complexes:** V-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2012 | Medium | Full-length (P)RR acts as a repressor of Wnt signalling in a system pre-activated by Wnt3a or constitutively active β-catenin; these repressive effects are mediated by Dvl but are independent of β-catenin mutation status. Furthermore, the V-ATPase complex (but not PLZF translocation or renin enzymatic activity) is necessary for induction of Tcf/Lef-responsive genes by Wnt3a. | PMID:23022225 | Biochemical pharmacology |
| 2013 | Medium | siRNA knockdown of (P)RR identified distinct transcriptional signatures downstream of its V-ATPase function versus its PLZF-adaptor function; microarray and ChIP-chip analyses revealed overlapping and non-overlapping genetic programmes controlled by each molecular function of (P)RR, with novel target genes validated by real-time PCR. | PMID:23469216 | PloS one |
| 2016 | High | Adipose tissue-specific knockout of ATP6AP2/(P)RR (using AP2-Cre) in mice results in lower body weight, reduced fat mass, smaller adipocytes, increased locomotor activity, increased basal metabolic rate (males), improved insulin sensitivity (lower plasma insulin and C-peptide), and elevated circulating adiponectin, establishing a direct role of (P)RR in adipose tissue energy homeostasis and insulin sensitivity. | PMID:27689008 | Molecular metabolism |
| 2021 | Medium | Tubular-specific overexpression of (P)RR in transgenic mice causes hypertension and alkalized urine with lower osmolality and Na+ excretion; bafilomycin (V-ATPase antagonist) acidified the urine of these mice, indicating that (P)RR functions as a component of V-ATPase in renal tubules. Cross-breeding with alternative intracellular renin transgenic mice caused lethal renal tubular damage, suggesting intracellular renin is a ligand for tubular (P)RR. | PMID:35008728 | International journal of molecular sciences |
| 2023 | High | siRNA knockdown of ATP6AP2/(P)RR in the HTR-8/SVneo first-trimester trophoblast cell line impairs trophoblast proliferation, migration, and invasion in vitro; lentiviral shRNA knockdown of (P)RR in mouse blastocyst trophectoderm reduces placental labyrinth trophoblast number and total surface area, increases maternal blood space, and reduces the fetal-placental weight ratio in vivo, establishing a direct functional requirement for (P)RR in placental development. | PMID:37588662 | Frontiers in cell and developmental biology |
| 2008 | Medium | Binding of prorenin or renin to (P)RR non-proteolytically activates prorenin and stimulates receptor-mediated intracellular signalling independent of angiotensin II; transgenic rats overexpressing (P)RR develop renal glomerulopathy without elevation of blood glucose or blood pressure, indicating that (P)RR overexpression alone is sufficient for end-organ damage. A peptidic (P)RR blocker (handle-region peptide) prevents diabetic nephropathy and attenuates hypertensive cardiomyopathy/nephropathy. | PMID:20409904 | Journal of the American Society of Hypertension : JASH |
| 2014 | Low | (P)RR acts as an essential accessory protein of vacuolar H+-ATPase (V-ATPase) and also as an adaptor protein of Wnt signalling, in addition to its role as a receptor that non-proteolytically activates prorenin to catalyse angiotensinogen-to-angiotensin I conversion. | PMID:23844810 | Current pharmaceutical design |
| 2024 | Medium | (P)RR overexpression activates the (P)RR/ERK/PPARγ signalling axis and downstream proteins related to fatty acid synthesis and transport in liver, promoting lipid accumulation; the handle-region peptide (HRP) blocker reverses activation of these proteins and reduces intracellular lipid accumulation in renin-stimulated HepG2 cells and in spontaneously hypertensive rats. | PMID:40650317 | International journal of molecular sciences |
| 2024 | Low | In vascular plaques, ELABELA-21 treatment reduces PRR (ATP6AP2) protein expression and decreases plasma soluble (P)RR levels, while the APJ inhibitor ML221 further elevates ATP6AP2 mRNA in THP-1 cells, placing (P)RR downstream of APJ-mediated signalling in macrophage inflammation and atherosclerotic plaque biology. | PMID:bio_10.1101_2024.11.07.24316940 | bioRxiv (preprint) |
| 2025 | Medium | Mycolactone-mediated Sec61 inhibition causes loss of ATP6AP1 and ATP6AP2 (both Sec61-dependent co-translational substrates), which are required for Vacuolar-ATPase assembly; loss of these proteins leads to reduced lysosomal biogenesis and acidification, compromising autophagy flux and the ability of phagocytes to combat M. ulcerans infection. | PMID:bio_10.1101_2025.08.26.671788 | bioRxiv (preprint) |
| 2025 | Low | Single-nucleus RNA sequencing of mouse hypothalamic paraventricular nucleus (PVN) shows that Atp6ap2/(P)RR is predominantly expressed in neurons (not astrocytes); DOCA-salt hypertension increases neuronal Atp6ap2 expression, and high-fat diet upregulates Atp6ap2 in vasopressin neurons, indicating cell-type-specific regulation of (P)RR under cardiometabolic stress. | PMID:bio_10.1101_2025.08.14.669892 | bioRxiv (preprint) |
| 2024 | Low | (P)RR/(ATP6AP2) is required in cardiovascular tissues for canonical Wnt transduction: offspring of preeclamptic rats show elevated (P)RR expression together with upregulation of PLZF, β-catenin, DVL-1, and PKCα in heart, aorta, and kidney; handle-region peptide treatment abolishes these increases and reverses hypertension, placing (P)RR upstream of canonical Wnt pathway components in cardiovascular regulation. | PMID:38629095 | Iranian journal of basic medical sciences |

## Citations

- PMID:20409904
- PMID:23022225
- PMID:23469216
- PMID:23844810
- PMID:27689008
- PMID:35008728
- PMID:37588662
- PMID:38629095
- PMID:40650317
- PMID:bio_10.1101_2024.11.07.24316940
- PMID:bio_10.1101_2025.08.14.669892
- PMID:bio_10.1101_2025.08.26.671788
