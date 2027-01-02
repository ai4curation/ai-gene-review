---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAIAP3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O94812
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 6
citation_count: 6
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BAIAP3 (human)

## Current model (mechanistic narrative)

BAIAP3 is a brain-enriched, secretory-cell-specific Munc13-4 paralog that governs Ca2+-regulated membrane trafficking required for dense-core vesicle (DCV) homeostasis and neuropeptide/monoamine secretion [PMID:28626000]. Rather than acting as a classical exocytic priming factor, it localizes to endosomes and drives retrograde trafficking from endosomes back to the trans-Golgi network, displaying Ca2+-stimulated TGN recruitment and Ca2+-stimulated interactions with TGN SNAREs; loss of BAIAP3 leaves DCVs fusion-incompetent and diverts secretory cargo to lysosomal degradation [PMID:28626000]. Through this trafficking role it sustains DCV-dependent serotonin exocytosis at central synapses, and its downregulation in prefrontal cortex neurons reduces synaptic 5-HT [PMID:35028340], while germline deletion in mice elevates seizure propensity, anxiety, and basal network activity, linking BAIAP3 to GABAergic control of neuronal excitability [PMID:23698091]. Originally identified as a C2-domain binding partner of the brain-specific receptor BAI1 [PMID:9790924], BAIAP3 is also a direct transcriptional target of the EWS-WT1 -KTS oncogenic fusion, where its enforced expression promotes anchorage-independent tumor growth [PMID:12498718]. Biallelic loss-of-function variants in BAIAP3 cause retinitis pigmentosa, and depleted cells show elongated cilia and reduced GLI1 output, implicating BAIAP3 in ciliogenesis and Sonic hedgehog signaling [PMID:40943168].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity
- **localization:** GO:0005768 endosome, GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-162582 Signal Transduction
- **partners:** BAI1, TGN46
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | BAIAP3 (BAP3) protein was identified as a direct binding partner of BAI1 (brain-specific angiogenesis inhibitor 1) via yeast two-hybrid screening. Deletion-mutant analysis showed the interaction between BAI1 and BAP3 is not mediated by the C2 domains of BAP3. The protein contains C2 domains with homology to Munc13 and synaptotagmin, and is expressed predominantly in brain. | PMID:9790924 | Biochemical and biophysical research communications |
| 2002 | Medium | BAIAP3 is a direct transcriptional target of the EWS-WT1 oncogenic fusion protein (specifically its -KTS isoform), which binds the BAIAP3 promoter in vivo. Ectopic expression of BAIAP3 in tumor cells dramatically enhances growth in low serum and colony formation in soft agar, implicating regulated exocytosis in cancer cell proliferation. BAIAP3 protein co-localizes with a secreted growth factor within cytoplasmic organelles. | PMID:12498718 | Cancer cell |
| 2013 | Medium | Deletion of Baiap3 in mice leads to enhanced seizure propensity and increased anxiety (more pronounced in females). Male Baiap3 knockout mice develop tolerance to diazepam more quickly than controls. Cultured Baiap3 KO hypothalamus slices show increased basal network activity and altered response to diazepam withdrawal, placing BAIAP3 as a regulator of neuronal excitability and GABAergic signaling in the amygdala, hypothalamus, and periaqueductal gray. | PMID:23698091 | Molecular medicine (Cambridge, Mass.) |
| 2017 | High | BAIAP3 is a secretory cell-specific Munc13-4 paralog that controls dense-core vesicle (DCV) maturation indirectly. BAIAP3 knockdown causes accumulation of fusion-incompetent DCVs in BON neuroendocrine cells and lysosomal degradation (crinophagy) of insulin-containing DCVs in INS-1 β cells. BAIAP3 localizes to endosomes and is required for TGN46 recycling back to the trans-Golgi network. BAIAP3 exhibits Ca2+-stimulated interactions with TGN SNAREs and undergoes Ca2+-stimulated TGN recruitment. Thus BAIAP3 functions in retrograde trafficking to maintain DCV protein homeostasis, unlike other Munc13 priming factors. | PMID:28626000 | The Journal of cell biology |
| 2021 | Medium | BAIAP3 downregulation in prefrontal cortex neurons reduces dense-core vesicle (DCV) trafficking and serotonin (5-HT) exocytosis, causing defective post-synaptic neurotransmission. In vitro and in vivo BAIAP3 knockdown models show reduced 5-HT levels at the synapse. Eucalyptol restores Baiap3 expression by reducing inhibitory miRNAs (miR-329 and miR-362), and elevates synaptic 5-HT levels. | PMID:35028340 | Neurobiology of stress |
| 2025 | Medium | Biallelic loss-of-function missense variants in BAIAP3 are associated with retinitis pigmentosa. Patient-derived and BAIAP3-depleted fibroblasts show elongated cilia compared to controls. BAIAP3-depleted cells show significant reduction of GLI1 mRNA both at baseline and after Smoothened agonist (SAG) treatment, indicating that BAIAP3 is required for normal Sonic hedgehog (SHH) signaling and ciliogenesis. | PMID:40943168 | International journal of molecular sciences |

## Citations

- PMID:12498718
- PMID:23698091
- PMID:28626000
- PMID:35028340
- PMID:40943168
- PMID:9790924
