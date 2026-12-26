---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CNGA2
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q16280
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for CNGA2 (human)

## Current model (mechanistic narrative)

CNGA2 is a cyclic nucleotide-gated cation channel that serves as the principal effector of olfactory signal transduction, converting odorant-evoked cAMP into depolarizing cation influx [PMID:10531436]. The channel assembles as a homotetramer whose pore-loop glutamate E342 is the central functional determinant: neutralizing or charge-reversing this residue switches the channel from cation- to anion-selective and abolishes its voltage-dependence and state-dependent pore block, identifying E342 as the key pore-lining residue positioned within the transmembrane electric field [PMID:16533895, PMID:15928936]. Channel gating is not symmetric — fully and partially liganded channels traverse distinct activation and deactivation pathways, producing concentration-dependent hysteresis in which ligand unbinding accelerates dramatically at saturating ligand concentrations [PMID:24287615]. Beyond ion conduction, CNGA2 activity drives the biology of olfactory sensory neurons: it is required for normal maturation of the olfactory epithelium and bulb [PMID:10531436] and for the activity-dependent competitive survival of sensory neurons, such that CNGA2-deficient neurons are selectively eliminated in an odorant-exposure-dependent manner [PMID:11257220]. This survival role is embedded in a homeostatic feedback loop in which channel activity governs axonal convergence and the expression of the retinoic acid-degrading enzyme Cyp26B1 [PMID:22009938]. CNGA2 also functions outside olfaction as a cAMP-gated Ca2+ entry pathway in vascular endothelium downstream of adenosine A2B and ATP/P2Y1 receptors coupled to adenylyl cyclase [PMID:18292397, PMID:19729961], and in carotid body glomus cells downstream of an Adcy3-dependent cAMP signaling axis [PMID:bio_10.1101_2024.09.24.614747].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-162582 Signal Transduction, R-HSA-9709957 Sensory Perception
- **partners:** *(none)*
- **complexes:** CNGA2 homotetrameric channel

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | OCNC1 (CNGA2) is required for olfactory signal transduction: knockout mice showed thinner olfactory epithelium with reduced olfactory marker protein and GAP-43 expression, smaller olfactory bulbs, and reduced tyrosine hydroxylase in periglomerular neurons, indicating CNGA2 is essential for normal development and afferent-activity-driven maturation of both olfactory epithelium and olfactory bulb. | PMID:10531436 | The Journal of neuroscience |
| 2001 | High | CNGA2-mediated olfactory activity is required for competitive survival of olfactory sensory neurons: in heterozygous females with mosaic X-inactivation, CNGA2-deficient neurons were selectively depleted from the olfactory epithelium upon odorant exposure, and this depletion was reversed by odorant deprivation, demonstrating that evoked activity through CNGA2 is critical for neuronal survival in a competitive environment. | PMID:11257220 | Cell |
| 2005 | High | Pore glutamate E342 of CNGA2 controls voltage-dependence, state-dependence, and both cytoplasmic and external dequalinium block: neutralizing E342 (E342Q) drastically reduced voltage-dependence (zdelta from +0.8 to +0.1), abolished state-dependent block (WT prefers closed state; mutant is state-independent), and increased external dequalinium IC50 ~5-fold, placing E342 about two-fifths along the transmembrane electric field as a key pore-lining residue. | PMID:15928936 | European biophysics journal |
| 2006 | High | The pore-loop glutamate E342 of CNGA2 is the primary determinant of cation-anion selectivity: point mutation of E342 to lysine or arginine switched the channel from cation-selective (P_Cl/P_Na = 0.07) to anion-selective (P_Cl/P_Na = 14 or 10), demonstrating that the charge of this residue, rather than pore-helix dipoles, controls ion selectivity. | PMID:16533895 | The Journal of general physiology |
| 2008 | Medium | CNGA2 mediates adenosine-induced Ca2+ influx in vascular endothelial cells via A2B receptors and adenylyl cyclase: adenosine-induced Ca2+ influx and cation current were blocked by CNG channel inhibitors (L-cis-diltiazem, LY-83583) and adenylyl cyclase inhibitors, but not by guanylyl cyclase inhibitor ODQ; CNGA2-specific siRNA markedly reduced both Ca2+ influx and current; L-cis-diltiazem also inhibited NECA-induced vasorelaxation in mouse aortic strips. | PMID:18292397 | Arteriosclerosis, thrombosis, and vascular biology |
| 2009 | Medium | CNGA2 contributes to ATP-induced non-capacitative Ca2+ entry in vascular endothelial cells via P2Y1 receptors and adenylyl cyclase: CNG channel inhibitors (L-cis-diltiazem, LY-83583) and CNGA2-specific siRNA reduced ATP-induced non-CCE; the effect was blocked by adenylyl cyclase inhibitors and P2Y1 inhibitor MRS-2179, but not by guanylyl cyclase inhibitor ODQ. | PMID:19729961 | Journal of vascular research |
| 2011 | Medium | CNGA2 channel activity regulates axonal convergence and neuronal survival of olfactory sensory neurons through a feedback loop with retinoic acid metabolism: CNG channel-deficient mice showed defective axonal convergence and increased cell death; retinoic acid receptor inhibition reduced CNG channel expression; CNG channel activity in turn regulated expression of the RA-degrading enzyme Cyp26B1, establishing a homeostatic feedback mechanism. | PMID:22009938 | FASEB journal |
| 2013 | High | CNGA2 homotetrameric channels exhibit concentration-dependent gating hysteresis: ligand unbinding is ~50-fold faster at saturating than subsaturating fcGMP concentrations; Markovian modeling revealed two unbinding pathways—partially liganded open channels unbind from closed states only, while fully liganded channels reach a distinct open state from which all four ligands unbind rapidly—resulting in different transition pathways for activation versus deactivation. | PMID:24287615 | Nature communications |
| 2024 | Medium | CNGA2 mediates CIH-induced enhanced Ca2+ influx in carotid body glomus cells downstream of Adcy3-dependent cAMP: CIH-induced glomus cell Ca2+ responses were absent in Cnga2 mutant mice, placing CNGA2 downstream of the Olfr78/H2S/Adcy3/cAMP signaling axis in carotid body activation. | PMID:bio_10.1101_2024.09.24.614747 | bioRxiv (preprint) |

## Citations

- PMID:10531436
- PMID:11257220
- PMID:15928936
- PMID:16533895
- PMID:18292397
- PMID:19729961
- PMID:22009938
- PMID:24287615
- PMID:bio_10.1101_2024.09.24.614747
