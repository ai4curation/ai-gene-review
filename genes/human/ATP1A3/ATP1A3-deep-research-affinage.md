---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1A3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P13637
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 20
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP1A3 (human)

## Current model (mechanistic narrative)

ATP1A3 encodes the neuron-specific α3 catalytic subunit of the Na+/K+-ATPase, the active ion pump whose ouabain-sensitive ATPase activity maintains transmembrane Na+/K+ gradients required for neuronal excitability, and its expression is restricted to neuronal tissue of the brain and spinal cord [PMID:28465228, PMID:24236096]. The pump assembles into cell-type-specific heteromeric complexes, pairing α3 with β1 in excitatory neurons and with β2 in inhibitory interneurons [PMID:34161264]. Heterozygous and missense loss-of-function alleles cause a spectrum of dominant neurological disease — rapid-onset dystonia-parkinsonism (RDP/DYT12), alternating hemiplegia of childhood (AHC), and CAPOS — through several distinct biophysical lesions: reduction of catalytic ATPase activity [PMID:15260953, PMID:22842232, PMID:25656163, PMID:32653672], loss of Na+ affinity at the third (sodium-specific) ion-binding site via C-terminal perturbation [PMID:19351654, PMID:29305691], pathological cation leak of Na+ and protons [PMID:37043503], and temperature-dependent structural destabilization that triggers fever-induced surface loss of α3 [PMID:36462665]. The most severe alleles act through a biogenesis defect: misfolded nascent α3 is retained in the ER, undergoes ERAD, activates the unfolded protein response via eIF2α, exerts a dominant-negative effect on endogenous α1 distribution, and sensitizes cells to apoptosis, a phenotype reversible by the chemical chaperone 4-phenylbutyrate [PMID:31425744, PMID:33144327]. At the circuit level α3 dysfunction abolishes Na+/K+-ATPase-mediated afterhyperpolarization in motor neurons and dysregulates inhibitory transmission, producing hyperexcitability and dystonia [PMID:23652595, PMID:39533828], while complete loss is incompatible with normal respiratory rhythm and monoamine homeostasis [PMID:28465228]. Beyond ion transport, the α3 intracellular loop binds the RNA-binding proteins Eif4g1, Pabpc1, and Fmrp to restrain ribosomal S6 phosphorylation and protein synthesis under stress [PMID:38804677]. α3 dysfunction also impairs cardiac repolarization, causing short-QT and arrhythmic susceptibility [PMID:40029639]. Restoring wild-type α3 pump activity by AAV9 gene delivery rescues disease phenotypes in mutant mice, establishing reduced pump function as the proximate cause [PMID:33577387].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity, GO:0060089 molecular transducer activity, GO:0003723 RNA binding
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum, GO:0005794 Golgi apparatus, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-112316 Neuronal System, R-HSA-8953897 Cellular responses to stimuli, R-HSA-1643685 Disease
- **partners:** ATP1B1, ATP1B2, ATP1A1, EIF4G1, PABPC1, FMR1
- **complexes:** Na+/K+-ATPase (α3-β1 / α3-β2 heteromer)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Six missense mutations in ATP1A3 (encoding the Na+/K+-ATPase α3 subunit) were identified in rapid-onset dystonia-parkinsonism (RDP/DYT12) families; functional studies and structural analysis indicated these mutations impair enzyme activity or stability of the Na+/K+ pump. | PMID:15260953 | Neuron |
| 2012 | High | De novo nonsynonymous ATP1A3 mutations in alternating hemiplegia of childhood (AHC) cause consistent reductions in ATPase activity without affecting protein expression level, distinguishing them mechanistically from RDP mutations which impair enzyme activity or stability. | PMID:22842232 | Nature genetics |
| 2009 | High | An in-frame C-terminal insertion mutation in ATP1A3 causes RDP by drastically reducing Na+ affinity at the third Na+ binding site, without defects in protein biogenesis or plasma membrane targeting; structural modelling demonstrated the C-terminus interacts with the third Na+ binding site to stabilize E1/E2 conformations. | PMID:19351654 | Human molecular genetics |
| 2015 | Medium | Novel ATP1A3 mutations (p.Gly358Val and p.Ile363Asn) localizing to the P domain result in significant reduction of Na,K-ATPase activity in vitro; ATP1A3 immunofluorescence in human brain tissue is prominently associated with interneurons in the cortex. | PMID:25656163 | Epilepsia |
| 2013 | High | In Atp1a3 heterozygous knockout mice, the α3 subunit is concentrated presynaptically at Purkinje cell soma (co-localizing with VGAT), and loss of one Atp1a3 allele enhances inhibitory neurotransmission at molecular-layer interneuron–Purkinje cell synapses via a presynaptic mechanism, leading to increased dystonia symptoms after cerebellar kainate injection. | PMID:23652595 | The Journal of physiology |
| 2019 | Medium | ATP1A3 mutations causing severe phenotypes (microcephaly, brain atrophy) produce protein misfolding during biosynthesis, resulting in impaired trafficking of the α3β complex from ER through Golgi to plasma membrane; additionally, exogenous mutant α3 competes with endogenous α1 such that their total is constant, predicting variable ratios of normal to mutant protein in patients. | PMID:31425744 | Neurobiology of disease |
| 2020 | High | Severe ATP1A3 mutations (e.g., L924P) cause greater ER retention of nascent α3, more ER-associated degradation (ERAD), larger perturbation of Na,K-ATPase subunit subcellular distribution, greater eIF2α inactivation (unfolded protein response), altered distribution of endogenous α1 (dominant-negative-like effect), and pro-apoptotic sensitization via reduced BAD phosphorylation; the pharmacological corrector 4-phenylbutyrate reduces L924P ER retention and restores morphology. | PMID:33144327 | The Journal of biological chemistry |
| 2018 | High | The CAPOS mutation p.Glu818Lys in ATP1A3 specifically affects sodium binding to and release from the third (sodium-specific) ion-binding site of the pump, as demonstrated by in vitro electrophysiological studies; molecular dynamics simulations confirm structural perturbation of the C-terminal region. | PMID:29305691 | Human genetics |
| 2021 | High | ATP1A3 is expressed in fetal cortical subplate excitatory neurons and postnatal inhibitory neurons (including parvalbumin interneurons); the Na+/K+-ATPase pump complex forms cell-type-specific α-β isoform combinations: α3-β1 in excitatory neurons and α3-β2 in inhibitory neurons, as shown by single-cell RNA sequencing of ~125,000 fetal cortical cells. | PMID:34161264 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | High | The p.Arg756His mutation in ATP1A3 reduces protein turnover rate and Na+ affinity and increases K+ affinity; at 39°C (fever), α3 protein level drops due to internalization from the cell surface and lysosomal/endosomal routing, without loss of β subunit; recovery requires new protein synthesis; heating in vitro causes activity loss 20-30-fold faster than wildtype, demonstrating temperature-dependent structural destabilization. Arg756 normally forms hydrogen bonds anchoring four linearly distant structural regions. | PMID:36462665 | The Journal of biological chemistry |
| 2020 | High | Twelve RDP and AHC-specific ATP1A3 mutations expressed in HEK cells and Xenopus oocytes all showed functional impairment (lower cell survival and reduced pump current), but no difference in extent of impairment or expression level was found between RDP and AHC phenotypes, indicating that pump dysfunction magnitude alone does not determine disease severity. | PMID:32653672 | Neurobiology of disease |
| 2017 | High | Complete knockout of Atp1a3 (Atp1a3-/-) in mice results in perinatal seizures, failure of effective breathing, and death; knockout brains show elevated c-Fos expression in multiple regions (with unique cerebellar distribution) and higher dopamine and noradrenaline contents; brainstem preparations show abnormal respiratory rhythms, demonstrating α3 is required for normal respiratory rhythm generation and monoamine homeostasis. | PMID:28465228 | Brain research |
| 2023 | High | The recurrent ATP1A3 p.Pro775Leu variant uniquely causes leakage of sodium ions and protons into the cell (cation leak), associated with impaired sodium binding/occlusion kinetics favouring states with fewer bound ions, producing a mild spasticity/intellectual disability phenotype distinct from other ATP1A3-related syndromes. | PMID:37043503 | Brain : a journal of neurology |
| 2024 | Medium | The intracellular loop (ICL) of ATP1A3 interacts with RNA-binding proteins Eif4g (Eif4g1), Pabpc1, and Fmrp (Fmr1) in mouse Neuro2a cells; siRNA depletion of Atp1a3 or expression of p.R756C ATP1A3-ICL causes excessive phosphorylation of ribosomal protein S6 and increased susceptibility to heat stress; patient iPSC-derived neurons with p.R756C showed reduced calcium influx in response to ATP stimulation. | PMID:38804677 | Disease models & mechanisms |
| 2025 | High | In Atp1a3 mutant mice (D801N), motor neurons exhibit loss of Na+/K+-ATPase-mediated afterhyperpolarization and impaired intracellular sodium extrusion, resulting in reduced responsiveness of the spinal motor network to activity-dependent sodium rises and a hyperexcitable motor phenotype compatible with dystonia. | PMID:39533828 | Brain : a journal of neurology |
| 2021 | Medium | AAV9-mediated delivery of human ATP1A3 under the Synapsin promoter into Atp1a3 D801N mutant mice increased ouabain-sensitive ATPase activity in brain regions, reduced inducible hemiplegia spells, improved balance beam performance, and prolonged survival, demonstrating that supplementing wild-type α3 pump activity can rescue disease phenotypes. | PMID:33577387 | Human gene therapy |
| 2013 | Medium | Platelets and fibroblasts from AHC patients with ATP1A3 mutations (D801N or E815K) show lysosomal granule structural and functional abnormalities (CD63+ granule defects) and significantly increased activated cathepsin B levels, leading to enhanced intrinsic apoptosis. | PMID:23681173 | Journal of proteomics |
| 2025 | High | In iPSC-derived cardiomyocytes from D801N ATP1A3 patients, the D801N variant shortens action potential duration, increases mean diastolic potential, and causes delayed afterdepolarizations compared to controls, consistent with short QT interval and arrhythmic susceptibility observed clinically; the D801N variant and other short-QT-associated variants localize to the potassium-binding domain of ATP1A3. | PMID:40029639 | JAMA pediatrics |
| 2016 | Medium | The ATP1A3 G316S mutation modelled in C. elegans eat-6 (orthologue of ATP1A3) via CRISPR/Cas9 knock-in causes dominant loss-of-function at the neuromuscular junction: decreased pharyngeal pumping rate and hypersensitivity to aldicarb (acetylcholinesterase inhibitor), demonstrating impaired neuromuscular function. | PMID:27936181 | PloS one |
| 2013 | Medium | The porcine ATP1A3 promoter drives expression specifically in embryonic brain and spinal cord neurons in transgenic zebrafish, confirming neuron-specific transcriptional activity; ATP1A3 mRNA expression is confined to neuronal tissue with expression detectable in embryonic porcine brain from 60 days of gestation. | PMID:24236096 | PloS one |

## Citations

- PMID:15260953
- PMID:19351654
- PMID:22842232
- PMID:23652595
- PMID:23681173
- PMID:24236096
- PMID:25656163
- PMID:27936181
- PMID:28465228
- PMID:29305691
- PMID:31425744
- PMID:32653672
- PMID:33144327
- PMID:33577387
- PMID:34161264
- PMID:36462665
- PMID:37043503
- PMID:38804677
- PMID:39533828
- PMID:40029639
