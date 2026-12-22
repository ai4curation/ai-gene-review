---
title: "CRYOET: Gene Ontology curation from cryo-electron tomography"
description: "Connects cryo-ET papers and tomograms to gene reviews and GO modules."
maturity: IN_PROGRESS
tags: [BIOLOGY_DOMAIN]
index_group: CROSS_CUTTING
species: [worm, DROME, human]
autolink_gene_symbols: false
---

# CRYOET

## Scope

CRYOET collects Gene Ontology (GO) curation prompted by cryo-electron tomography papers. Gene reviews and modules live in ai-gene-review. The BDNx bot curates structural findings in cryoetmech. When a finding identifies a protein, the two projects link it by UniProtKB accession, with WormBase or another model organism database identifier as a secondary key. [cryoetmech](https://github.com/lambda-ber/cryoetmech)

## Seed study — centrosomes in *C. elegans* embryos

Tollervey et al. used GFP-tagged SPD-5 (UniProtKB:P91349, WormBase:WBGene00004955) to locate the pericentriolar material (PCM). The tomograms showed an outer star and partial B-tubules on mother centrioles. Most PCM microtubules had 11 protofilaments, while centriolar A-tubules had 13. The molecular identities of the outer star and individual PCM meshwork segments remain open. *Developmental Cell* (2025). [PMID:39721584](https://pubmed.ncbi.nlm.nih.gov/39721584/) · [DOI:10.1016/j.devcel.2024.12.002](https://doi.org/10.1016/j.devcel.2024.12.002)

| Module | Worm gene reviews | Fly gene reviews | Human gene reviews |
|---|---|---|---|
| [Pericentriolar material assembly](../modules/pericentriolar_material_assembly.html) ([PR #9219](https://github.com/ai4curation/ai-gene-review/pull/9219)) | worm/pcmd-1, worm/plk-1, worm/spd-2, worm/spd-5, worm/tbg-1 | DROME/cnn, DROME/polo, DROME/spd-2 | human/CDK5RAP2, human/CEP57, human/CEP192, human/PCNT |
| [Centriole organization](../modules/centriole_organization.html) ([PR #9217](https://github.com/ai4curation/ai-gene-review/pull/9217)) | worm/zyg-1, worm/sas-5, worm/sas-6, worm/sas-4 | DROME/SAK, DROME/ana2, DROME/Sas-6, DROME/Sas-4 | human/PLK4, human/CEP152, human/STIL, human/SASS6, human/CPAP, human/CEP120 |

**Structural findings and data**

- Mother-centriole outer star and partial B-tubules (Fig. 2). [cryoetmech:celegans-mother-centriole-outer-star](https://github.com/lambda-ber/cryoetmech/blob/main/data/findings/c_elegans_incomplete_b_tubules_and_the_outer_star_distinguish_mother_centrioles.yaml)
- Protofilament counts in PCM and centriolar microtubules (Fig. 3). [cryoetmech:celegans-centrosome-protofilament-number](https://github.com/lambda-ber/cryoetmech/blob/main/data/findings/c_elegans_pcm_microtubules_have_11_protofilaments_centriole_microtubules_13.yaml)
- The 12 centrosome tomograms and their annotations. [CZ CryoET Data Portal dataset 10477](https://cryoetdataportal.czscience.com/datasets/10477) · [EMPIAR-12049](https://www.ebi.ac.uk/empiar/EMPIAR-12049/)

## Paper queue

Each entry lists a candidate study and its UniProtKB accessions for GO review.

- **queued** — Dutka et al. (2023), gas vesicles in *Dolichospermum flos-aquae*. GvpA (P10397) and GvpC (P09413). [PMID:37040766](https://pubmed.ncbi.nlm.nih.gov/37040766/)
- **queued** — Swulius and Jensen (2012), tagged MreB filaments in *E. coli* (P0A9X4). Evidence about tags, likely no GO annotation. [PMID:22904287](https://pubmed.ncbi.nlm.nih.gov/22904287/)
- **queued** — Swulius et al. (2011), tagged MreB filament bundles in *V. cholerae* (H9L4S9). Evidence about tags, likely no GO annotation. [PMID:21419100](https://pubmed.ncbi.nlm.nih.gov/21419100/)
- **queued** — Sun et al. (2025), clathrin-mediated endocytosis in HEK293 cells. Dynamin-1 (Q05193), HIP1R (O75146), and clathrin light chain A (P09496). [PMID:39833141](https://pubmed.ncbi.nlm.nih.gov/39833141/)
- **queued** — Ehses et al. (2026), mitochondrial chaperonin complexes in HeLa cells. HSP60 (P10809) and HSP10 (P61604). [PMID:41779846](https://pubmed.ncbi.nlm.nih.gov/41779846/)
- **queued** — Dobro et al. (2013), ESCRT-III tubes assembled from human CHMP1B (Q7LBR1). [PMID:23761076](https://pubmed.ncbi.nlm.nih.gov/23761076/)
- **queued** — Cornejo et al. (2016), magnetosomes in *Magnetospirillum magneticum*. MmsF (Q2W8R4) and MamK (Q2W8Q6). [PMID:26884433](https://pubmed.ncbi.nlm.nih.gov/26884433/)
- **queued** — Chen et al. (2023), axonemal microtubule inner proteins in mouse sperm. Tektin-5 (G5E8A8), SPACA9 (Q7TPM5), and tektin-like protein 1 (Q9D4K7). [PMID:37865089](https://pubmed.ncbi.nlm.nih.gov/37865089/)
- **queued** — Yao et al. (2017), FtsZ-like septal filaments in *Proteus mirabilis* (B4F106). [PMID:28438890](https://pubmed.ncbi.nlm.nih.gov/28438890/)
- **queued** — Dietrich et al. (2022), hydrogen-dependent carbon dioxide reductase (HDCR) filaments in *Thermoanaerobacter kivui*. HydA2 (A0A097ATH7) and FdhF (A0A097ATK5). [PMID:35859174](https://pubmed.ncbi.nlm.nih.gov/35859174/)
