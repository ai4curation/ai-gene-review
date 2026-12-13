---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/DAND5
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q8N907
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

# Affinage mechanistic annotation for DAND5 (human)

## Current model (mechanistic narrative)

DAND5 (COCO/DANTE/GREM3) is a secreted DAN-domain protein that functions as a direct antagonist of Nodal/TGFβ and BMP signaling, controlling embryonic left-right axis specification and cardiac development [PMID:28738792, PMID:36699016]. Natural loss-of-function variants in the DAN domain (p.R152H, a frameshift c.197del) abolish its ability to repress a Nodal-dependent reporter and cause heterotaxy, establishing DAND5 as a functional Nodal inhibitor [PMID:28738792, PMID:36316122]. At the left-right organizer, asymmetric clearing of Dand5 de-represses Nodal on the left: the proximal 200 nt of the Dand5 3'-UTR is necessary and sufficient for left-sided mRNA decay, conferring responsiveness to Ca2+, the Pkd2 channel, and the RNA-binding protein Bicc1, which recognizes a conserved GACGUGAC motif and recruits the Cnot3/Ccr4-Not deadenylase to degrade the transcript [PMID:34210974, PMID:34531379]; m6A methylation of this motif disrupts Bicc1 binding, providing a switch on Bicc1 recruitment [PMID:40634109]. Beyond mRNA control, Dand5 protein is enriched on the right and immobilized via heparan sulfate proteoglycans to spatially restrict Nodal/Gdf1 signaling [PMID:bio_10.1101_2025.08.13.670121]. Beyond axis specification, DAND5 restrains cardiomyocyte proliferation and is required for electrophysiological maturation and EMT during valve development [PMID:33928078, PMID:36831187, PMID:37194232], and it inhibits endothelial sprouting and angiogenesis by suppressing TGFβ/BMP signaling and altering endothelial energy metabolism [PMID:33587337].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity
- **localization:** GO:0005576 extracellular region, GO:0031012 extracellular matrix
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-8953854 Metabolism of RNA
- **partners:** BICC1, CNOT3, PKD2, NODAL, GDF1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | Low | DAND5 (CKTSF1B3/DANTE/GREM3) encodes a secreted protein with an N-terminal signal peptide and a DAN domain containing nine cysteine residues, placing it in the CKTSF1B/DAN family of BMP antagonists; bioinformatics identified it as most closely related to CER1 among family members. | PMID:15254711 | Oncology reports |
| 2017 | Medium | The DAND5 p.R152H missense variant in the DAN domain significantly reduces the ability of DAND5 to inhibit Nodal signaling, as measured by a Nodal-dependent luciferase reporter assay, establishing DAND5 as a functional antagonist of Nodal signaling. | PMID:28738792 | BMC medical genetics |
| 2021 | High | The first 200 nucleotides of the Dand5 3'-UTR are necessary and sufficient for left-sided mRNA decay at the mouse node; this region mediates responsiveness to Ca2+, the cation channel Pkd2, and the RNA-binding protein Bicc1. Bicc1 preferentially binds GACR/YGAC sequences, explaining specific recognition of the conserved GACGUGAC motif in the proximal Dand5 3'-UTR. The Cnot3 subunit of the Ccr4-Not deadenylase complex interacts with Bicc1 and is required for Dand5 mRNA decay on the left side of the node. | PMID:34210974 | Nature communications |
| 2021 | High | Post-transcriptional repression of dand5 mRNA by the RNA-binding protein Bicc1 via the dand5 3'-UTR is a conserved symmetry-breaking mechanism in Xenopus, zebrafish and mouse. Bicc1 exerts two distinct temporal functions on dand5: mRNA stability regulation before flow and translational inhibition after flow. Bicc1-mediated translational repression of a dand5 3'-UTR reporter is responsive to Pkd2, linking the flow-induced Ca2+ signal through Pkd2 to Bicc1-mediated dand5 inhibition. Bicc1 cooperates with Dicer1 to repress dand5. | PMID:34531379 | Nature communications |
| 2021 | Medium | COCO/DAND5 inhibits sprouting, migration and proliferation of cultured endothelial cells, and intravitreal injection inhibits retinal vascularization and choroidal neovascularization in mouse models. Mechanistically, COCO inhibits TGFβ and BMP signaling pathways and alters energy metabolism and redox balance in endothelial cells. | PMID:33587337 | EMBO molecular medicine |
| 2021 | Medium | DAND5 (encoded by dand5) acts as a Nodal inhibitor whose asymmetric expression/decay at the left-right organizer controls symmetry breaking; dand5-/- mutant zebrafish embryos lose asymmetric cell exit of tailbud Non-KV Sox17:GFP+ cells into presomitic mesoderm, linking Dand5 function to somite specification and myogenic factor expression patterning. | PMID:36699016 | Frontiers in cell and developmental biology |
| 2021 | Medium | DAND5 inactivation in mouse embryonic stem cells doubles cardiac beating foci formation, increases proliferation of derived cardiomyocytes, upregulates early cardiac progenitor gene networks (including cell cycling and cardiac regenerative pathways), and reduces cardiomyocyte maturation gene expression, demonstrating that DAND5 normally restrains cardiomyocyte differentiation and proliferation. | PMID:33928078 | Frontiers in cell and developmental biology |
| 2022 | Medium | A DAND5 frameshift variant (c.197del, p.Leu66ArgfsTer22) is unable to inhibit Nodal signaling in an in vitro luciferase assay compared to wild-type DAND5, confirming that loss-of-function of DAND5 disrupts its role as a Nodal inhibitor and causes heterotaxy. | PMID:36316122 | Cold Spring Harbor molecular case studies |
| 2023 | Medium | DAND5 loss-of-function in hiPSC-derived cardiomyocytes increases CM proliferation, upregulates cardiac progenitor markers, prolongs field potential duration, increases spontaneous beating rate, and reduces conduction velocity in monolayers, establishing that DAND5 normally suppresses cardiomyocyte proliferation and is required for electrophysiological maturation. | PMID:36831187 | Cells |
| 2025 | Medium | DAND5 depletion in mouse embryoid bodies hinders epithelial-to-mesenchymal transition (EMT), reduces cell migration, increases focal adhesion concentration, and alters Notch and Wnt signaling gene expression. In vivo, DAND5 is expressed in the myocardium underlying future valve sites, and its depletion compromises correct valve structure, indicating a role for DAND5 in EMT and cardiac valve development. | PMID:37194232 | Current stem cell research & therapy |
| 2025 | Medium | N6-methyladenosine (m6A) modification within the conserved AGACGUGAC motif of the Dand5 3'-UTR disrupts binding to Bicc1 KH domains in vitro, providing a mechanism by which m6A methylation could regulate Bicc1 recruitment to Dand5 mRNA and thereby modulate left-right asymmetry signaling. | PMID:40634109 | RNA (New York, N.Y.) |
| 2020 | Medium | In amphioxus, asymmetric Hedgehog (Hh) signaling (lower on the left) controls initial asymmetric Dand5 expression transcriptionally: upregulation of Hh signaling on the left induces ectopic Dand5 on the left, and unilateral restoration of Hh in Hh mutants restores Dand5 expression on that side. Cilia motility drives asymmetric Hh protein transport, placing Dand5 downstream of the cilia-Hh axis in amphioxus L-R patterning. | PMID:31826864 | Development (Cambridge, England) |
| 2025 | Medium | In zebrafish, Dand5 protein is highly enriched in the right paraxial mesoderm where it is immobilized through interaction with heparan sulfate proteoglycans (HSPGs), asymmetrically suppressing Nodal/Gdf1 heterodimer signaling in the extracellular space to establish left-right asymmetry. | PMID:bio_10.1101_2025.08.13.670121 | bioRxiv |
| 2026 | Medium | In amphioxus, Dand5 L-R asymmetry is established transcriptionally (not post-transcriptionally as in vertebrates); its transcription is directly activated by Hedgehog signaling and repressed by Wnt signaling, independently of vertebrate-specific Brachyury, Notch and Wnt inputs. However, the Dand5 3'-UTR retains responsiveness to Bicc1-mediated RNA repression in amphioxus, suggesting this post-transcriptional regulatory layer predates its dominant use in vertebrates. | PMID:42154548 | Proceedings of the National Academy of Sciences of the United States of America |

## Citations

- PMID:15254711
- PMID:28738792
- PMID:31826864
- PMID:33587337
- PMID:33928078
- PMID:34210974
- PMID:34531379
- PMID:36316122
- PMID:36699016
- PMID:36831187
- PMID:37194232
- PMID:40634109
- PMID:42154548
- PMID:bio_10.1101_2025.08.13.670121
