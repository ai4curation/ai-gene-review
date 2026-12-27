---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/FGF22
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9HCT0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 13
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for FGF22 (human)

## Current model (mechanistic narrative)

FGF22 is a secreted, target-derived presynaptic organizing molecule that signals through the receptor FGFR2 to drive clustering of synaptic vesicles and differentiation of excitatory presynaptic terminals [PMID:15260994]. Within postsynaptic neurons it is selectively trafficked to excitatory postsynaptic sites by intracellular microtubule transport requiring the motor proteins KIF3A and KIF17 together with the adaptor SAP102 (DLG3), a route distinct from the inhibitory-synapse organizer FGF7 [PMID:25431136]; its presentation to presynaptic FGFR2 is facilitated by the postsynaptic syndecan-2 (SDC2) ectodomain, which targets FGF22 to dendritic filopodia, with CaMKII downstream of NMDAR activity further regulating KIF17-dependent targeting [PMID:27627962]. Beyond initiating presynaptic differentiation, FGF22 released from CA3 pyramidal neurons acts retrogradely on dentate granule cell axons via FGFR2 to induce IGF2, which is transported to presynaptic terminals and stabilizes them in an activity-dependent manner [PMID:27083047], and CA3-specific deletion of FGF22 selectively reduces excitatory synapses and produces a depression-like phenotype [PMID:29311892]. FGF22 also maintains inner hair cell ribbon synapses, where its loss reduces vesicle number and exocytosis efficiency and dysregulates SNAP-25, Gipc3 and MEF2D, causing hidden hearing loss [PMID:35966010], and viral delivery of FGF22 to spinal neurons promotes synaptogenic rewiring and functional recovery after spinal cord injury [PMID:36601738]. In zebrafish, Fgf22 acts downstream of Fgf3/Fgf8 through Fgfr2b to control midbrain proliferation, tectum specification and roof plate formation [PMID:23789101] and forebrain patterning and gliogenesis [PMID:37783119]. FGF22 bioavailability is modulated by FGF-binding protein (FGFBP1), which interacts with the ligand and enhances its activity and extracellular-matrix release [PMID:15806171, PMID:34117747].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System, R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology
- **partners:** FGFR2, SDC2, FGFBP1, KIF17, KIF3A, DLG3
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | FGF22 is a target-derived presynaptic organizing molecule in the mammalian brain. It is expressed by cerebellar granule cells and acts via its receptor FGFR2 (expressed on mossy fiber axons) to promote clustering of synaptic vesicles and presynaptic differentiation. Neutralization of FGF22 (along with FGF7 and FGF10) or inactivation of FGFR2 inhibits presynaptic differentiation of mossy fibers at synaptic contact sites in vivo. | PMID:15260994 | Cell |
| 2005 | Medium | FGF-binding protein (FGF-BP) physically interacts with FGF-22 (as well as FGF-7 and FGF-10) and enhances the activity of low concentrations of these ligands, suggesting FGF-BP modulates FGF-22 bioavailability at wound sites. | PMID:15806171 | Oncogene |
| 2013 | Medium | In zebrafish, Fgf22 acts downstream of Fgf3/Fgf8 signaling in the midbrain-hindbrain boundary (MHB) and is required for cell proliferation, roof plate formation, and tectum specification in the midbrain. Fgfr2b mediates Fgf22 signaling in this context. Partial rescue of the fgf3/fgf8 double morphant phenotype by fgf22 places Fgf22 genetically downstream of Fgf3/Fgf8. | PMID:23789101 | Biology open |
| 2014 | High | FGF22 is selectively targeted to excitatory postsynaptic sites via intracellular microtubule transport requiring motor proteins KIF3A and KIF17 and the adaptor protein SAP102 (DLG3). Live time-lapse imaging shows FGF22 co-moves with SAP102. This targeting is distinct from FGF7 (inhibitory synapse organizer), which uses KIF5 and gephyrin. Knockdown of SAP102 or PSD95 impairs FGF22 localization. | PMID:25431136 | Journal of cell science |
| 2016 | High | FGF22 released from CA3 pyramidal neurons acts retrogradely on dentate granule cell (DGC) axons via FGFR2 to induce IGF2 expression in DGCs. IGF2 is then transported to DGC presynaptic terminals where it stabilizes them in an activity-dependent manner. This retrograde FGF22-to-IGF2 feedback loop is required for presynaptic stabilization (but not initial differentiation). IGF2 application rescues presynaptic defects in Fgf22−/− cultures. | PMID:27083047 | eLife |
| 2016 | Medium | Postsynaptic SDC2 (syndecan-2) uses its ectodomain to interact with FGF22 and facilitate dendritic filopodial targeting of FGF22, which then triggers presynaptic maturation via presynaptic FGF receptor. CaMKII (activated downstream of NMDAR, itself enhanced by FGF22-driven neurotransmitter release) further facilitates FGF22 targeting to dendritic filopodia via regulation of KIF17. | PMID:27627962 | Scientific reports |
| 2017 | Medium | CA3 pyramidal neuron-specific deletion of FGF22 reduces excitatory synapses onto CA3 neurons without affecting dentate neurogenesis, demonstrating that CA3-derived FGF22 functions as a target-derived excitatory synaptic organizer in a cell-autonomous manner in CA3, and that CA3-derived FGF22 (not FGF22 from other cells) underlies the depression-like behavioral phenotype. | PMID:29311892 | Frontiers in synaptic neuroscience |
| 2021 | Medium | FGFBP1 secreted by cancer-associated fibroblasts (CAFs) facilitates release of FGF22 from extracellular matrix; FGF22 then acts via FGFR2 on pancreatic cancer cells to promote their migration and invasion. Silencing FGFR2 in pancreatic cancer cells blocks FGF22-driven invasion, establishing a CAF→FGF22→FGFR2 paracrine axis. | PMID:34117747 | Acta biochimica et biophysica Sinica |
| 2022 | Medium | FGF22 deletion in mice reduces ribbon synapse vesicle number and efficiency of exocytosis (decreased capacitance change) in inner hair cells, causing hidden hearing loss. Mechanistically, FGF22 knockout downregulates SNAP-25 and Gipc3 and upregulates MEF2D, disrupting ribbon synapse function. | PMID:35966010 | Frontiers in molecular neuroscience |
| 2023 | Medium | Viral gene transfer of FGF22 targeted to long propriospinal neurons or excitatory interneurons enhances neuronal rewiring and restores functional recovery following incomplete spinal cord injury, establishing FGF22 as a synaptogenic organizer that can promote circuit-specific and comprehensive rewiring in the injured spinal cord. | PMID:36601738 | EMBO molecular medicine |
| 2023 | Medium | In zebrafish forebrain, Fgf22 signaling through Fgfr2b is required for ventral telencephalon/diencephalon patterning, generation of glutamatergic neurons, GABAergic interneurons, and astrocytes, but suppresses oligodendrocyte differentiation. Overexpression of fgf22 inhibits oligodendrocyte generation, while knockdown promotes it, establishing a bidirectional Fgf22-Fgfr2b axis in gliogenesis. | PMID:37783119 | Biochemical and biophysical research communications |
| 2025 | Low | FGF22 ameliorates cognitive deficits in an Alzheimer's disease model by signaling through FGFR2 to activate YAP, which reduces ferroptosis (iron-dependent lipid peroxidation cell death) and neuronal apoptosis, thereby attenuating synaptic impairment. | PMID:41482107 | Experimental neurology |
| 2025 | Low | FGF22 secreted by dermal papilla cells (DPCs) promotes hair follicle stem cell (HFSC) proliferation and differentiation by upregulating FGFR1/FGFR2 on HFSCs and activating Wnt/β-catenin, Sonic Hedgehog, and Notch signaling while inhibiting BMP signaling. FGF22 knockout reduces HFSC proliferation and increases apoptosis. | PMID:41301478 | Biomolecules |

## Citations

- PMID:15260994
- PMID:15806171
- PMID:23789101
- PMID:25431136
- PMID:27083047
- PMID:27627962
- PMID:29311892
- PMID:34117747
- PMID:35966010
- PMID:36601738
- PMID:37783119
- PMID:41301478
- PMID:41482107
