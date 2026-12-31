---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/HCRTR1
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: O43613
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 23
citation_count: 23
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for HCRTR1 (human)

## Current model (mechanistic narrative)

HCRTR1 (OX1R) is a Gq-coupled G protein-coupled receptor for orexin-A that transduces ligand binding into divergent signaling outputs controlling neuronal excitability, cell survival, autophagy, and behavior [PMID:18198212, PMID:33515654]. Canonical Gq signaling drives an IP3/intracellular Ca2+/PKC cascade that modulates ion channels in spinal ventral horn neurons, potentiating glycine currents [PMID:33515654] and, together with OX2R via a Ca2+-independent PKC route, suppressing GABA currents [PMID:34134956]. In parallel, OX1R executes a non-canonical, phospholipase C-independent death pathway: freed Gq βγ activates Src, which phosphorylates an ITIM at Y358 and an ITSM at Y83 in the receptor's intracellular regions, recruiting SHP-2 to trigger cytochrome c release and caspase-3/7 activation in cancer cells [PMID:18198212, PMID:19661287, PMID:21627633]. Beyond these, OX1R engages PI3K/AKT, MAPK/ERK, and mTOR/p70S6K1 cascades to control cell survival, autophagy, and steroidogenesis—protecting hepatocytes and neurons from apoptosis [PMID:24807827, PMID:33212156], suppressing autophagy to promote cortisol secretion in adrenocortical cells [PMID:37572990], and limiting inflammatory NF-κB signaling [PMID:34358627, PMID:30251681]. OX1R forms constitutive heterodimers with GHSR1a and APJ that reshape its G protein coupling and trafficking [PMID:30065627, PMID:31668922]. In the CNS, OX1R signaling in defined nuclei contributes to behavioral despair [PMID:21377495], VTA dopamine neuron excitability and associated anxiety/addiction phenotypes [PMID:bio_10.1101_2025.02.14.638329, PMID:bio_10.1101_2024.09.07.609774], and cardiorespiratory regulation [PMID:19995618, PMID:41369031]. α-Synuclein binds OX1R directly and promotes its proteasomal and lysosomal degradation, linking receptor turnover to orexin neuron dysfunction [PMID:36689149].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0001618 virus receptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death, R-HSA-9612973 Autophagy, R-HSA-112316 Neuronal System
- **partners:** SHP-2, SRC, GHSR1A, APJ, SNCA
- **complexes:** GHSR1a-OX1R heterodimer, APJ-OX1R heterodimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | High | OX1R contains an immunoreceptor tyrosine-based inhibitory motif (ITIM) at Y358 that drives apoptosis in cancer cells. Orexin-induced apoptosis requires Gq protein coupling but is independent of phospholipase C activation; instead, Y358 phosphorylation recruits SHP-2 phosphatase. Mutation of Y358 to F abolished ITIM tyrosine phosphorylation, SHP-2 recruitment, and apoptosis, but not inositol phosphate formation or calcium signaling. | PMID:18198212 | FASEB journal |
| 2009 | High | OX1R also contains a functional immunoreceptor tyrosine-based switch motif (ITSM) at Y83 in the first intracellular loop that is mandatory for OX1R-mediated apoptosis. Mutation of Y83 to F abolished ITSM phosphorylation, SHP-2 recruitment, and apoptosis, without altering Gq-mediated inositol phosphate formation or calcium transients. A structural model showed ITSM and ITIM phosphotyrosines are spatially compatible with simultaneous interaction with both SH2 domains of SHP-2. | PMID:19661287 | FASEB journal |
| 2012 | Medium | OX1R drives apoptosis in colon cancer cells through a Gq protein-dependent but phospholipase C-independent mechanism: the freed Gq βγ dimer stimulates Src-tyrosine kinase, which phosphorylates the ITIM motifs in OX1R, leading to SHP-2 recruitment and activation, followed by cytochrome c release and caspase-3/7 activation. | PMID:21627633 | British journal of pharmacology |
| 2018 | Medium | GHSR1a (ghrelin receptor) and OX1R form constitutive heterodimers, demonstrated by BRET, FRET, and co-immunoprecipitation. A peptide mimicking the 5th transmembrane domain of OX1R impaired heterodimer formation. In GHSR1a/OX1R heterodimer-expressing cells, ghrelin (but not orexin-A) shifted signaling from Gαq to Gαs, increasing cAMP and CREB reporter activity compared to GHSR1a alone. | PMID:30065627 | Frontiers in molecular neuroscience |
| 2019 | Medium | APJ (apelin receptor) and OX1R form a constitutive GPCR heterodimer. Both receptors co-internalize upon stimulation with their respective agonists (apelin-13 or orexin-A). In vitro transmembrane peptide interference experiments using BRET and immunostaining identified TM4 and TM5 of APJ as the interaction interface of the APJ-OX1R heterodimer; co-internalization was disrupted by these peptides. | PMID:31668922 | Biochemical and biophysical research communications |
| 2015 | Low | Computational modeling of OX1R using the OX2R crystal structure as template revealed two alternative binding modes for orexin-A peptide (C-terminus in binding pocket near Tyr6.48 and Gln3.32), differing by ~100° peptide rotation, both consistent with prior site-directed mutagenesis data. | PMID:25957175 | BMC structural biology |
| 2014 | Medium | Orexin-A protects rat hepatocytes from apoptosis via the OX1R/PI3K/AKT signaling pathway, inducing phosphorylation of FoxO1 and mTORC1. OX1R antagonist SB334867, AKT antagonist, FoxO1 inhibitor, and mTORC1 inhibitor each blocked these effects. | PMID:24807827 | International journal of molecular medicine |
| 2016 | Medium | Orexin-A promotes glutamate (Glu) uptake in astrocytes under anoxia/hypoglycemic conditions via OX1R, upregulating GLT-1 expression through a PKCα/ERK1/2 signaling cascade. OX1R antagonist reversed these effects; PKCα or ERK1/2 inhibitors constrained GLT-1 expression; GLT-1 overexpression rescued cells from the inhibitor-induced apoptosis. | PMID:27837432 | Molecular and cellular biochemistry |
| 2020 | Medium | Orexin-A exerts neuroprotective effects in cerebral ischemia-reperfusion injury by suppressing over-activated autophagy through the OX1R-mediated MAPK/ERK/mTOR pathway, reducing neuronal apoptosis. OX1R was identified as the mediating receptor based on pathway protein levels (p-ERK1/2, p-mTOR, LC3B, Beclin-1, p62) in MCAO rats and OGD/R cells. | PMID:33212156 | Cellular signalling |
| 2021 | Medium | Orexin-A alleviates astrocytic apoptosis and inflammation in cerebral ischemia/reperfusion injury by inhibiting OX1R-mediated NF-κB and MAPK/ERK and MAPK/p38 signaling pathways, including suppression of nuclear translocation of NF-κB p65 and upregulation of Bcl-2/Bax ratio. | PMID:34358627 | Biochimica et biophysica acta. Molecular basis of disease |
| 2021 | High | Orexin-A potentiates glycine currents in spinal cord ventral horn neurons by activating OX1R via an IP3/intracellular Ca2+/PKC-dependent signaling pathway. Extracellular Ca2+ removal did not block the effect; chelation of intracellular Ca2+ with BAPTA or blockade of IP3 receptors (heparin, Xe-C) abolished it; PKC inhibitor (Bis-IV) nullified the effect; PKC activator (PMA) occluded the orexin-A effect. | PMID:33515654 | Brain research bulletin |
| 2021 | High | Orexin-A inhibits GABA currents in spinal cord ventral horn neurons by activating both OX1R and OX2R via a Ca2+-independent PKC signaling pathway. Simultaneous blockade of OX1R and OX2R completely abolished the suppressive effect; separate blockade partially relieved it. PKC inhibitor (Bis-IV) abolished the effect; PKC activator (PMA) occluded it; Rp-cAMP (PKA inhibitor) did not affect it; Ca2+ chelation did not significantly change the effect. | PMID:34134956 | Journal of Southern Medical University |
| 2018 | Medium | Orexin-A exerts neuroprotective effects on MPTP-treated parkinsonian mice via OX1R, increasing BDNF protein in dopaminergic neurons. The protective effects were blocked by OX1R antagonist SB334867. In SH-SY5Y cells, orexin-A induced BDNF upregulation via OX1R through PI3K and PKC signaling pathways. | PMID:30524223 | Frontiers in neuroscience |
| 2023 | Medium | α-Synuclein physically interacts with OX1R and promotes OX1R degradation through both proteasomal and lysosomal pathways. Overexpression of α-Synuclein downregulated OX1R-mediated signaling and damaged orexin neurons. In vivo injection of α-Synuclein into the lateral hypothalamic area damaged orexin neurons and induced RBD-like sleep patterns. | PMID:36689149 | Neuromolecular medicine |
| 2023 | Medium | Orexin-A/OX1R activates the mTOR/p70S6K1 pathway to inhibit autophagy in adrenocortical cells (H295R and Y-1), and this autophagy suppression promotes cortisol secretion by increasing expression of 3β-hydroxysteroid dehydrogenase/isomerase. | PMID:37572990 | Biochimica et biophysica acta. Molecular basis of disease |
| 2021 | Medium | Cannabidiol (CBD) acts as a selective antagonist at OX1R (Ki ~1.58 μM) with no significant binding at OX2R. In vitro functional assays (intracellular calcium imaging and mobilization) confirmed CBD antagonism at OX1R. Molecular docking rationalized the OX1R subtype selectivity at the molecular level. | PMID:34439801 | Biomolecules |
| 2009 | Medium | OX1R in the rostral medullary raphe contributes to the hypercapnic chemoreflex specifically during wakefulness in the dark (active) period in rats. Focal OX1R antagonism by microdialysis of SB-334867 into the rostral medullary raphe caused a 16% reduction in CO2-induced hyperventilation during wakefulness in the dark period, with no effect during NREM sleep or in the light period. | PMID:19995618 | Respiratory physiology & neurobiology |
| 2011 | Medium | Hcrtr1 signaling specifically promotes depression-like behavioral despair: Hcrtr1-null mice showed significantly reduced behavioral despair in forced swim and tail suspension tests, and wild-type mice treated with OX1R antagonist SB-334867 recapitulated this effect. No anxiety-like behavior difference was noted with hcrtr1 deletion, in contrast to hcrtr2-null mice which showed increased behavioral despair. | PMID:21377495 | Behavioural brain research |
| 2018 | Medium | OX1R is ectopically expressed in ulcerative colitis-affected colonic epithelium and mediates the anti-inflammatory effect of orexin-A. Injection of orexin-A improved inflammatory symptoms in two colitis murine models, while an inactive orexin-A analog, OX1R-specific antagonist SB-408124, or treatment of OX1R knockout mice with orexin-A had no protective effect. Orexin-A decreased pro-inflammatory cytokines in immune cells, particularly T-cells, and inhibited canonical NF-κB activation. | PMID:30251681 | Biochimica et biophysica acta. Molecular basis of disease |
| 2025 | Medium | OX1R-specific loss in dopaminergic VTA neurons (DA-Ox1R-KO mice) abolished the excitatory response of DA VTA cells to OXA (orexin-A), demonstrating that OXA enhances DA VTA neuronal excitability specifically through OX1R. DA-Ox1R-KO mice displayed anxiety-like behavior and context-dependent hyperactivity, placing OX1R signaling in DA neurons upstream of these behavioral outputs. | PMID:bio_10.1101_2025.02.14.638329 | bioRxiv |
| 2024 | Medium | Optical stimulation of lateral hypothalamic orexin/dynorphin (LH-ox/dyn) inputs in the VTA activates DA VTA neurons via Ox1R signaling. The diverse firing responses of VTA DA neurons to LH optical stimulation were blocked by Ox1R antagonism (alongside KOR blockade), and projection-specific effects were observed: LH ox/dyn input inhibited BLA-projecting DA neurons (dynorphin predominating via KOR) and bidirectionally modulated nucleus accumbens-projecting DA neurons sensitive to both Ox1R and KOR. | PMID:bio_10.1101_2024.08.01.606179 | bioRxiv |
| 2025 | Medium | OX1R in the paraventricular nucleus (PVN) contributes to SF-induced aggravation of myocardial ischemia-reperfusion injury via sympathetic hyperactivation. PVN OX1R expression was upregulated by sleep fragmentation. Pharmacological blockade of OX1R in the PVN with SB-334867 (stereotaxic injection) significantly ameliorated cardiac dysfunction, reduced infarct size, and suppressed sympathetic hyperactivity. | PMID:41369031 | Annals of medicine |
| 2024 | Medium | CRF neuron-specific deletion of HcrtR1 (OX1R) significantly reduced alcohol intake in mice, with sex-specific effects on BNST excitability during protracted withdrawal. These genetic epistasis experiments place HcrtR1 signaling in CRF neurons upstream of excessive alcohol consumption behavior. | PMID:bio_10.1101_2024.09.07.609774 | bioRxiv |

## Citations

- PMID:18198212
- PMID:19661287
- PMID:19995618
- PMID:21377495
- PMID:21627633
- PMID:24807827
- PMID:25957175
- PMID:27837432
- PMID:30065627
- PMID:30251681
- PMID:30524223
- PMID:31668922
- PMID:33212156
- PMID:33515654
- PMID:34134956
- PMID:34358627
- PMID:34439801
- PMID:36689149
- PMID:37572990
- PMID:41369031
- PMID:bio_10.1101_2024.08.01.606179
- PMID:bio_10.1101_2024.09.07.609774
- PMID:bio_10.1101_2025.02.14.638329
