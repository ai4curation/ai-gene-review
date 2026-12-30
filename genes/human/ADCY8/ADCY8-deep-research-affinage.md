---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ADCY8
affinage_run_date: 2026-06-09T22:02:41
uniprot_accession: P40145
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ADCY8 (human)

## Current model (mechanistic narrative)

ADCY8 (AC8) is a Ca2+/calmodulin-stimulated transmembrane adenylyl cyclase that integrates local Ca2+ signals into compartmentalized cAMP synthesis at plasma-membrane microdomains [PMID:22494970, PMID:16258073]. It is physically coupled to store-operated Ca2+ entry through a direct N-terminal interaction with the Orai1 channel pore, so that Ca2+ entering via Orai1 drives AC8-dependent cAMP production within a shared AC8-Orai1 microdomain [PMID:22494970]. AC8 activity is shaped by a regulatory scaffold: AKAP79/150 binds AC8 and limits its sensitivity to intracellular Ca2+, and the AKAP-recruited PKA phosphorylates AC8 at Ser-112 on its N-terminus to provide negative feedback that slows cAMP production during Ca2+ oscillations [PMID:20410303, PMID:22976297]. The same N-terminus binds a catalytically active PP2A core dimer in a manner antagonized by Ca2+/calmodulin, and the enzyme is processed with complex N-glycans and trafficked through lipid rafts via a dynamic caveolin-1 interaction that requires cytoskeletal integrity [PMID:16258073, PMID:30746562]. A cryo-EM structure of AC8 bound to Gαs and forskolin, together with structural proteomics, defines the ordered domain architecture and the contact interfaces for CaM, Gαs, and Gβγ [PMID:38351373]. Through cAMP-PKA signaling AC8 governs diverse physiological outputs: it mediates cAMP-PKA-dependent lipolysis in adipose tissue [PMID:40527393], shapes compartmentalized cardiac cAMP that selectively tunes sarcoplasmic reticulum Ca2+ uptake while shielding L-type Ca2+ channels [PMID:12890691, PMID:12206999], cooperates with AC1 to couple lysosomal NAADP-driven Ca2+ release to α-adrenergic chronotropic and inotropic responses in atrial myocytes [PMID:bio_10.1101_2024.11.25.625232], and is cell-autonomously required in retinal neurons for cAMP-dependent axonal midline crossing [PMID:20505109].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0009975 cyclase activity, GO:0016740 transferase activity
- **localization:** GO:0005886 plasma membrane, GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism
- **partners:** ORAI1, AKAP5, PRKACA, PPP2CA, PPP2R1A, GNAS, CAV1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2012 | High | AC8 directly binds Orai1 (the pore component of store-operated Ca2+ channels) via their amino termini; this protein-protein interaction coordinates subcellular changes in both Ca2+ and cAMP at the AC8-Orai1 microdomain, enabling Ca2+ entry through Orai1 to stimulate AC8-dependent cAMP synthesis. | PMID:22494970 | Science signaling |
| 2010 | High | AC8 directly associates with AKAP79/150; this interaction limits the sensitivity of AC8 to intracellular Ca2+ events, demonstrated in HEK293 cells overexpressing both proteins and confirmed in endogenous systems (pancreatic insulin-secreting cells and hippocampal neurons). | PMID:20410303 | The Journal of biological chemistry |
| 2012 | High | AKAP79 recruits PKA to AC8, and PKA directly phosphorylates AC8 at Ser-112 on its N-terminus (identified by site-directed mutagenesis), providing negative feedback that reduces the on-rate of cAMP production during Ca2+ oscillations; non-phosphorylatable AC8 mutants are insensitive to this AKAP79-PKA-mediated dampening. | PMID:22976297 | Journal of cell science |
| 2005 | High | The catalytic subunit of protein phosphatase 2A (PP2AC) and its scaffolding subunit (PP2AA) directly bind the N-terminus of AC8; GST-fusion pulldowns show PP2AC is catalytically active within this complex; Ca2+/calmodulin binding to the AC8 N-terminus antagonizes PP2AC association; both PP2AC and AC8 co-localize in lipid rafts. | PMID:16258073 | Molecular pharmacology |
| 2024 | High | Cryo-EM structure of bovine AC8 bound to stimulatory Gαs protein and forskolin at 3.5 Å resolution reveals the architecture of ordered AC8 domains; structural proteomics (LiP-MS and XL-MS) identifies contact sites between AC8 and CaM, Gαs, and Gβγ, and infers conformational changes induced by these regulators; the captured state does not favour tight nucleotide binding despite resolved forskolin density; the extracellular surface features a negatively charged pocket as a potential interactor site. | PMID:38351373 | EMBO reports |
| 2019 | Medium | AC8 is processed with complex N-glycans and traffics through lipid rafts en route to the plasma membrane; AC8 undergoes a dynamic interaction with caveolin-1 that affects AC8 processing, targeting, and responsiveness in plasma membrane lipid rafts; cytoskeletal integrity is required to maintain the AC8 microdomain. | PMID:30746562 | The Journal of membrane biology |
| 2003 | High | Cardiac-directed expression of human AC8 in transgenic mice leads to increased cAMP-PDE activity (particularly PDE4 and PDE1 isoforms), creating strong compartmentation of cAMP that selectively activates sarcoplasmic reticulum Ca2+ uptake but shields L-type Ca2+ channels from the elevated cAMP, preventing Ca2+ overload. | PMID:12890691, PMID:12206999 | FASEB journal |
| 2010 | Medium | ADCY8 (calmodulin-activated adenylyl cyclase) is cell-autonomously required in retinal neurons for normal midline crossing in zebrafish; knockdown of ADCY8 makes retinal axons insensitive to SDF1 (which normally antagonizes slit-mediated repulsion via cAMP signaling) and induces ipsilateral misprojections. | PMID:20505109 | The Journal of neuroscience |
| 2012 | Medium | Notch pathway activation (via Notch target genes Hrt1 and Hrt3) attenuates IL-1β-induced de novo AC8 expression in vascular smooth muscle cells (VSMCs) undergoing trans-differentiation; inhibition of Notch amplifies IL-1β-driven AC8 upregulation and VSMC trans-differentiation phenotype; this was confirmed in an in vivo rat carotid balloon-injury model of restenosis. | PMID:22613711 | The Journal of biological chemistry |
| 2025 | Medium | CRISPR-Cas9 deletion of ADCY8 (AC8) in U87MG glioma cells causes system-wide remodeling of the mitochondrial proteome, shifting metabolic balance from glycolysis toward oxidative phosphorylation (increased oxygen consumption, elevated TCA cycle flux, decreased glycolytic flux), indicating that AC8-mediated transcriptional regulation suppresses mitochondrial oxidative metabolism in these cancer cells. | PMID:40669556 | Biochimica et biophysica acta. Bioenergetics |
| 2025 | Medium | Adcy8 knockout mice show impaired lipolysis in adipose tissue with reduced cAMP levels and decreased phosphorylation of lipolytic enzymes (via the cAMP-PKA pathway); forskolin-enhanced lipolysis observed in wild-type mice is abrogated in Adcy8-/- mice, establishing AC8 as the mediator of cAMP-PKA-dependent lipolysis in adipose tissue. | PMID:40527393 | Biochimica et biophysica acta. Molecular and cell biology of lipids |
| 2024 | Medium | In TGAC8 mice (cardiac-specific AC8 overexpression), chronic adenylyl cyclase activation leads to cell-autonomous RelA-mediated NF-κB signaling in cardiomyocytes via calcium-PKA signaling; this drives non-cell-autonomous proinflammatory signaling in cardiac endothelial and smooth muscle cells, expansion of myocardial immune cells, and elevated serum inflammatory cytokines, preceding cardiac fibrosis. | PMID:38499959 | GeroScience |
| 2021 | Low | In breast cancer cells, overexpression of AC8 shifts the AC8-Orai1α stoichiometry in favor of AC8, impairing PKA-dependent Orai1α inactivation (which normally occurs via phosphorylation at serine-34 of Orai1α by PKA activated downstream of the AC8-Orai1 complex), thereby contributing to enhanced store-operated Ca2+ entry in triple-negative breast cancer cells. | PMID:34070268 | Cells |
| 2024 | Medium | In atrial myocytes, lysosomal Ca2+ release via the NAADP pathway contributes to α-adrenergic (phenylephrine)-stimulated cAMP production through activation of Ca2+-sensitive AC1 and AC8; double knockout of Adcy1 and Adcy8 in mice reduces positive chronotropic and inotropic responses to phenylephrine, Ca2+ transient amplitude, and cytosolic cAMP levels in response to phenylephrine. | PMID:bio_10.1101_2024.11.25.625232 | bioRxiv |

## Citations

- PMID:12206999
- PMID:12890691
- PMID:16258073
- PMID:20410303
- PMID:20505109
- PMID:22494970
- PMID:22613711
- PMID:22976297
- PMID:30746562
- PMID:34070268
- PMID:38351373
- PMID:38499959
- PMID:40527393
- PMID:40669556
- PMID:bio_10.1101_2024.11.25.625232
