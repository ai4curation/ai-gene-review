---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SEMA6D
affinage_run_date: 2026-06-10T07:46:30
uniprot_accession: Q8NFY4
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for SEMA6D (human)

## Current model (mechanistic narrative)

SEMA6D is a transmembrane class 6 semaphorin that functions bidirectionally as both a ligand for forward signaling and a receptor for reverse signaling, governing cell migration, proliferation, and immune responses across cardiac, vascular, neural, skeletal, and tumor contexts [PMID:14977921, PMID:15543137]. Its principal receptor is Plexin-A1, with which it forms region-specific co-receptor complexes — pairing with VEGFR2 to promote migration or with Off-track to inhibit it — explaining how SEMA6D drives opposing biological outcomes in adjacent tissues [PMID:14977921]; binding selectivity for Plexin-A1 over other class A plexins is dictated by shape complementarity at Van der Waals hotspot residues [PMID:36156831]. In reverse signaling, Plexin-A1 ligation recruits and activates Abl kinase at the SEMA6D cytoplasmic tail, phosphorylating Enabled and promoting myocardial cell migration [PMID:15543137]. During cardiac development, SEMA6D acts downstream of BMP signaling through a PLXNA1-FARP1-Rho axis to drive atrioventricular cushion mesenchyme formation [PMID:28172500] and sustains a proliferative, immature cardiomyocyte state via MYCN [PMID:31042497]. Beyond the heart, SEMA6D mediates endothelial repulsive signals limiting pericyte recruitment [PMID:28453731], engages Plexin-A4 to suppress tumor-specific CD8+ T cell infiltration and activation such that its loss restores PD-1 blockade responsiveness [PMID:38329122], engages microglial TREM2 to induce microglial activation and amyloid-beta phagocytosis [PMID:40737431], and protects chondrocyte ECM homeostasis by suppressing the AGT/AGTR1a/IL-1beta axis [PMID:40184436].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity, GO:0098631 cell adhesion mediator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-168256 Immune System
- **partners:** PLXNA1, PLXNA4, KDR, ABL1, FARP1, TREM2, ENAH
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Sema6D binds Plexin-A1 as its major receptor, and Plexin-A1 forms region-specific receptor complexes: with VEGFR2 in the conotruncal segment (promoting cell migration) or with Off-track in the ventricular segment (inhibiting cell migration). These distinct complexes are responsible for the opposing biological activities of Sema6D in adjacent cardiac regions. | PMID:14977921 | Genes & development |
| 2004 | High | Sema6D functions as both a ligand and a receptor (reverse signaling) for Plexin-A1. Upon Plexin-A1 ligation, Abl kinase is recruited to the cytoplasmic tail of Sema6D and activated, leading to phosphorylation of Enabled (Ena) and its dissociation from Sema6D, thereby promoting myocardial cell migration into trabeculae. | PMID:15543137 | Nature cell biology |
| 2013 | Medium | In murine retina, loss of Sema6D (in Sema6C−/−; Sema6D−/− double null mice) does not produce defects in lamina-specific neurite stratification of retinal neuron subtypes, indicating Sema6D is not a major PlexA receptor ligand for retinal circuit laminar organization. | PMID:23646199 | PloS one |
| 2016 | High | Sema6D is a transcriptional target downstream of BMP signaling in atrioventricular cushion mesenchymal cells; SEMA6D activates Rho GTPase through a PLXNA1-FARP1 signaling axis to promote cushion mesenchymal cell formation. | PMID:28172500 | Cardiovascular research |
| 2017 | Medium | SEMA6D functions downstream of shear stress-regulated miR-27b in endothelial cells; silencing of SEMA6D rescues the reduced pericyte adhesion caused by miR-27 inhibition, and inhibition of SEMA6D increases barrier function of endothelial-pericyte co-cultures, indicating SEMA6D mediates repulsive signals that limit pericyte recruitment. | PMID:28453731 | Cardiovascular research |
| 2019 | Medium | SEMA6D is required in embryonic cardiomyocytes to maintain a proliferative and less mature state; loss of Sema6D reduces expression of MYCN and its downstream cell cycle regulators, resulting in hypoplastic myocardial walls and accelerated sarcomeric protein maturation in neonatal hearts. | PMID:31042497 | Developmental biology |
| 2022 | High | Crystal structure of the Sema6D–Plexin-A1 complex reveals that Sema6D has higher binding affinity for Plexin-A1 than for other class A plexins, and that binding selectivity is determined primarily by shape complementarity (Van der Waals interactions) at hotspot residues rather than by a unique pattern of polar interactions. | PMID:36156831 | Protein science |
| 2022 | Medium | SEMA6D promotes anabolism and reduces catabolism of chondrocytes by inhibiting activation of the p38 MAPK signaling pathway; miR-7 directly targets and negatively regulates SEMA6D expression. | PMID:35757507 | Oxidative medicine and cellular longevity |
| 2024 | High | Sema6D forward signaling through its receptor Plexin-A4 impairs infiltration and activation/proliferation of tumor-specific CD8+ T cells; Sema6D expressed by non-hematopoietic cells is responsible for this immunosuppressive effect, and Sema6d knockout restores response to PD-1-blocking treatment in murine oral tumors. | PMID:38329122 | JCI insight |
| 2025 | High | Neuronal SEMA6D engages TREM2 on microglia to induce microglial activation and Aβ plaque phagocytosis; this cross-talk is TREM2-dependent, as shown using TREM2 knockout iPSC-derived microglia, and SEMA6D colocalizes with Aβ plaques and TREM2-activated microglia near plaques in human AD brain. | PMID:40737431 | Science translational medicine |
| 2025 | Medium | SEMA6D overexpression in chondrocytes suppresses the AGT/AGTR1a/IL-1β axis of the tissue renin-angiotensin system, thereby reducing ECM degradation markers (MMP13, COL10A1, Runx2) and increasing anabolic markers (Aggrecan, COL2A1), with cartilage-protective effects confirmed in an AAV5-mediated SEMA6D overexpression OA rat model. | PMID:40184436 | FASEB journal |

## Citations

- PMID:14977921
- PMID:15543137
- PMID:23646199
- PMID:28172500
- PMID:28453731
- PMID:31042497
- PMID:35757507
- PMID:36156831
- PMID:38329122
- PMID:40184436
- PMID:40737431
