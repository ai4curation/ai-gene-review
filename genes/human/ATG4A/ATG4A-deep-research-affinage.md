---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATG4A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WYN0
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 13
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATG4A (human)

## Current model (mechanistic narrative)

ATG4A is a cysteine protease of the ATG4 family that deconjugates LC3/GABARAP proteins from phosphatidylethanolamine on autophagosomal membranes, a delipidation activity governed by a C-terminal LC3-interacting region (LIR) that regulates its access to LC3/GABARAP substrates [PMID:32732290]. Within the mammalian ATG4 system it is functionally asymmetric: in reconstituted assays and ATG4-quadruple-knockout cells ATG4A alone is insufficient to sustain macroautophagy and fails to remove GABARAP from membranes, causing GABARAP to accumulate on non-autophagosomal membranes [PMID:32732290], and in vivo ATG4A sustains only minimal ATG8 priming, leaving ATG4A-only animals profoundly autophagy-deficient [PMID:bio_10.1101_2025.01.25.634746]. Loss of ATG4A together with ATG4B in pancreatic cancer cells produces cell-cycle defects and aberrant centrosomal accumulation of pro-LC3B, and ATG4A is compensatorily upregulated when ATG4B is deleted [PMID:37701987]. ATG4A has a cell-type-restricted essential role in erythroid maturation, where it is required for mitochondrial clearance, enucleation and terminal differentiation [PMID:35443024], and it contributes to antiviral autophagy, since rare monoallelic ATG4A variants abrogate HSV2-induced autophagy and reconstitution of wild-type protein restores control of viral replication [PMID:33310865]. ATG4A is targeted by pathogens and regulators: coxsackievirus B3 protease 2A cleaves ATG4A before Gly374 to inactivate its autophagy function [PMID:36146840], and its abundance is controlled transcriptionally by FOXO3 [PMID:40335577], post-transcriptionally by miR-24-3p and miR-144-3p [PMID:25426560, PMID:28636635, PMID:25652854], and through METTL3-mediated m6A destabilization of its mRNA [PMID:39572532]. Beyond its canonical protease role, ATG4A drives gastric cancer migration, invasion and EMT through activation of Notch signaling in an autophagy-independent manner [PMID:27276686].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-168256 Immune System
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2020 | High | ATG4A is a cysteine protease that deconjugates (delipidates) LC3/GABARAP proteins from phosphatidylethanolamine on autophagosomes; a C-terminal LC3-interacting region (LIR) on ATG4A regulates its access to LC3/GABARAP substrates. In fully reconstituted in vitro systems, ATG4A was found insufficient to support macroautophagy and unable to remove GABARAP proteins from membranes, causing GABARAP accumulation on non-autophagosomal membranes. This was demonstrated in ATG4-quadruple-knockout cells. | PMID:32732290 | The Journal of biological chemistry |
| 2022 | High | Coxsackievirus B3 (CVB3) protease 2A cleaves ATG4A before glycine 374, generating a 43-kDa truncated fragment. This cleavage abolishes ATG4A's autophagy function. ATG4A was identified as a novel pro-viral factor, and its cleavage by viral protease 2A disrupts host autophagy. | PMID:36146840 | Viruses |
| 2022 | High | ATG4A is selectively upregulated in maturing human erythroid cells. Depletion of ATG4A in primary human hematopoietic stem and progenitor cells impairs erythroid (but not myeloid) differentiation, reduces red cell production, delays terminal differentiation, impairs enucleation, and blocks mitochondrial clearance, leading to reticulocytes retaining mitochondria and autophagic vesicles. | PMID:35443024 | Blood advances |
| 2020 | High | Rare monoallelic variants in ATG4A abrogate HSV2-induced autophagy in patient primary fibroblasts, leading to enhanced viral replication and cell death. Reconstitution of wild-type ATG4A by lentiviral delivery or mRNA electroporation restored virus-induced autophagy and control of HSV2 replication. HSV2 antigen was captured in autophagosomes of infected cells, and ATG4A disruption enhanced viral replication. | PMID:33310865 | Science immunology |
| 2016 | Medium | ATG4A promotes gastric cancer cell migration, invasion, metastasis, stem-like properties, and the epithelial-mesenchymal transition (EMT) phenotype through activation of Notch signaling, in an autophagy-independent manner. Inhibition of Notch signaling with DAPT attenuated the effects of ATG4A on gastric cancer cells. | PMID:27276686 | Oncotarget |
| 2023 | High | Loss of ATG4B and ATG4A together in PDAC cells causes two-stage cell cycle defects: delays in G1-S phase transition and mitosis. ATG4B KO increased ATG4A levels (compensatory upregulation). ATG4B/ATG4A double KO caused pro-LC3B to accumulate aberrantly at the centrosome with concomitant increases in centrosomal proteins PCM1 and CEP131, rescued by exogenous ATG4B. | PMID:37701987 | Journal of cell science |
| 2025 | Medium | In ATG4A-only mice (ATG4B/C/D triple knockout), ATG4A sustains only minimal ATG8 priming in vivo, demonstrating functional asymmetry within the mammalian ATG4–ATG8 system. These mice exhibit profound but incomplete whole-body autophagy deficiency, premature aging, increased DNA damage, systemic senescence, metabolic dysfunction, and dramatically shortened lifespan, establishing ATG4A as having limited capacity to substitute for other ATG4 paralogues. | PMID:bio_10.1101_2025.01.25.634746 | bioRxiv |
| 2025 | Medium | FOXO3 transcription factor directly regulates ATG4A expression as a target gene. Sinularin increases ATG4A expression through a FOXO3-dependent transcriptional mechanism, and this FOXO3-ATG4A axis promotes autophagosome formation in prostate cancer cells. | PMID:40335577 | Scientific reports |
| 2024 | Medium | METTL3-mediated m6A modification reduces ATG4A mRNA stability, leading to decreased ATG4A expression and impaired autophagy in nucleus pulposus cells. KMT2A promotes METTL3 expression via H3K4me3 modification, creating a KMT2A/METTL3/ATG4A axis that regulates autophagic flux. | PMID:39572532 | Bone research |
| 2020 | Low | ATG4A overexpression in lens epithelial cells promotes autophagy by activating the AMPK pathway and inhibiting the Akt pathway, and also upregulates proliferation while downregulating apoptosis. | PMID:32626969 | Molecular medicine reports |
| 2026 | Medium | SAM-binding viral proteins (coronavirus nsp14 and ASFV NP868R) stabilize ATG4A mRNA via their SAM-binding motif, increasing ATG4A expression and redirecting autophagic flux from LC3B-mediated virophagy to GABARAP-dependent mitophagy, thereby suppressing innate immune MAVS-interferon signaling and enhancing viral replication. | PMID:41432349 | Autophagy |
| 2015 | Medium | miR-24-3p directly targets the ATG4A 3'UTR to suppress ATG4A protein expression; downregulation of miR-24-3p in VP16-DDP-resistant SCLC cells leads to elevated ATG4A levels and enhanced autophagy, contributing to chemoresistance. | PMID:25426560 | Oncotarget |
| 2017 | Medium | miR-144-3p directly targets the 3'UTR of ATG4A to suppress its expression, inhibiting autophagosome formation and antimicrobial responses in macrophages during BCG infection. Inhibiting miR-144-3p increases ATG4A levels and accelerates autophagy. | PMID:28636635, PMID:25652854 | PloS one |

## Citations

- PMID:25426560
- PMID:25652854
- PMID:27276686
- PMID:28636635
- PMID:32626969
- PMID:32732290
- PMID:33310865
- PMID:35443024
- PMID:36146840
- PMID:37701987
- PMID:39572532
- PMID:40335577
- PMID:41432349
- PMID:bio_10.1101_2025.01.25.634746
