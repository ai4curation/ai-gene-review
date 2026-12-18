---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATL2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8NHH9
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATL2 (human)

## Current model (mechanistic narrative)

ATL2 (atlastin-2) is a membrane-bound dynamin-like GTPase of the endoplasmic reticulum that drives homotypic fusion of ER tubules to build and maintain the three-way junctions of the polygonal ER network [PMID:18270207, PMID:30773365]. Its function is redundant with the paralogs ATL1 and ATL3 and is conserved across distant orthologs, since re-expression of any single atlastin or the yeast and plant orthologs Sey1p and RHD3 rescues the loss of three-way junctions caused by combined atlastin knockout [PMID:27669642]. This GTPase-dependent fusion activity is required broadly for ER-templated cellular processes: it shapes the dendritic ER that organizes RyR2 and IP3R1 channel distribution and supports normal IP3-evoked Ca2+ signaling [PMID:33812310], sustains lipid (phosphatidylcholine and cholesterol) synthesis and intracellular membrane homeostasis [PMID:bio_10.1101_2025.04.12.648519], and licenses the assembly of FIP200 autophagosome initiation sites on the ER surface [PMID:36198318]. ATL2 activity at three-way junctions is regulated by Lunapark, which ubiquitinates ATL2 at lysines 56, 57, 282, and 302; a ubiquitination-site mutant fails to restore three-way junctions, establishing Lunapark-dependent ubiquitination as a positive determinant of ATL2 network-shaping activity [PMID:35894092], while TMCC3 binds atlastins and acts as a further positive modulator at junctions [PMID:31696206]. ATL2 additionally mediates ER-mitochondria contact formation downstream of mutant presenilin-1 [PMID:34522215] and is co-opted by viruses: it maintains the reticular ER integrity needed for SV40 membrane penetration [PMID:37578227], and its membrane-tethering activity, separable from fusion, organizes the spatial distribution of flavivirus replication organelles [PMID:41394679]. In vivo, ATL2 loss is embryonic lethal with disrupted cerebellar development through disorganized Bergmann glia [PMID:bio_10.1101_2025.04.12.648519].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003924 GTPase activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-1852241 Organelle biogenesis and maintenance, R-HSA-9612973 Autophagy, R-HSA-1430728 Metabolism
- **partners:** LNP1, TMCC3, ATL3
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | Medium | ATL2 (atlastin-2) is a large, membrane-bound GTPase localized to the endoplasmic reticulum (ER) in non-neuronal tissues. Knockdown of ATL2 in HeLa cells by siRNA disrupts Golgi morphology, and expression of dominant-negative (GTPase-deficient) atlastin proteins causes prominent inhibition of ER reticularization, specifically blocking formation of three-way junctions in the ER tubular network. | PMID:18270207 | Human molecular genetics |
| 2016 | High | Triple CRISPR/Cas9 knockout of all three atlastins (Atl1/2/3) in NIH-3T3 cells causes marked disruption of ER morphology with prominent impairment of three-way ER tubule junction formation. This phenotype is rescued by re-expression of any single human atlastin (ATL1, ATL2, or ATL3), or distant orthologs from yeast (Sey1p) or Arabidopsis (RHD3), establishing ATL2 as functionally redundant with paralogs in ER network formation. Atlastins are also required for proper adipocyte-like differentiation of NIH-3T3 cells, and their loss alters BMP signaling and increases ER stress sensitivity. | PMID:27669642 | Experimental cell research |
| 2019 | Medium | ATL2 predominantly affects ER morphology by promoting ER tubule fusion (consistent with its GTPase activity), whereas ATL3 has a distinct role as an ER-phagy receptor. ATL2 depletion causes detectable alterations in ER morphology, distinguishing it functionally from ATL3 depletion which barely alters ER morphology. | PMID:30773365 | Current biology : CB |
| 2021 | Medium | ATL2 GTPase activity is required for normal IP3-induced dendritic Ca2+ signaling in hippocampal neurons. GTPase-deficient ATL2 mutants cause ER morphological alterations, delay the onset and increase the rising time of IP3-evoked Ca2+ signals, and cause RyR2 and IP3R1 channel aggregation and RyR2 redistribution in dendrites. | PMID:33812310 | Cell calcium |
| 2022 | High | Lunapark (Lnp) ubiquitinates ATL2 at lysines 56, 57, 282, and 302. Lnp localization to ER three-way junctions is required for ATL2 ubiquitination. Expression of an ATL2 ubiquitination-site mutant (K→R substitutions) fails to rescue the decrease in three-way junctions caused by ATL2 knockdown, indicating that Lnp-mediated ubiquitination of ATL2 is required for proper tubular ER network formation. | PMID:35894092 | Journal of biochemistry |
| 2019 | Medium | TMCC3 physically binds to atlastins (including ATL2) through its C-terminal transmembrane domains and localizes to ER three-way junctions. TMCC3 knockdown decreases three-way junctions and expands ER sheets; this phenotype is partially rescued by ATL2 overexpression, placing TMCC3 as a positive modulator of atlastin activity at three-way junctions. | PMID:31696206 | The Biochemical journal |
| 2021 | Medium | ATL2 expression is upregulated by the Alzheimer's disease-linked PS1 M146V mutation and contributes to elevated ER-mitochondria contacts (MAMs). Downregulation of ATL2 after PS1 mutant induction rescued the abnormally elevated ER-mitochondria interactions back to normal levels, identifying ATL2 as a mediator of ER-mitochondria contact sites downstream of mutant presenilin-1. | PMID:34522215 | Theranostics |
| 2021 | Medium | ATL2 and ATL3 are required for the association of multiple FIP200 autophagosome initiation complexes on the ER surface. Depletion of ATL2/3 impairs the assembly of FIP200 puncta into autophagosome formation sites, placing ATL2 in the pathway linking ER Ca2+ transients to autophagosome initiation. | PMID:36198318 | Cell |
| 2023 | Medium | ATL2 supports the reticular ER morphology required for the integrity of the ATL3-dependent membrane penetration complex during SV40 (polyomavirus) infection. Unlike ATL3, ATL2 does not reorganize to ER-foci (membrane penetration sites); instead it maintains the overall ER tubular network that is critical for the ATL3-containing complex. ATL2 knockdown impairs SV40 infection. | PMID:37578227 | Journal of virology |
| 2025 | Medium | ATL2 depletion reduces the spatial distribution of flavivirus (DENV, ZIKV) viral replication organelles (vROs) within infected cells, decreases virus production, and induces innate immune responses. A tethering-competent but fusion-defective ATL2 mutant is sufficient to rescue DENV and ZIKV replication in ATL2-knockout cells, demonstrating that ATL2's membrane-tethering activity (not its fusion activity) is required for vRO organization. | PMID:41394679 | bioRxiv |
| 2025 | Medium | ATL2 knockout mice are embryonic lethal with compromised cerebellar development. ATL2 is highly expressed in neuroglia and its loss disorganizes Bergmann glia positioning, interfering with granule cell migration. ATL2-null cells show reduced intracellular membrane area associated with decreased phosphatidylcholine and cholesterol synthesis, indicating ATL2's GTPase-mediated ER fusion activity is required for sustained lipid synthesis and membrane homeostasis. | PMID:bio_10.1101_2025.04.12.648519 | bioRxiv |
| 2021 | Low | A genetic epistasis analysis placing ATL2 within the network of ER-shaping proteins: NOMO1 depletion causes ER morphology collapse, and this was analyzed in the context of known ER-shaping proteins including Atlastin2 and Climp63, establishing ATL2 as part of the functional network maintaining ER structural integrity. | PMID:34224731 | The Journal of biological chemistry |
| 2019 | Low | miR-30b-5p overexpression in mouse mammary epithelial cells causes downregulation of ATL2 expression, leading to fragmented ER tubular network and increased lipid droplet size, suggesting ATL2 plays a role in lipid droplet formation and ER morphology maintenance in mammary epithelial cells. | PMID:30879769 | Biochemical and biophysical research communications |
| 2024 | Medium | In Drosophila, loss of the atlastin ortholog (atl) from muscle causes autophagy defects and accumulation of polyubiquitin protein aggregates. Increased neuronal excitability enhances this proteomic stress specifically when atl is absent from muscle (not neuron), demonstrating that atlastin in muscle is required for autophagy and protein quality control, and that neuronal activity modulates this requirement. | PMID:38166124 | PloS one |

## Citations

- PMID:18270207
- PMID:27669642
- PMID:30773365
- PMID:30879769
- PMID:31696206
- PMID:33812310
- PMID:34224731
- PMID:34522215
- PMID:35894092
- PMID:36198318
- PMID:37578227
- PMID:38166124
- PMID:41394679
- PMID:bio_10.1101_2025.04.12.648519
