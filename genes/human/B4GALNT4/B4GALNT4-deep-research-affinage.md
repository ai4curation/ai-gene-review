---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALNT4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q76KP1
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B4GALNT4 (human)

## Current model (mechanistic narrative)

B4GALNT4 is a Golgi-localized glycosyltransferase that synthesizes type-II LacdiNAc (LDN; GalNAcβ1-4GlcNAc) preferentially on the N- and O-glycans of extracellular and secreted glycoproteins [PMID:30898876, PMID:33403396]. Its catalytic activity requires a non-catalytic PA14 domain, whose deletion sharply reduces transferase activity toward N-glycans, O-GalNAc glycans, and intact glycoproteins, indicating the PA14 domain forms part of the functional catalytic region [PMID:38844136]. LDN deposition by B4GALNT4 is gated upstream by bisecting GlcNAc and in turn suppresses downstream terminal capping of the same glycan chains, antagonizing sialylation, fucosylation, and HNK-1 synthesis [PMID:38844136]. Beyond bulk glycan remodeling, B4GALNT4 directly binds and N-glycosylates specific client proteins to control their stability: it glycosylates SLC7A11 at N314 to block its degradation, promote membrane localization, and suppress ferroptosis in lung cancer cells [PMID:42172843], and glycosylates PDK1 at N531 to stabilize it and activate PI3K-AKT signaling in prostate cancer cells [PMID:41698153]. Consistent with these substrate-stabilizing roles, B4GALNT4 supports proliferation, invasion, migration, and adhesion across multiple cancer cell models [PMID:32253672].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-1643685 Disease
- **partners:** SLC7A11, PDK1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2024 | High | B4GALNT4 (and B4GALNT3) contains a non-catalytic PA14 domain that is essential for enzyme activity toward multiple substrates including N-glycans, O-GalNAc glycans, and glycoproteins; deletion of this domain dramatically decreases transferase activity, indicating the PA14 domain forms part of the catalytic region. | PMID:38844136 | The Journal of biological chemistry |
| 2024 | Medium | B4GALNT4-synthesized LacdiNAc (GalNAcβ1-4GlcNAc) on N-glycans is almost completely inhibited by prior bisecting GlcNAc formation, and the presence of LDN negatively impacts downstream terminal modifications including sialylation, fucosylation, and HNK-1 synthesis, demonstrating that LDN suppresses N-glycan capping in a manner distinct from LacNAc. | PMID:38844136 | The Journal of biological chemistry |
| 2019 | Medium | B4GALNT3 and B4GALNT4 synthesize type-II LDN (GalNAcβ1-4GlcNAc) preferentially on extracellular glycoproteins, distinguishing their substrate specificity from B3GALNT2 which targets intracellular glycoproteins. | PMID:30898876 | The Journal of biological chemistry |
| 2021 | High | Knockout of B4GALNT4 (together with B4GALNT3) by CRISPR/Cas9 in HEK 293-F cells eliminated terminal GalNAc on N-glycans and increased sialylation of a coagulation factor VII-albumin fusion protein, demonstrating that B4GALNT4 is responsible for adding terminal GalNAc to N-glycans on secreted glycoproteins in this cell system. | PMID:33403396 | Glycobiology |
| 2026 | Medium | B4GALNT4 physically interacts with SLC7A11 and glycosylates it at residue N314; this N-glycosylation stabilizes SLC7A11 protein by blocking its degradation and promotes SLC7A11 membrane localization, thereby suppressing ferroptosis and promoting lung cancer cell viability and cell cycle progression. | PMID:42172843 | Pathology, research and practice |
| 2026 | Medium | B4GALNT4 physically interacts with PDK1 and glycosylates it at residue N531; this N-glycosylation stabilizes PDK1 by blocking its degradation, leading to activation of the PI3K-AKT signaling pathway and promoting prostate cancer cell proliferation, migration, and invasion. | PMID:41698153 | Advanced science |
| 2020 | Medium | siRNA-mediated knockdown of B4GALNT4 in esophageal squamous cell carcinoma (ESCC) cell lines significantly suppressed proliferation, invasion, migration, and adhesion, establishing a functional role for B4GALNT4 in the malignant behavior of ESCC cells. | PMID:32253672 | Annals of surgical oncology |
| 2026 | Low | The PA14 domain of B4GALNT3 (the paralog sharing this domain with B4GALNT4) functions as a lectin that specifically binds sulfated glycan ligands (e.g., Gal[6S]β1-4GlcNAc[6S]); binding of these sulfated ligands or point mutation at the putative sugar-binding site in the PA14 domain inhibits B4GALNT3 catalytic activity toward glycoprotein substrates, revealing a negative feedback regulation of LDN synthesis by sulfated glycans. (Note: direct structural and functional data pertain to B4GALNT3; B4GALNT4 is stated to share the same PA14 domain organization.) | PMID:41763307 | The Journal of biological chemistry |

## Citations

- PMID:30898876
- PMID:32253672
- PMID:33403396
- PMID:38844136
- PMID:41698153
- PMID:41763307
- PMID:42172843
