---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP9A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75110
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP9A (human)

## Current model (mechanistic narrative)

ATP9A is a CDC50-independent P4-ATPase phospholipid flippase that operates across the endosomal recycling system and trans-Golgi network to translocate phospholipids and thereby govern membrane trafficking [PMID:40876594, PMID:27733620]. Cryo-EM of the outward-facing E2P state shows that, unlike canonical P-type ATPases, ATP9A achieves outward gating through movement of the TM6-10 helices to enlarge a phospholipid-binding cavity, and its ATPase activity is selectively stimulated by negatively charged phospholipids including phosphatidylserine and phosphorylated phosphatidylinositol species [PMID:40876594]. ATP9A localizes to PS-positive early and recycling endosomes and supports recycling of transferrin and GLUT1 to the plasma membrane, while modulating RAB5 and RAB11 GTPase activation to drive endosomal recycling [PMID:27733620, PMID:36604604]. It functions within an evolutionarily conserved MON2-DOPEY2-ATP9A complex that associates with the SNX3-retromer to direct endosome-to-Golgi cargo sorting, a role requiring its flippase activity [PMID:30213940]. ATP9A also forms homomeric and heteromeric complexes with ATP9B that support exocytic VSVG transport from the Golgi and retain ATP9A in the Golgi [PMID:40234049], and it regulates exosome release and RAC1-dependent macropinocytosis [PMID:30947313, PMID:36715683]. Loss of ATP9A produces neuronal phenotypes: Atp9a-null mice show movement, memory, and synaptic defects, and ATP9A is required for dendritic arborization and spine maturation, with pathogenic missense and nonsense variants causing mislocalization and aberrant endosomal recycling [PMID:36604604, PMID:40226306].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0016787 hydrolase activity, GO:0008289 lipid binding
- **localization:** GO:0005768 endosome, GO:0005794 Golgi apparatus, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-9609507 Protein localization, R-HSA-162582 Signal Transduction
- **partners:** MON2, DOPEY2, ATP9B, ATP6V1A
- **complexes:** MON2-DOPEY2-ATP9A complex, ATP9A-ATP9B complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2025 | High | Cryo-EM structures of human monomeric ATP9A at 2.2 Å resolution in the outward-facing E2P state revealed a unique gating mechanism: unlike canonical P-type ATPases where gating is driven by TM1/TM2 helix movement linked to the A domain, ATP9A outward gating is achieved by movement of TM6-10 helices, likely initiated by TM6 unwinding, creating a larger phospholipid binding cavity. ATP9A does not require the auxiliary subunit CDC50 protein. ATPase activity is significantly increased by negatively charged phospholipids (phosphatidylserine, phosphatidylinositol, and phosphorylated PI species) but not electroneutral phospholipids. Molecular simulations showed spontaneous binding of phosphorylated PI species in the translocation pathway. | PMID:40876594 | The Journal of biological chemistry |
| 2016 | High | ATP9A localizes to phosphatidylserine (PS)-positive early and recycling endosomes (but not late endosomes) in HeLa cells. Depletion of ATP9A delayed recycling of transferrin from endosomes to the plasma membrane and caused accumulation of glucose transporter 1 (GLUT1) in endosomes. ATP9A depletion did not affect early/late endosomal transport and degradation of EGF, nor transport of Shiga toxin B from early/recycling endosomes to the Golgi. | PMID:27733620 | Molecular biology of the cell |
| 2018 | High | ATP9A is part of an evolutionarily conserved endosome-associated membrane remodelling complex composed of MON2, DOPEY2, and ATP9A (putative aminophospholipid translocase). This complex associates with SNX3-retromer to mediate endosome-to-Golgi transport of Wntless. In vivo suppression of Ce-tat-5 (C. elegans ATP9A ortholog) phenocopies loss of SNX3-retromer function, leading to enhanced lysosomal degradation of Wntless and Wnt signaling defects. Overexpression of an ATPase-inhibited TAT-5(E246Q) mutant also perturbed Wnt signaling, implicating phospholipid flippase activity in SNX3-retromer-mediated Wntless sorting. | PMID:30213940 | Nature communications |
| 2019 | Medium | Knockdown of ATP9A expression in human hepatoma cells resulted in a significant increase in extracellular vesicle (EV) release. Pharmacological blocking of exosome release in ATP9A knockdown cells significantly reduced total EV numbers, supporting a role for ATP9A specifically in regulating exosome release. The increased EV release was independent of caspase-3 activation. | PMID:30947313 | PloS one |
| 2023 | High | ATP9A localizes mainly to endosomes and modulates RAB5 and RAB11 GTPase activation to regulate the endosomal recycling pathway. Atp9a null mice show decreased muscle strength, memory deficits, hyperkinetic movement disorder, abnormal neurite morphology, and impaired synaptic transmission. ATP9A pathogenic mutants (nonsense variants) have aberrant subcellular localization and cause abnormal endosomal recycling. ATP9A is required for maintaining neuronal neurite morphology and viability of neural cells in vitro. | PMID:36604604 | Molecular psychiatry |
| 2023 | Medium | ATP9A interacts with ATP6V1A (a vacuolar ATPase subunit) and facilitates its transport to the plasma membrane, promoting plasma membrane cholesterol accumulation and driving RAC1-dependent macropinocytosis in hepatocellular carcinoma cells. ATP9A is critical for regulating macropinocytosis under nutrient starvation. | PMID:36715683 | The Journal of pathology |
| 2025 | Medium | ATP9A and ATP9B form homomeric and/or heteromeric complexes. Both are required for transport of VSVG from the Golgi to the plasma membrane in the exocytic pathway. Flippase activities of both ATP9A and ATP9B are crucial for this transport process. Heteromeric complex formation between ATP9A and ATP9B contributes to retention of ATP9A in the Golgi. | PMID:40234049 | Life science alliance |
| 2025 | Medium | Overexpression of four selected missense mutant forms of Atp9a in HeLa cells and primary neuronal cultures led to loss of mature dendritic spines. Three missense variants retained endosomal localization while one remained blocked in the endoplasmic reticulum. shRNA-mediated knockdown of ATP9A in neurons decreased the number of dendrites per neuron, demonstrating a role for ATP9A in neuronal arborization and dendritic spine maturation. | PMID:40226306 | Human mutation |
| 2025 | Medium | Knockdown of ATP9A in human cells causes exposure of phosphatidylinositol-4-phosphate (PI4P) in the extracellular leaflet of the plasma membrane, and ATP9A expression level correlates with neomycin sensitivity. This implicates ATP9A (ortholog of yeast Neo1) in maintaining PI4P membrane asymmetry at the plasma membrane. | PMID:bio_10.1101_2025.03.03.641220 | bioRxiv |

## Citations

- PMID:27733620
- PMID:30213940
- PMID:30947313
- PMID:36604604
- PMID:36715683
- PMID:40226306
- PMID:40234049
- PMID:40876594
- PMID:bio_10.1101_2025.03.03.641220
