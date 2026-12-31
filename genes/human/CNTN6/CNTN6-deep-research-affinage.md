---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CNTN6
affinage_run_date: 2026-06-09T22:57:18
uniprot_accession: Q9UQ52
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for CNTN6 (human)

## Current model (mechanistic narrative)

CNTN6 (NB-3) is a brain-expressed cell adhesion molecule of the contactin/immunoglobulin superfamily that functions as a developmental regulator of neuronal differentiation, synapse formation, and axon guidance, acting in large part as a non-canonical activator of Notch signaling [PMID:15082708, PMID:19672956]. As a functional Notch1 ligand, NB-3 triggers nuclear translocation of the Notch intracellular domain via Deltex1, driving oligodendrocyte precursor differentiation and oligodendrogliogenesis [PMID:15082708]; this Notch-activating activity is potentiated by its plasma-membrane partner adropin, whose loss phenocopies NB-3 deficiency in motor coordination and synapse formation [PMID:25074942]. NB-3 directly associates with the adhesion molecule CHL1 and the receptor phosphatase PTPα to form a signaling complex that governs apical dendrite orientation of cortical pyramidal neurons, while PTPα reciprocally promotes NB-3 Golgi exit and cell-surface stabilization independent of its catalytic activity [PMID:18046458, PMID:21622556]. At glutamatergic synapses, NB-3 localizes presynaptically and selectively promotes excitatory synapse formation in cerebellum and hippocampus, with its loss reducing VGLUT-positive terminal density and increasing caspase-dependent neuronal death [PMID:19672956, PMID:20176085]. In vivo, NB-3 is required for cerebellar-dependent motor coordination [PMID:12884264], guides corticospinal tract axon projection and terminal branching [PMID:21935948], supports neuronal survival and neurite outgrowth partly through homophilic mechanisms [PMID:21817151], and maintains blood-brain barrier integrity in endothelial cells through Notch-dependent regulation of tight junctions [PMID:35584741].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** *(none)*
- **partners:** CHL1, PTPRA, NOTCH1, DTX1, ENHO
- **complexes:** CHL1–NB-3–PTPα signaling complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | Medium | The mouse NB-3 (CNTN6) gene consists of 23 exons spanning >130 kb, with a 1.2 kb upstream fragment sufficient for basal promoter activity. An alternative splice isoform lacking residues 62–78 (part of the first Ig-like domain) was identified. NB-3 mRNA expression is developmentally regulated: increasing postnatally in cerebellum to adulthood, while declining in cerebrum after P7. | PMID:10717476 | Gene |
| 2003 | High | NB-3 (CNTN6) is required for normal motor coordination in mice. NB-3-deficient mice show impaired motor learning on rotarod, and dysfunction in equilibrium and vestibular function, despite normal brain architecture, establishing an in vivo functional role in cerebellar-dependent motor function. | PMID:12884264 | Journal of neurobiology |
| 2004 | Medium | NB-3 (CNTN6) acts as a functional ligand of Notch1 and triggers nuclear translocation of the Notch intracellular domain (NICD), promoting oligodendrogliogenesis from progenitor cells and differentiation of oligodendrocyte precursor cells via Deltex1. NB-3 also increases myelin-associated glycoprotein transcripts in primary oligodendrocytes. | PMID:15082708 | The Journal of biological chemistry |
| 2007 | High | NB-3 (CNTN6) directly associates with CHL1 (Close Homolog of L1), enhancing CHL1's cell surface expression. Both CHL1 and NB-3 interact with protein tyrosine phosphatase alpha (PTPα) and regulate its activity. This signaling complex mediates proper apical dendrite orientation of deep layer pyramidal neurons in the developing visual cortex. | PMID:18046458 | The EMBO journal |
| 2009 | High | NB-3 (CNTN6) is localized presynaptically at glutamatergic synapses between parallel fibers and Purkinje cells (co-localizing with VGLUT1, apposed to mGluR1α). NB-3 deficiency reduces the density of parallel fiber synaptic terminals and increases caspase-dependent cell death in the developing cerebellum, establishing a role in synapse formation. | PMID:19672956 | Developmental neurobiology |
| 2010 | Medium | NB-3 (CNTN6) is localized to presynaptic glutamatergic (but not GABAergic) terminals in the hippocampal formation. NB-3 deficiency selectively reduces the density of VGLUT1- and VGLUT2-positive puncta by ~20–30% in regions of high NB-3 expression, without affecting VGAT-positive inhibitory synapses, establishing a selective role in excitatory synapse formation. | PMID:20176085 | Neuroscience letters |
| 2011 | Medium | PTPα (receptor-like protein-tyrosine phosphatase alpha) regulates cell surface expression of NB-3 (CNTN6) by facilitating Golgi exit and stabilizing NB-3 at the plasma membrane. This effect requires the extracellular domain of PTPα but not its catalytic activity. PTPα knockout cortical neurons show reduced NB-3 at the cell surface. | PMID:21622556 | The Journal of biological chemistry |
| 2011 | Medium | NB-3 (CNTN6) as a substrate promotes neuronal survival and neurite outgrowth in vitro, partly through homophilic mechanisms. NB-3 deficiency renders neurons more susceptible to oxygen-glucose deprivation and leads to increased infarct volume after MCAO in vivo. | PMID:21817151 | Stroke |
| 2012 | Medium | NB-3 (CNTN6) is expressed in corticospinal tract (CST) axons and its loss delays both the normal projection of CST axons (from embryonic to postnatal stages) and their terminal branching into spinal gray matter, without ultimately preventing final trajectory completion by P21 (projection) or P45 (innervation area). | PMID:21935948 | The Journal of comparative neurology |
| 2014 | Medium | Adropin interacts with NB-3 (CNTN6) at the plasma membrane, identified by yeast two-hybrid screening and validated in vivo. This interaction promotes NB-3-induced Notch signaling activation and expression of Notch target genes. Adropin knockout mice phenocopy NB-3 knockout mice with decreased locomotor activity, impaired motor coordination, and defective synapse formation. | PMID:25074942 | The Journal of biological chemistry |
| 2018 | Medium | NB-3 (CNTN6) is induced in both serotonergic raphespinal tract (sRST) axons and scar-forming cells after spinal cord injury. Blocking NB-3 expression in either sRST axons or scar-forming cells promotes axonal regrowth past the glial scar, synapse reformation between sRST axons and motor neurons, and enhanced motor function, demonstrating that NB-3 induction in both cell types mediates inhibition of sRST axon regeneration. | PMID:30156464 | Journal of neurotrauma |
| 2022 | Medium | NB-3 (CNTN6) is expressed in brain microvascular endothelial cells (BMECs) and responds to hypoxia. Endothelial-specific conditional knockout of NB-3 increases blood-brain barrier (BBB) leakage and downregulates tight junction proteins in vivo. NB-3 regulates Notch signaling in endothelial cells; blocking Notch increases VEGF/VEGFR2 pathway activation under LPS/hypoxia. Overexpression or supplementation with NB-3 alleviates endothelial barrier injury. | PMID:35584741 | Experimental neurology |
| 2025 | Medium | The CNTN6 locus is involved in lumenization and radial glial cell fate determination during early human cortical development. CNTN6 variants alter radial glial cell proliferation and identity, and affect nuclear-cytoplasmic translocation of PAX6, a key forebrain transcription factor. CNTN6 partially functions through the Notch signaling pathway in early human brain development. | PMID:bio_10.1101_2025.10.09.681391 | bioRxiv |

## Citations

- PMID:10717476
- PMID:12884264
- PMID:15082708
- PMID:18046458
- PMID:19672956
- PMID:20176085
- PMID:21622556
- PMID:21817151
- PMID:21935948
- PMID:25074942
- PMID:30156464
- PMID:35584741
- PMID:bio_10.1101_2025.10.09.681391
