---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PHACTR4
affinage_run_date: 2026-06-10T06:43:35
uniprot_accession: Q8IZ21
self_evaluation_pairwise: win
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PHACTR4 (human)

## Current model (mechanistic narrative)

PHACTR4 is a PP1-binding scaffold that couples protein phosphatase 1 to specific substrates to coordinate cell-cycle control with actin cytoskeletal dynamics [PMID:17609112, PMID:23203801]. It binds PP1 directly and is required for PP1 activity; loss of this interaction causes Rb hyperphosphorylation, derepression of E2F targets, and aberrant proliferation, placing PHACTR4 upstream of a PP1–Rb–E2F1 axis that restrains cell-cycle progression during neurulation [PMID:17609112] and tumor cell growth [PMID:23319639]. Through its RPEL domain, PHACTR4 senses monomeric actin levels and competitively partitions between actin and PP1, directing PP1 to dephosphorylate and activate cofilin when actin monomers are scarce, thereby forming an actin-regulated feedback loop that maintains the actin monomer pool [PMID:23203801]. This scaffolding activity governs directional cell migration: PHACTR4 negatively regulates integrin–RHO/ROCK signaling and localizes with integrin and cofilin at protrusions to drive chain migration of enteric neural crest cells [PMID:22215812], is recruited to the macrophage leading edge via active Arp2/3 to control lamellipodial architecture and phagocytosis through a PP1–ezrin axis [PMID:40462895], and links Wnt/PCP receptor components to effector actomyosin during convergent extension [PMID:bio_10.1101_2025.01.15.633117]. In the hippocampus, PHACTR4 acts through PP1–GSK3β and LIMK/cofilin signaling to modulate oxidative stress, neuroinflammation, and synaptic plasticity in chronic-stress depression models [PMID:38838879, PMID:40967008]. De novo missense variants in the RPEL3 domain are associated with overlapping congenital anomalies in humans [PMID:40012205].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity, GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005856 cytoskeleton, GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-1640170 Cell Cycle, R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System
- **partners:** PPP1CA, CFL1, ACTB, ARPC2, EZR, GSK3B, VANGL2, ROR2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2007 | High | Phactr4 binds PP1 and is required for PP1 activity; a missense mutation specifically disrupts PP1 binding, leading to abnormally phosphorylated (inactive) PP1, Rb hyperphosphorylation, derepression of E2F targets, and abnormal cell-cycle progression. Genetic epistasis (loss of E2f1 rescues exencephaly, coloboma, and abnormal proliferation) places Phactr4 upstream of PP1–Rb–E2F1 in cell-cycle control during neurulation. | PMID:17609112 | Developmental cell |
| 2012 | High | Phactr4 negatively regulates integrin signaling through the RHO/ROCK pathway and coordinates PP1 with cofilin activity to control cytoskeletal dynamics and directional chain migration of enteric neural crest cells (ENCCs). Phactr4 colocalizes with integrin and cofilin at cell protrusions; ROCK or integrin inhibition rescues lamellipodia and in vivo migration defects in Phactr4 mutants. | PMID:22215812 | Genes & development |
| 2012 | High | The RPEL domain of Phactr4 mediates competitive binding between monomeric actin and PP1: when actin monomer levels are low, Phactr4 directs PP1 to dephosphorylate (activate) cofilin, which then severs actin filaments to restore the actin monomer pool, forming an actin-regulated feedback loop. Unlike MRTF-A, the RPEL domain does not control Phactr4 subcellular localization. | PMID:23203801 | Journal of cell science |
| 2013 | Medium | Phactr4 restrains cell proliferation and transformation through an Rb-dependent pathway: Phactr4 depletion maintains Rb phosphorylation upon growth factor withdrawal, and Phactr4 complementation in cancer cell lines with reduced expression decreases proliferation, soft agar colony formation, and tumor formation. | PMID:23319639 | Proceedings of the National Academy of Sciences of the United States of America |
| 2016 | Medium | PHACTR4 overexpression attenuates both constitutive and IL-6-induced phosphorylation of STAT3 and suppresses expression of STAT3 downstream target genes in hepatocellular carcinoma cells, inhibiting proliferation, colony formation, migration, invasion, and causing cell-cycle arrest. | PMID:27608898 | European review for medical and pharmacological sciences |
| 2024 | Medium | In a chronic-stress depression model, elevated Phactr4 in hippocampal CA1 suppresses the p-LIMK/p-cofilin signaling pathway (disrupting synaptic structure) and activates the NF-κB/NLRP3 neuroinflammatory pathway; Phactr4 knockdown in CA1 alleviates depression-like behaviors, reduces neuroinflammation, and improves synaptic plasticity. | PMID:38838879 | International journal of biological macromolecules |
| 2025 | Medium | Phactr4 is recruited to the leading edge of macrophages via interaction with active Arp2/3 complex; Phactr4 loss disrupts lamellipodial architecture, causes ezrin hyperphosphorylation, and impairs iC3b-mediated phagocytosis. Ezrin inhibition reverses the membrane protrusion defects caused by Phactr4 knockdown, placing Phactr4 in a PP1–ezrin axis controlling cytoskeletal remodeling. | PMID:40462895 | bioRxiv |
| 2025 | Medium | Phactr4 interacts with PP1 and synergistically reduces GSK3β phosphorylation (increasing GSK3β activity), enhancing oxidative stress and susceptibility to chronic stress. Phactr4 knockdown in hippocampal dentate gyrus suppresses GSK3β activation and alleviates oxidative stress and depression-like behaviors; physical exercise downregulates Phactr4 to achieve similar effects. | PMID:40967008 | Redox biology |
| 2025 | Medium | Proximity-dependent biotinylation (BioID) captured Phactr4 in the intracellular interactome of Wnt/PCP core components (ROR1, ROR2, VANGL2, DVL3, PRICKLE1); Phactr4 loss-of-function in zebrafish disrupts convergent extension, lateral organ cell orientation, and melanoma cell migration, and mechanistically Phactr4 connects the receptor complex to effector actomyosin. | PMID:bio_10.1101_2025.01.15.633117 | bioRxiv |
| 2025 | Low | De novo missense variants in the RPEL3 domain of PHACTR4 are associated with overlapping congenital anomalies in humans, consistent with the domain's role in actin/PP1 binding and embryonic development; the variants are proposed to disrupt RPEL3-mediated interactions. | PMID:40012205 | HGG advances |

## Citations

- PMID:17609112
- PMID:22215812
- PMID:23203801
- PMID:23319639
- PMID:27608898
- PMID:38838879
- PMID:40012205
- PMID:40462895
- PMID:40967008
- PMID:bio_10.1101_2025.01.15.633117
