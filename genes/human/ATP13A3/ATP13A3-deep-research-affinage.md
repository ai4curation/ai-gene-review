---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP13A3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9H7F0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP13A3 (human)

## Current model (mechanistic narrative)

ATP13A3 is a P5B-type P-type ATPase that functions as a major component of the mammalian polyamine transport system, mediating cellular uptake of putrescine, spermidine, and spermine [PMID:33310703, PMID:35260637]. Genetic ablation in CHO-MG cells causes putrescine uptake deficiency, and complementation with wild-type ATP13A3 rescues transport while knockdown reduces it, establishing it as a bona fide polyamine importer [PMID:33310703]. Its first membrane-associated domain is required for transport activity, and its subcellular distribution shifts in response to polyamine stimuli and polyamine-targeted therapies [PMID:35260637]. ATP13A3 localizes to recycling endosomes and exhibits stronger, faster polyamine uptake than the related isoform ATP13A2, with a preference for putrescine and spermidine conjugates that distinguishes it from ATP13A2's selectivity for spermidine and spermine analogs [PMID:36830711, PMID:38626311]. Through control of cellular polyamine content, ATP13A3 supports endothelial cell proliferation, survival, and monolayer integrity; PAH-associated missense variants impair polyamine transport and disrupt endothelial function, and heterozygous Atp13a3 frameshift mice spontaneously develop pulmonary arterial hypertension with right ventricular remodeling and pulmonary vessel muscularization, directly linking ATP13A3 loss-of-function to pulmonary arterial hypertension [PMID:38626311]. ATP13A3 also drives both basal and DFMO-induced polyamine uptake in neuroblastoma cells and is the molecular target of the polyamine transport inhibitor AMXT 1501 [PMID:39981745].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity
- **localization:** GO:0005768 endosome, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-1430728 Metabolism
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | Low | ATP13A3 (originally cloned as AFURS1) encodes a P-type ATPase family protein with a conserved phosphorylation site (DKTGTLT), is upregulated in senescent human parenchymal kidney cells, and maps to chromosomal region 3q26.32 with 18 exons. | PMID:11867234 | Gene |
| 2020 | High | ATP13A3, a P5B-type ATPase, is a major component of the mammalian polyamine transport system: mutations in ATP13A3 in CHO-MG cells cause putrescine uptake deficiency and MGBG resistance, and complementation with wild-type ATP13A3 rescues putrescine transport, while knockdown in WT cells reduces putrescine uptake. | PMID:33310703 | The Journal of biological chemistry |
| 2022 | High | ATP13A3 functions as a spermidine and spermine transporter in human pancreatic cancer cells; the first membrane-associated domain is critical for its transport function, and its subcellular localization changes in response to polyamine stimuli and polyamine-targeted therapies. | PMID:35260637 | Scientific reports |
| 2023 | Medium | ATP13A3 enables faster and stronger cellular polyamine uptake than ATP13A2; ATP13A3 mainly stimulates uptake of putrescine and spermidine conjugates, whereas ATP13A2 promotes uptake of spermidine and spermine analogs, indicating isoform-specific substrate selectivity with distinct structure-activity relationships. | PMID:36830711 | Biomolecules |
| 2024 | High | ATP13A3 localizes to recycling endosomes in human vascular endothelial cells; its loss reduces basal polyamine content and alters polyamine metabolism enzyme expression; overexpression increases polyamine uptake; loss-of-function causes reduced EC proliferation, increased apoptosis, and increased monolayer permeability. Five PAH-associated missense variants (L675V, M850I, V855M, R858H, L956P) all show impaired polyamine transport and dysregulated EC function. Heterozygous Atp13a3 frameshift mice spontaneously develop PAH with increased pulmonary pressures, right ventricular remodeling, and pulmonary vessel muscularization. | PMID:38626311 | Cardiovascular research |
| 2025 | Medium | ATP13A3 mediates both basal and DFMO-induced polyamine uptake in neuroblastoma cells; its knockdown reduces polyamine uptake and cell growth and potentiates DFMO inhibition, while overexpression increases polyamine uptake that is blocked by the polyamine transport inhibitor AMXT 1501, identifying ATP13A3 as a key molecular target of AMXT 1501. | PMID:39981745 | Molecular oncology |
| 2024 | Low | In MC3T3-E1 pre-osteoblasts, mechanical tensile strain reduces ATP13A3 expression via upregulation of miR-3070-3p, which directly targets the Atp13a3 gene (validated by dual-luciferase assay); downregulation of Atp13a3 promotes osteogenic differentiation-related gene and protein expression, likely mediated through the TNF signaling pathway. | PMID:39004219 | Advances in medical sciences |
| 2023 | Low | Chronic thallium (Tl) exposure increases aberrant N6-methyladenosine (m6A) modification of ATP13A3 mRNA via the METTL3/METTL14/ALKBH5 axis, which promotes colorectal tumorigenesis. | PMID:36745568 | Environmental science & technology |

## Citations

- PMID:11867234
- PMID:33310703
- PMID:35260637
- PMID:36745568
- PMID:36830711
- PMID:38626311
- PMID:39004219
- PMID:39981745
