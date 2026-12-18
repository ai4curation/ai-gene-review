---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1A2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P50993
self_evaluation_pairwise: win
faith_pct: 85.71428571428571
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

# Affinage mechanistic annotation for ATP1A2 (human)

## Current model (mechanistic narrative)

ATP1A2 encodes the α2 catalytic subunit of the Na+/K+-ATPase, an ion pump whose function in the central nervous system supports clearance of extracellular K+ and neurotransmitters and thereby constrains neural excitability [PMID:12805306, PMID:23838748]. Heterozygous loss-of-function mutations cause familial hemiplegic migraine type 2 (FHM2) through haploinsufficiency: a single inactivated allele is sufficient to trigger pathology [PMID:12539047, PMID:16437583]. Distinct mutations impair pump function by distinct routes — defective plasma-membrane targeting (R908Q), temperature-sensitive protein instability (P979L), outright abolition of catalytic activity (G301R, G615R, C515Y), or altered voltage dependence and reduced extracellular K+ affinity (R1007W) — yet converge on reduced pump output [PMID:19372756, PMID:21398422, PMID:23838748, PMID:16437583, PMID:16110494]. The depth of biochemical impairment scales with clinical severity, with the most damaging variants producing intellectual disability, polymicrogyria, and early lethality [PMID:33880529, PMID:34384358]. In mouse models, reduced α2 activity lowers the threshold for cortical spreading depression and epileptiform activity, drives astrocyte Ca2+ hyperactivity during CSD, and produces region-specific synaptic abnormalities including enhanced dentate gyrus LTP and enlarged inhibitory currents in the amygdala that are abolished by hyperthermia — linking fever to symptomatic episodes [PMID:30446731, PMID:30922082, PMID:32237043, PMID:40465487]. Biallelic truncating loss in humans yields a lethal syndromic polymicrogyria with complete absence of brain ATP1A2 protein, establishing that the pump is essential for brain morphogenesis [PMID:31608932]. Beyond ion transport, ATP1A2 abundance is regulated by Parkin-dependent ubiquitylation, which modulates noradrenergic neuron pacemaking [PMID:30763678].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-112316 Neuronal System, R-HSA-1266738 Developmental Biology
- **partners:** PRKN
- **complexes:** Na+/K+-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | Loss-of-function mutations in ATP1A2 (encoding the Na+/K+ pump α2 subunit) cause familial hemiplegic migraine type 2 (FHM2) via haploinsufficiency; functional data demonstrated that a single allele loss of function is sufficient to trigger the pathogenic mechanism. | PMID:12539047 | Nature genetics |
| 2003 | High | Homozygous knockout of Atp1a2 in mice causes selective neuronal apoptosis in the amygdala and piriform cortex associated with high c-Fos expression (neural hyperactivity), and impaired re-uptake of glutamate and GABA into crude synaptosome fractions (P2 fraction), indicating the α2 subunit is critical for neurotransmitter clearance and regulation of neural activity in these regions. | PMID:12805306 | The Journal of neuroscience |
| 2009 | Medium | Certain FHM2 ATP1A2 mutations (R908Q) cause defective plasma membrane targeting rather than loss of catalytic activity; others (P979L) exhibit temperature-sensitive protein instability at 37°C but not 28°C, establishing plasma membrane mistargeting and protein instability as distinct pathophysiological mechanisms beyond simple loss of pump function. | PMID:19372756 | Channels (Austin, Tex.) |
| 2010 | Medium | The C. elegans ATP1A2 homolog EAT-6 (Na+/K+-ATPase α subunit) modulates presynaptic acetylcholine neurotransmission and is required for serotonin-mediated inhibition of ACh release; genetic epistasis placed EAT-6 in a pathway with EGL-30 Gαq, EGL-8 phospholipase C, and SLO-1 BK channel signaling; eat-6 is expressed in ventral cord ACh motor neurons and its loss increases synaptic vesicle number. | PMID:20442779 | PloS one |
| 2011 | Medium | The FHM2 ATP1A2 G301R mutation completely abolishes Na+/K+-ATPase function, confirmed in human cellular models at physiological temperature (37°C) by cell viability assays and Western blot; homology modeling placed G301 in a structurally critical position of the α2 subunit. | PMID:21398422 | Cephalalgia |
| 2013 | Medium | The FHM2 ATP1A2 R1007W mutation causes loss of function via reduced ion pumping activity with more profound voltage dependence and decreased apparent affinity for extracellular K+ at resting membrane potential voltages, a mechanism distinct from other FHM2 mutations, predicted to impair K+ clearance. | PMID:23838748 | Cephalalgia |
| 2018 | Medium | The FHM2 ATP1A2 G301R knock-in heterozygous mouse model (α2+/G301R) shows increased susceptibility to both cortical spreading depression (CSD) and epileptiform activity in vivo, establishing that reduced α2-Na+/K+-ATPase function in astrocytes lowers the threshold for CSD and seizure-like events. | PMID:30446731 | Scientific reports |
| 2018 | Medium | A novel ATP1A2 mutation causes hypokalaemic periodic paralysis with an anomalous inward leak current under hypokalaemic conditions and lower pump turnover rates under physiological K+ concentrations, demonstrating that α2-Na+/K+-ATPase dysfunction in skeletal muscle can produce depolarizing leak current sufficient to cause muscle inexcitability. | PMID:30423015 | Brain |
| 2018 | Medium | In Parkin-knockout mouse brain, ATP1A2 protein abundance is elevated (validated by quantitative immunoblot), and this is associated with altered electrophysiological properties of noradrenergic locus coeruleus neurons including accelerated pacemaker frequency and reduced slow afterhyperpolarization, suggesting Parkin-mediated ubiquitylation normally regulates ATP1A2 turnover and thereby modulates neuronal excitability. | PMID:30763678 | Neurobiology of disease |
| 2019 | Medium | FHM2 KI mice (W887R/+) with 50% reduced α2-NKA expression show abnormally increased long-term potentiation (LTP) in the dentate gyrus but normal LTP in the CA1 hippocampal area, demonstrating region-specific synaptic plasticity abnormalities attributable to reduced astrocytic K+ and glutamate clearance. | PMID:30922082 | Cephalalgia |
| 2020 | Medium | In Atp1a2+/- heterozygous mice during cortical spreading depression, astrocytic Ca2+ wave propagation speed and the percentage of astrocytes with elevated Ca2+ were greater than in wild-type, demonstrating that haploinsufficiency of the α2 subunit leads to astrocyte hyperactivity during CSD. | PMID:32237043 | FEBS open bio |
| 2021 | Medium | In vitro testing of 14 ATP1A2/A3 mutations in transfected COS-1 cells demonstrated impaired Na+/K+-ATPase pump activity (severe loss of function) for disease-associated variants; lack of cell survival in COS-1 correlated with the most severe clinical phenotypes including polymicrogyria and early lethality, establishing that severely impaired NKA pump function can disrupt brain morphogenesis. | PMID:33880529 | Brain |
| 2021 | Medium | ATP1A2 mutations causing FHM with intellectual disability (FHMEI: T378N, G615R, D718N) show more severe impairment of Na+/K+-ATPase biochemical activity than mutations causing pure FHM or FHM with epilepsy only; the ouabain-sensitive pump current of G615R was significantly reduced by whole-cell patch clamp, while G762S and R938P pump currents were comparable to wild-type, establishing a gradient of functional severity correlating with clinical phenotype. | PMID:34384358 | The journal of headache and pain |
| 2023 | Medium | ASO-mediated knockdown of Atp1a2 in astrocytes of SOD1*G93A mice significantly reduced SOD1 protein aggregation in vivo, but accelerated disease onset and shortened lifespan despite no systemic toxicity; transcriptomics revealed upregulation of glutamate receptor signaling and complement activation pathways, indicating that astrocytic α2-Na+/K+-ATPase participates in SOD1 aggregation regulation but its loss worsens ALS disease progression. | PMID:38015828 | PloS one |
| 2025 | Medium | In Atp1a2+/- heterozygous mice, inhibitory postsynaptic currents (IPSCs) in the basolateral amygdala were consistently larger than in wild-type while excitatory postsynaptic currents (EPSCs) were comparable, indicating enhanced inhibitory neurotransmission due to α2-NKA haploinsufficiency; hyperthermic stress abolished this enhanced inhibition, providing a mechanism by which fever triggers neurological episodes in ATP1A2-related disorders. | PMID:40465487 | Journal of neurophysiology |
| 2019 | Medium | Homozygous truncating ATP1A2 variants in humans cause a lethal syndromic polymicrogyria with complete absence of immunodetectable ATP1A2 protein in brain, establishing that biallelic loss of function of the α2-Na+/K+-ATPase is incompatible with normal brain morphogenesis and neonatal survival. | PMID:31608932 | Brain |
| 2006 | Medium | The ATP1A2 G615R mutation causes complete loss of Na+/K+-ATPase function, as demonstrated by cellular survival assays, establishing haploinsufficiency as the mechanism underlying the most severe FHM2 phenotypes including permanent mental retardation. | PMID:16437583 | Annals of neurology |
| 2005 | Medium | The ATP1A2 C515Y variant causes complete loss of Na+/K+-ATPase function comparable to known FHM mutations, as demonstrated by two-electrode voltage clamp in Xenopus oocytes and radiochemical ATPase activity measurements; by contrast, E174K showed no functional alteration in the same assays. | PMID:16110494 | Human mutation |
| 2018 | Low | ATP1A2 overexpression in prostate cancer cells inhibited cell proliferation, migration, invasion, and epithelial-mesenchymal transition (EMT), and suppressed the TGF-β/Smad signaling pathway; conversely, ATP1A2 knockdown activated TGF-β/Smad signaling, and the effects of knockdown were reversed by a TGF-β/Smad pathway inhibitor (LY364947), placing ATP1A2 upstream of the TGF-β/Smad axis. | PMID:35242641 | Translational andrology and urology |
| 2018 | Low | ATP1A2 knockdown (siRNA) in rat cardiomyocytes subjected to anoxia-reoxygenation injury significantly elevated apoptosis and expression of ER stress markers CHOP, GRP78, and caspase-12, indicating that α2-Na+/K+-ATPase protects cardiomyocytes from A/R injury by inhibiting ER stress-related apoptosis. | PMID:29394489 | Canadian journal of physiology and pharmacology |

## Citations

- PMID:12539047
- PMID:12805306
- PMID:16110494
- PMID:16437583
- PMID:19372756
- PMID:20442779
- PMID:21398422
- PMID:23838748
- PMID:29394489
- PMID:30423015
- PMID:30446731
- PMID:30763678
- PMID:30922082
- PMID:31608932
- PMID:32237043
- PMID:33880529
- PMID:34384358
- PMID:35242641
- PMID:38015828
- PMID:40465487
