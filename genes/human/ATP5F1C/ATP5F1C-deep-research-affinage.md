---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5F1C
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P36542
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 11
citation_count: 11
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5F1C (human)

## Current model (mechanistic narrative)

ATP5F1C encodes the γ-subunit of the mitochondrial F1Fo-ATP synthase (Complex V), where it is required for efficient mitochondrial ATP production and consequently for cell proliferation and energy-dependent functions such as stimulated T-cell metabolism [PMID:22342379, PMID:39814280]. Within the assembled complex it associates with the catalytic α-subunit (ATP5A), and its incorporation and activity are enhanced by the accessory micropeptide ASAP, which promotes ATP synthase construction and respiratory output [PMID:34591791]. Enzymatic output is modulated by site-specific lysine acetylation: acetylation of K55 lowers ATP synthase activity and ATP synthesis—a modification driven by ionizing radiation and reversed by the deacetylases Sirt4 and Sirt5 [PMID:36160705]. ATP5F1C resides in the inner mitochondrial membrane subcompartment in the correct orientation in living cells [PMID:bio_10.1101_2025.10.27.684728]. Functionally, the subunit is the molecular target of the drug bedaquiline, which engages ATP5F1C to suppress mitochondrial ATP production, impairing metastatic capacity in breast cancer and sensitizing myeloma cells to proteasome inhibition [PMID:33986463, PMID:42021688]. As a nuclear-encoded subunit, ATP5F1C must co-evolve with mitochondrially-encoded ATP synthase partners, and mismatched cytonuclear allele combinations contribute to functional incompatibility and reproductive isolation across species [PMID:22362081, PMID:40076713].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005198 structural molecule activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** ATP5A, ASAP, SIRT4, SIRT5, PPP1CC2
- **complexes:** F1Fo-ATP synthase (Complex V)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | High | ATP5F1C (γ-subunit of mitochondrial ATP synthase) is directly targeted by the FDA-approved drug bedaquiline, which downregulates ATP5F1C expression, reduces mitochondrial ATP production, and prevents spontaneous metastasis in vivo. Knockdown of ATP5F1C expression significantly reduced ATP production, anchorage-independent growth, and cell migration in MDA-MB-231 cells. | PMID:33986463 | Cell death and differentiation |
| 2022 | High | Acetylation of Atp5f1c at lysine 55 (K55-Ac) decreases ATP synthase enzymatic activity and ATP synthesis, and induces cardiomyocyte senescence. Ionizing radiation causes hyperacetylation of Atp5f1c K55, and the deacetylases Sirt4 and Sirt5 regulate this modification. Point mutation of K55 established causality between this acetylation site and metabolic dysfunction. | PMID:36160705 | Oxidative medicine and cellular longevity |
| 2021 | High | The micropeptide ASAP interacts with ATP synthase subunits α (ATP5A) and γ (ATP5C/ATP5F1C), enhancing ATP synthase construction, increasing ATP synthase activity and mitochondrial oxygen consumption rate, thereby promoting colorectal cancer cell proliferation. Loss of ASAP suppressed xenograft growth with attenuated ATP synthase activity. | PMID:34591791 | The Journal of clinical investigation |
| 2025 | Medium | BRET-based biosensors confirmed that ATP5F1C localizes to the inner mitochondrial membrane subcompartment in intact living cells, with correct orientation detectable at nanometer resolution in real time. | PMID:bio_10.1101_2025.10.27.684728 | bioRxiv |
| 2012 | Medium | ATP5F1C (atp5c1) in Atlantic eels underwent positive selection in parallel with the mitochondrially-encoded mt-atp6 gene, consistent with a cytonuclear incompatibility in ATP synthase function contributing to reproductive isolation between European and American eels. Nuclear-encoded ATP synthase subunit interactors, including atp5c1, were significantly overrepresented among diagnostic diverged genes. | PMID:22362081 | Molecular biology and evolution |
| 2012 | Low | ATP5C1 was identified as an interacting protein of PPP1CC2 (a testis-specific PP1 phosphatase isoform) by tandem affinity purification from mouse embryonic stem cells; this interaction was detected by mass spectrometry pulldown. | PMID:23140390 | Biochemistry |
| 2011 | Medium | siRNA knockdown of ATP5C1 in Jurkat T cells caused a significant decrease in ATP production following T cell stimulation, and in HeLa cells caused a significant decrease in cell proliferation, establishing that ATP5C1 is required for normal ATP production in T cells and cell proliferation in HeLa cells. | PMID:22342379 | The Journal of surgical research |
| 2026 | Medium | Bedaquiline specifically targets the ATP5F1C subunit of mitochondrial ATP synthase in multiple myeloma cells, and combination with carfilzomib triggered extensive apoptosis and exacerbated proteotoxic and proteasome-associated stress. Mechanistic studies confirmed BDQ's specific binding to ATP5F1C. | PMID:42021688 | Haematologica |
| 2025 | Medium | Atp5f1c is downregulated in CD4+ T cells in LPS- and 6-OHDA-induced Parkinson's disease mouse models; overexpression or reinfusion of Atp5f1c rescued dopamine neuronal loss and restored ATP production in vivo and in vitro, establishing Atp5f1c as functionally required for CD4+ T cell mitochondrial ATP production and neuroprotection in PD models. | PMID:39814280 | International journal of biological macromolecules |
| 2025 | Low | In Oreochromis niloticus × O. aureus hybrid tilapia, ATP5C1 showed significantly lower-than-expected frequency of interspecific mtDNA-nDNA allele combinations, indicating negative selection and cytonuclear incompatibility, consistent with ATP5F1C being a nuclear-encoded subunit that must co-evolve with mitochondrially-encoded ATP synthase partners for functional complex assembly. | PMID:40076713 | International journal of molecular sciences |
| 2025 | Low | Atp5f1cK_89 was identified as a critical deacetylation site linked to mitochondrial ATP synthase activity in macrophages treated with luteolin-gadolinium complex, as revealed by quantitative acetylome profiling and pathway mapping. | PMID:40435707 | Biochemical and biophysical research communications |

## Citations

- PMID:22342379
- PMID:22362081
- PMID:23140390
- PMID:33986463
- PMID:34591791
- PMID:36160705
- PMID:39814280
- PMID:40076713
- PMID:40435707
- PMID:42021688
- PMID:bio_10.1101_2025.10.27.684728
