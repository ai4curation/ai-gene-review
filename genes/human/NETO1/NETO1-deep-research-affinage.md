---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NETO1
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: Q8TDF5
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

# Affinage mechanistic annotation for NETO1 (human)

## Current model (mechanistic narrative)

NETO1 is a CUB-domain transmembrane auxiliary subunit that regulates ionotropic glutamate receptor signaling at hippocampal synapses, governing both NMDA-receptor and kainate-receptor abundance, gating, and trafficking [PMID:19243221, PMID:21734292]. As a component of the NMDA receptor complex, NETO1 is required to maintain the abundance of NR2A-containing NMDARs in the postsynaptic density, and its loss depresses LTP at Schaffer collateral-CA1 synapses with a shift in subunit dependency toward NR2B-NMDARs [PMID:19243221]; it co-assembles with NMDARs through the GluN2A/GluN2B intracellular tail within a macromolecular complex that also contains APP695 and reduces NMDAR surface expression [PMID:23621516]. NETO1 is also an auxiliary subunit of endogenous synaptic kainate receptors, co-immunoprecipitating with GluK2-KARs in a CUB-domain-dependent manner and maintaining GluK2-KAR abundance at PSDs and KAR-mediated transmission at mossy fiber-CA3 synapses [PMID:21734292]. Functionally, NETO1 shapes KAR gating: it slows channel opening and closing in the microsecond domain [PMID:41197725], suppresses desensitization while speeding recovery from it across multiple subunit combinations through its extracellular CUB domains [PMID:23798491, PMID:26277340], and reduces polyamine-mediated inward rectification via positively charged residues in its intracellular C-terminal domain — a function genetically separable from its effects on desensitization [PMID:22973017]. The purified Neto1 extracellular domain is a monomer that binds GluK2 in a conformation- and calcium-dependent manner [PMID:34634333]. NETO1 further directs subcellular KAR trafficking, being required for axonal delivery of GluK1c to support presynaptic tonic inhibition and synaptogenesis at developing CA3-CA1 synapses [PMID:28680963] and for dendritic KAR delivery and KAR-containing synapse formation in CA3 interneurons, where it underlies postsynaptic and metabotropic KAR signaling [PMID:31044365].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-112316 Neuronal System
- **partners:** GRIN2A, GRIN2B, GRIK2, GRIK1, APP
- **complexes:** NMDA receptor complex, GluK2 kainate receptor complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2009 | High | Neto1, a CUB-domain transmembrane protein, is a component of the NMDA receptor complex required for maintaining the abundance of NR2A-containing NMDARs in the postsynaptic density; Neto1-null mice show depressed LTP at Schaffer collateral-CA1 synapses with a shift in subunit dependency from NR2A- to NR2B-NMDARs. | PMID:19243221 | PLoS biology |
| 2011 | High | Neto1 is an auxiliary subunit of endogenous synaptic kainate receptors (KARs): it co-immunoprecipitates with GluK2-KARs from brain lysates and PSDs in a CUB-domain-dependent manner, and loss of Neto1 reduces GluK2-KAR abundance in hippocampal PSDs by ~50% and impairs KAR-mediated EPSCs at mossy fiber-CA3 synapses (reduced amplitude and faster decay). | PMID:21734292 | The Journal of neuroscience |
| 2012 | High | Neto1 reduces voltage-dependent polyamine block (inward rectification) of GluK2(Q) kainate receptors independently of its effects on channel kinetics; this effect requires the intracellular C-terminal domain of Neto1 (positively charged residues), whereas effects on desensitization require the extracellular LDLa domain. | PMID:22973017 | The Journal of neuroscience |
| 2013 | Medium | Neto1 co-assembles with NMDA receptors via the GluN2A or GluN2B intracellular tail (not the extracellular domain), and the Neto1/NMDAR complex also contains APP695, forming a macromolecular complex; Neto1 reduces surface expression of both GluN2A- and GluN2B-containing NMDARs. | PMID:23621516 | Journal of neurochemistry |
| 2013 | Medium | Neto1 co-expression with GluK2/GluK5 heteromeric receptors essentially eliminates desensitization at micromolar glutamate concentrations and speeds recovery from desensitization, with similar qualitative effects on GluK1/GluK5, GluK3/GluK5, and GluK2/GluK4 receptors, indicating the effect is not highly subunit-dependent for the pore-forming partner. | PMID:23798491 | The Journal of physiology |
| 2015 | Medium | The distinct regulatory effects of Neto1 versus Neto2 on GluK1 kainate receptor desensitization are largely attributable to their extracellular N-terminal region containing the two CUB domains, as shown by chimeric Neto1/Neto2 subunit analysis. | PMID:26277340 | Neuropharmacology |
| 2017 | High | NETO1 is required for axonal targeting of KAR subunits in hippocampal neurons, and specifically for axonal delivery of GluK1c; loss of NETO1 abolishes presynaptic GluK1 KAR-mediated tonic inhibition of glutamate release at immature CA3-CA1 synapses, impairing synaptogenesis and CA3-CA1 synchronization during development. | PMID:28680963 | eNeuro |
| 2018 | Low | NETO1 overexpression specifically promotes dendritic growth of cortical interneurons (but not pyramidal cells) in organotypic cultures. | PMID:30421168 | Molecular neurobiology |
| 2019 | High | NETO1 (but not NETO2) is necessary for dendritic delivery of KAR subunits and formation of KAR-containing synapses in cultured GABAergic (CA3 interneuron) neurons; loss of NETO1 impairs postsynaptic and metabotropic KAR signaling in CA3 stratum radiatum interneurons and abolishes kainate-dependent modulation of network bursts and GABAergic transmission. | PMID:31044365 | Molecular neurobiology |
| 2021 | Medium | The purified extracellular domain (ECD) of Neto1 exists as a monomer in solution, binds GluK2 receptors with micromolar affinity in a conformation-dependent manner (~2.8-fold lower affinity for receptors trapped in the desensitized state), and alters recovery rate from desensitization but not the desensitization rate itself; calcium ions alter the shape/conformation of Neto1-ECD. | PMID:34634333 | International journal of biological macromolecules |
| 2025 | Medium | NETO1 slows GluK2 kainate receptor channel-opening rate and channel-closing rate each by ~2-fold (measured in the microsecond time domain), distinct from NETO2 which slows these rates by ~7-fold and ~3-fold respectively, demonstrating that NETO1 modulates the kinetic mechanism of channel gating. | PMID:41197725 | The Journal of biological chemistry |

## Citations

- PMID:19243221
- PMID:21734292
- PMID:22973017
- PMID:23621516
- PMID:23798491
- PMID:26277340
- PMID:28680963
- PMID:30421168
- PMID:31044365
- PMID:34634333
- PMID:41197725
