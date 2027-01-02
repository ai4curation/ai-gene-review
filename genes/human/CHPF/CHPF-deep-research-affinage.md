---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CHPF
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q8IZ52
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for CHPF (human)

## Current model (mechanistic narrative)

CHPF is a chondroitin sulfate glycosyltransferase that drives biosynthesis of chondroitin sulfate chains by assembling into heterodimeric polymerizing complexes [PMID:bio_10.1101_2025.03.21.644485, PMID:33390789]. Cryo-EM and in vitro reconstitution of the CHSY3-CHPF complex established that CHPF pairs with the bifunctional active subunits CHSY1 or CHSY3 (forming CHSY1-CHPF, CHSY1-CHPF2, CHSY3-CHPF, and CHSY3-CHPF2), where CHPF chiefly stabilizes the enzymatically active CHSY partner and chain elongation proceeds by a non-processive, disruptive mechanism [PMID:bio_10.1101_2025.03.21.644485]; CRISPR knockout of CHPF (ChSy-2) confirms its requirement for cellular chondroitin sulfate output, reducing placental-type CS-A [PMID:33390789]. In cancer, CHPF-mediated CS modification of cell-surface and matrix proteoglycans reshapes signaling: it adds CS chains to syndecan-4 to promote G-CSF accumulation, myeloid-derived suppressor cell expansion, and breast tumor progression [PMID:33791155], and modifies the matrix proteoglycan decorin to alter its surface distribution and tune TGF-β signaling in hepatocellular carcinoma [PMID:33809195]. Across additional tumor types CHPF is recurrently linked to proliferative and survival signaling through MAPK and AKT pathways and to ubiquitination-dependent control of cell-cycle and signaling effectors [PMID:30826152, PMID:37492722]. CHPF physically interacts with MAD1L1 in glioma and is transcriptionally driven by HNF4A [PMID:37851364], and is post-transcriptionally repressed by extracellular-vesicle–delivered miR-150-3p in endothelial cells [PMID:37156185].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** CHSY1, CHSY3, MAD1L1
- **complexes:** CHSY1-CHPF / CHSY3-CHPF chondroitin sulfate polymerase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2025 | High | CHPF forms four heterodimeric complexes with CHSY1 or CHSY3 (CHSY1-CHPF, CHSY1-CHPF2, CHSY3-CHPF, CHSY3-CHPF2) that are responsible for chondroitin sulfate chain polymerization in humans. Cryo-EM structure of CHSY3-CHPF complex reveals that CHSY1 and CHSY3 are the enzymatically active subunits with bifunctional glycosyltransferase activity, while CHPF primarily plays a stabilizing role. Chain polymerization follows a non-processive, disruptive mechanism. | PMID:bio_10.1101_2025.03.21.644485 | bioRxiv |
| 2021 | Medium | CHPF modifies syndecan-4 (SDC4) with chondroitin sulfate chains in breast cancer cells, promoting CS formation on SDC4. This modification is associated with increased G-CSF levels, expanded myeloid-derived suppressor cells in the tumor microenvironment, and enhanced tumor growth and metastasis. | PMID:33791155 | American journal of cancer research |
| 2021 | Medium | CHPF modifies the extracellular matrix proteoglycan decorin (DCN) with chondroitin sulfate chains in hepatocellular carcinoma cells, affecting DCN distribution on the cell surface. CHPF-modified DCN acts as a TGF-β regulator, and CHPF expression suppresses HCC cell growth, migration, and invasion through modulation of TGF-β signaling. | PMID:33809195 | Cancers |
| 2021 | Medium | CHPF promotes gastric cancer development through regulation of E2F1, specifically by affecting UBE2T-mediated E2F1 ubiquitination. E2F1 knockdown decreased CHPF-induced promotion of gastric cancer. | PMID:34564711 | Cell death & disease |
| 2022 | Low | CHPF promotes osteosarcoma cell proliferation and migration by inhibiting SKP2 ubiquitination and activating the AKT signaling pathway. | PMID:37492722 | Genes & diseases |
| 2019 | Low | CHPF promotes lung adenocarcinoma proliferation and inhibits apoptosis through regulation of the MAPK signaling pathway. | PMID:30826152 | Pathology, research and practice |
| 2023 | Medium | CHPF physically interacts with MAD1L1 (Mitotic arrest deficient 1-like 1) in glioma cells, as demonstrated by immunoprecipitation, co-immunoprecipitation, GST pulldown, and LC-MS/MS. Additionally, the transcription factor HNF4A binds to the CHPF promoter region, indicating HNF4A transcriptionally regulates CHPF expression. | PMID:37851364 | Aging |
| 2024 | Low | CHPF promotes colorectal cancer progression through regulation of SMAD9 via ASB2-mediated ubiquitination. CHPF mediates ASB2 activity, which in turn ubiquitinates SMAD9; SMAD9 knockdown abrogated CHPF overexpression-induced CRC promotion. | PMID:38591191 | Histology and histopathology |
| 2024 | Low | CHPF promotes NLRP3 inflammasome activation in colorectal cancer by inducing the MAPK signaling pathway (evidenced by enhanced Phos-ERK1/2, Phos-MEK1, Phos-MEK2, and NLRP3 levels). The transcription factor NFIC acts as upstream regulator of CHPF, binding to promote its expression. | PMID:38267731 | Functional & integrative genomics |
| 2023 | Medium | miR-150-3p, carried by extracellular vesicles from hypoxic trophoblasts, directly targets and inhibits CHPF expression in endothelial cells. CHPF inhibition by miR-150-3p suppresses endothelial cell proliferation, migration, and angiogenesis. | PMID:37156185 | Placenta |
| 2021 | Medium | Knockout of ChSy-2 (CHPF/CSS2/CHSY2) in JEG3 choriocarcinoma cells using CRISPR/Cas9 led to significant reduction of placental-like chondroitin sulfate A (pl-CSA), which inhibited cell proliferation, migration, invasion, colony formation in vitro, and suppressed tumorigenesis and metastasis in xenograft models in vivo. | PMID:33390789 | International journal of medical sciences |
| 2020 | Low | CHPF knockdown in melanoma cells inhibits proliferation and promotes apoptosis; RNA-sequencing and Ingenuity Pathway Analysis identified CDK1 as a downstream target of CHPF in melanoma. CDK1 knockdown inhibited melanoma development and alleviated CHPF overexpression-induced promotion of malignancy. | PMID:32612115 | Cell death & disease |

## Citations

- PMID:30826152
- PMID:32612115
- PMID:33390789
- PMID:33791155
- PMID:33809195
- PMID:34564711
- PMID:37156185
- PMID:37492722
- PMID:37851364
- PMID:38267731
- PMID:38591191
- PMID:bio_10.1101_2025.03.21.644485
