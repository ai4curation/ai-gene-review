---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CELSR2
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q9HCU4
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

# Affinage mechanistic annotation for CELSR2 (human)

## Current model (mechanistic narrative)

CELSR2 is a seven-pass transmembrane atypical cadherin that functions as a core planar cell polarity (PCP) component governing ciliogenesis, neuronal migration, and axon guidance in the developing and adult nervous system [PMID:20473291, PMID:25002511]. It acts upstream of or in parallel with Vangl2 and Fzd3: loss of Celsr2 disrupts the membrane distribution of these PCP proteins and compromises planar organization of ependymal cilia, producing defective CSF dynamics and hydrocephalus [PMID:20473291], while combined Celsr2/Celsr3 loss phenocopies Fzd3 inactivation in forebrain axon guidance through a Vangl-independent route [PMID:25002511]. CELSR2 localizes to intercellular boundaries and neuronal processes, consistent with a contact-mediated signaling role [PMID:11891983], and engages Vangl2 and Fz6, though it is recruited to and immobilized at junctions far less efficiently than Celsr1 [PMID:36712970]. In injured neural tissue CELSR2 acts as a restraint on regenerative and reactive responses: it negatively regulates motor axon regeneration and astrocyte morphological polarization by limiting GTP-loading of Rac1 and Cdc42 and JNK/c-Jun signaling, such that Celsr2 loss enhances neurite outgrowth, glial polarization, and functional recovery after injury [PMID:34983065, PMID:37186402]. In the adult cortex CELSR2 is required to maintain synaptic structure and function and supports motor learning [PMID:36089108]. Beyond the nervous system, CELSR2 promotes Schwann cell and glioma cell proliferation through Wnt/β-catenin signaling [PMID:32988580, PMID:41184253] and supports hepatocyte lipid accumulation, UPR-dependent ER homeostasis, and redox balance [PMID:34478580]. CELSR2 is phosphorylated on serine/threonine residues by protein kinase C and casein kinase 1 upon cellular stimulation [PMID:16484285].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005929 cilium
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System
- **partners:** VANGL2, FZD3, FZD6
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | Celsr2 (and Celsr3) are required for ependymal ciliogenesis and planar organization of ependymal cilia; Celsr2-deficient mice show compromised cilia development and planar organization leading to defective CSF dynamics and hydrocephalus. The membrane distribution of PCP proteins Vangl2 and Fzd3 was disturbed in Celsr2 mutants, placing Celsr2 upstream of or parallel to Vangl2/Fzd3 in the PCP pathway. | PMID:20473291 | Nature neuroscience |
| 2006 | Medium | In zebrafish hindbrain, celsr2 expression in neuroepithelial cells is required to keep facial motor neurons near the pial surface during caudal migration; loss of celsr2 (off-road) causes aberrant radial processes and dorsomedial mismigration of nVII neurons, revealing a role in preventing differentiated neuron integration into the neuroepithelial layer. | PMID:17079269 | Development (Cambridge, England) |
| 2002 | Low | Celsr2 protein localizes to intercellular boundaries in whisker follicles and to processes of hippocampal pyramidal cells, Purkinje cells, and olfactory neurons, consistent with a role in contact-mediated signaling at cell-cell interfaces. | PMID:11891983 | Developmental dynamics |
| 2014 | High | Celsr2 acts redundantly with Celsr3 in forebrain axon guidance: combined conditional knockout of Celsr2 and Celsr3 phenocopies Fzd3 inactivation in the same cell populations, placing Celsr2-3 and Fzd3 in the same pathway. Crucially, forebrain wiring is normal in Vangl1/Vangl2 double mutants, demonstrating that Celsr2/3-Fzd3-dependent axon guidance is Vangl-independent. | PMID:25002511 | Proceedings of the National Academy of Sciences of the United States of America |
| 2006 | Medium | MEHP exposure rapidly induces serine/threonine phosphorylation of Celsr2 in transfected HeLa cells via protein kinase C and casein kinase 1 (but not PKA or MAPK), and concurrently alters Celsr2 subcellular localization in Sertoli cells in vivo (redistribution to basal aspect then diffuse pattern within 2 h). | PMID:16484285 | Toxicological sciences |
| 2020 | Medium | Celsr2 promotes Schwann cell proliferation and migration via the Wnt/β-catenin pathway: Celsr2 silencing reduced nuclear β-catenin, GSK3β phosphorylation, and downstream Cyclin D1 and MMP-7 expression, and these effects were rescued by Wnt/β-catenin activators (LiCl or mutant β-catenin S33Y). | PMID:32988580 | Biochemical and biophysical research communications |
| 2021 | Medium | CELSR2 deficiency in hepatocytes suppresses lipid accumulation by reducing lipid synthesis enzyme expression, impairs physiological unfolded protein response (UPR) thereby disrupting ER homeostasis, and elevates reactive oxygen species (ROS) by decreasing antioxidant expression; ROS scavenging with N-acetylcysteine restores the decreased lipid accumulation phenotype of CELSR2-knockdown cells. | PMID:34478580 | FASEB journal |
| 2022 | High | Celsr2 negatively regulates motor axon regeneration and fasciculation: Celsr2 KO in spinal motor neurons promotes longer neurite outgrowth, larger growth cones, increased end-binding protein 3 expression, and higher calcium influx in cultured neurons, and improves axon regeneration and functional recovery after brachial plexus injury in vivo. Mechanistically, Celsr2 downregulation is accompanied by increased GTP-bound Rac1 and Cdc42, and elevated JNK and c-Jun levels. | PMID:34983065 | Brain : a journal of neurology |
| 2023 | High | Celsr2 regulates morphological polarization and functional phenotype of reactive astrocytes: Celsr2 KO astrocytes show longer protrusions oriented toward lesion borders, elevated active Cdc42 and Rac1, and enhanced calcium influx; these morphological phenotypes are rescued by Cdc42 or Rac1 inhibitors. After spinal cord injury, astrocyte-specific Celsr2 conditional KO reduces lesion cavity and glial scar and improves functional recovery; inhibiting Cdc42/Rac1 reverses these benefits. | PMID:37186402 | Glia |
| 2023 | Medium | Celsr1 and Celsr2 exhibit distinct adhesive interactions: Celsr1 stably enriches at junctional interfaces (low FRAP recovery), whereas Celsr2 is much less efficiently recruited to and immobilized at junctions (higher FRAP recovery). Both interact with core PCP proteins Vangl2 and Fz6 equivalently. Celsr1 is the major family member driving epidermal PCP; loss of Celsr2 alone does not affect epidermal PCP. | PMID:36712970 | Frontiers in cell and developmental biology |
| 2022 | Medium | Celsr2 is required for maintaining structural and functional integrity of adult cortical synapses: in vivo synaptic imaging in Celsr2-deficient adult mice revealed altered spinogenesis, reduced neuronal calcium activities, and anomalies in postsynaptic organization and presynaptic vesicles, associated with impaired motor learning. Adult-specific Celsr2 KO recapitulated these features. | PMID:36089108 | Progress in neurobiology |
| 2023 | Medium | Celsr2 knockout alleviates inhibitory synaptic stripping of injured motoneurons cell-autonomously: after brachial plexus avulsion, more inhibitory (F-bouton) synapses are maintained on motoneurons in Celsr2-/- mice than controls; MHC I molecule expression is upregulated around injured motoneurons in Celsr2-/- mice. Conditional KO of Celsr2 in astrocytes or oligodendrocytes does not replicate this synaptic preservation, indicating the effect is cell-autonomous to neurons or other cell types. | PMID:36593433 | Molecular neurobiology |
| 2025 | Medium | CELSR2 knockdown in glioma cells inhibits Wnt/β-catenin signaling and reduces cell proliferation with cell cycle arrest; WNT3A-induced glioma cell proliferation and downstream signaling are significantly reduced by CELSR2 knockdown, and the effect is rescued by GSK-3β inhibitor (activating β-catenin). Magnetic nanoparticles loaded with CELSR2-siRNA suppress tumor growth in a glioma orthotopic mouse model. | PMID:41184253 | Cell death & disease |
| 2025 | Medium | A pilose antler peptide (LVLVEAELRE) directly binds Celsr2 (confirmed by CETSA, MST, and molecular docking) and upregulates Celsr2 expression; Celsr2 knockdown abolishes the peptide's neuroprotective effects (improvement of cognition, reduction of Aβ/p-Tau, restoration of AMPA receptor subunits, inhibition of neuronal senescence) in SAMP8 mice, while Celsr2 overexpression amplifies them. | PMID:41941989 | Journal of ethnopharmacology |

## Citations

- PMID:11891983
- PMID:16484285
- PMID:17079269
- PMID:20473291
- PMID:25002511
- PMID:32988580
- PMID:34478580
- PMID:34983065
- PMID:36089108
- PMID:36593433
- PMID:36712970
- PMID:37186402
- PMID:41184253
- PMID:41941989
