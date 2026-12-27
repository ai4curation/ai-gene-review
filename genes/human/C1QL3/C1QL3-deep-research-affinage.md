---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/C1QL3
affinage_run_date: 2026-06-09T22:02:45
uniprot_accession: Q5VWW1
self_evaluation_pairwise: win
n_discoveries: 23
citation_count: 19
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for C1QL3 (human)

## Current model (mechanistic narrative)

C1QL3 (CTRP13) is a secreted, disulfide-linked oligomeric gC1q-domain protein with two distinct functional arenas: a synaptic organizer in the CNS and a metabolic/vascular regulator in peripheral tissues [PMID:21378161, PMID:27478018]. In neurons, C1QL3 is secreted and binds the adhesion-class GPCR BAI3/ADGRB3, and acts in an activity-dependent manner to support excitatory synapse density; its loss reduces synapse number and produces fear-memory and other behavioral deficits [PMID:27478018]. C1QL3 additionally forms a trans-synaptic adhesion complex with the neuronal pentraxins NPTX1 and NPTXR in co-expressing excitatory neurons, and localizes between pre- and postsynaptic markers at hippocampal mossy fiber synapses [PMID:33337553, PMID:41959109]. This synaptic function extends across circuits, maintaining excitatory synapses in the suprachiasmatic nucleus to support circadian behavior and in the basolateral amygdala, where C1QL3 controls morphine-withdrawal aversion memories through ubiquitination-mediated turnover of PSD95 [PMID:28553739, PMID:38772224]. In peripheral tissues, recombinant CTRP13 promotes glucose uptake in adipocytes, myotubes, and hepatocytes by activating AMPK signaling and ameliorates lipid-induced insulin resistance by suppressing JNK stress signaling and repressing gluconeogenic gene expression [PMID:21378161]. CTRP13 confers broad vasoprotection through several effector axes: activation of CaMKKβ/AMPK, AMPK/Nrf2/ARE, and PKA–PPARα–GCH1/BH4–eNOS signaling, protein-level stabilization of NAMPT1 and autophagy-lysosomal degradation of CD36, and suppression of ferroptosis via GCH1/BH4 and AMPK/KLF4 pathways [PMID:32554851, PMID:34338573, PMID:31676569, PMID:32966772, PMID:30222079, PMID:39541845]. Paradoxically, constitutive loss of CTRP13 in mice improves systemic metabolism, identifying it as a context-dependent negative metabolic regulator [PMID:37844630].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism, R-HSA-112316 Neuronal System, R-HSA-1500931 Cell-Cell communication
- **partners:** ADGRB3, NPTX1, NPTXR, C1QL2
- **complexes:** C1QL3–BAI3/ADGRB3–NPTX1–NPTXR trans-synaptic adhesion complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | Medium | CTRP13 is secreted as a disulfide-linked oligomeric protein, and when co-expressed with CTRP10 forms heteromeric complexes via a mechanism that does not involve conserved N-terminal Cys residues. | PMID:21378161 | The Journal of biological chemistry |
| 2011 | High | CTRP13 (CTRP13/C1QL3) promotes glucose uptake in adipocytes, myotubes, and hepatocytes via activation of the AMPK signaling pathway, as demonstrated using purified recombinant protein. | PMID:21378161 | The Journal of biological chemistry |
| 2011 | High | CTRP13 ameliorates lipid-induced insulin resistance in hepatocytes by suppressing SAPK/JNK stress signaling, and reduces hepatocyte glucose output by inhibiting mRNA expression of gluconeogenic enzymes glucose-6-phosphatase and cytosolic phosphoenolpyruvate carboxykinase. | PMID:21378161 | The Journal of biological chemistry |
| 2013 | Medium | Central (intracerebroventricular) administration of recombinant CTRP13 suppressed food intake and reduced body weight in mice, establishing C1QL3 as an anorexigenic factor in the brain. | PMID:23638159 | PloS one |
| 2013 | Medium | CTRP13 and the orexigenic neuropeptide AgRP reciprocally regulate each other's expression in the hypothalamus: central CTRP13 delivery suppressed Agrp expression, while AgRP delivery increased Ctrp13 expression, suggesting a hypothalamic feedback loop. | PMID:23638159 | PloS one |
| 2016 | High | C1QL3 expression in neurons is activity-dependent and supports excitatory synapse density in cultured neurons; C1QL3-deficient mice have fewer excitatory synapses and exhibit impaired fear memories and other behavioral abnormalities. | PMID:27478018 | Neuron |
| 2016 | High | C1QL3 is a secreted neuronal protein that binds to BAI3 (ADGRB3), an adhesion-class GPCR, and C1QL3 expression in basolateral amygdala neurons projecting to the medial prefrontal cortex is required for formation/maintenance of those efferent synapses. | PMID:27478018 | Neuron |
| 2017 | Medium | C1QL3 is robustly expressed in the suprachiasmatic nucleus (SCN); C1ql3 knockout mice have reduced density of excitatory synapses in the SCN and exhibit disrupted circadian behavior including less consolidated activity and period lengthening after a phase-delaying light pulse. | PMID:28553739 | Journal of biological rhythms |
| 2018 | Medium | CTRP13 reduces CD36 protein levels in macrophages through autophagy-lysosome-dependent degradation at the post-transcriptional level, thereby reducing oxidized LDL uptake and foam-cell formation. | PMID:30222079 | FASEB journal |
| 2019 | Medium | CTRP13 preserves endothelial function in diabetes by increasing GTP cyclohydrolase 1 (GCH1) expression and tetrahydrobiopterin (BH4) levels to ameliorate eNOS coupling; mechanistically, CTRP13 rescues high-glucose-induced inhibition of PKA activity, and increased PKA activity enhances phosphorylation of PPARα and its recruitment to the GCH1 promoter, activating GCH1 transcription. | PMID:31676569 | Diabetes |
| 2019 | Medium | CTRP13 attenuates vascular calcification by repressing phosphorylation of tristetraprolin (TTP), thereby activating TTP, which binds the 3'UTR of Runx2 mRNA and accelerates Runx2 mRNA destabilization and degradation in vascular smooth muscle cells. | PMID:31145871 | FASEB journal |
| 2020 | Medium | CTRP13 protects rat liver sinusoidal endothelial cells from high-glucose-induced injury by activating the CaMKKβ/AMPK pathway, reducing laminin and caveolin-1 expression; inhibition of CaMKKβ or AMPK abolished the protective effects. | PMID:32554851 | Aging |
| 2020 | Medium | CTRP13 mitigates abdominal aortic aneurysm formation; mechanistically, CTRP13 stabilizes NAMPT1 protein by reducing its ubiquitination-proteasome-dependent degradation, and NAMPT1 knockdown blocks the beneficial effects of CTRP13 on vascular inflammation and smooth muscle cell apoptosis. | PMID:32966772 | Molecular therapy |
| 2021 | Medium | C1QL3 mediates a novel cell-cell adhesion complex involving ADGRB3 (BAI3) and two neuronal pentraxins, NPTX1 and NPTXR, as identified by an in vivo interactome study; C1ql3, Nptx1, and Nptxr are highly co-expressed in the same excitatory neurons. | PMID:33337553 | FASEB journal |
| 2021 | Medium | CTRP13 protects cardiomyocytes from hypoxia/reoxygenation injury via the AMPK/Nrf2/ARE signaling pathway; AMPK inhibition reversed CTRP13-mediated Nrf2/ARE activation, and Nrf2 silencing reversed CTRP13's protective effects against oxidative stress and apoptosis. | PMID:34338573 | Cell transplantation |
| 2023 | High | Loss of CTRP13 in mice improves systemic metabolism (reduced body weight, improved glucose tolerance, insulin sensitivity, and triglyceride clearance), reduced hepatic glucose output, lower inflammatory profile in visceral fat and liver, and suppressed lipid synthesis with enhanced lipid catabolism gene expression, suggesting CTRP13 is a negative metabolic regulator. | PMID:37844630 | Molecular metabolism |
| 2024 | Medium | C1QL3 is required for formation of chronic morphine withdrawal memories in the basolateral amygdala (BLA); C1QL3 colocalizes with BAI3 in the BLA, and downregulation of C1QL3 in the BLA reduces conditioned place aversion scores; C1QL3 modulates ubiquitination-mediated degradation of PSD95, resulting in decreased PSD95 protein levels as a downstream effector. | PMID:38772224 | Biochemical and biophysical research communications |
| 2024 | Medium | C1ql3 knockout in rats disrupts neuronal integrity (reduced dendritic arbors and spine density), alters microglial activation (increased ramified microglia, decreased hypertrophic microglia, increased amoeboid microglia and Arg-1 expression after LPS), and impairs short working memory with hyperactive behavior. | PMID:38379452 | Animal models and experimental medicine |
| 2024 | Medium | CTRP13 inhibits ferroptosis of endothelial cells via the GCH1/BH4 signaling pathway, upregulating GPX4 and downregulating ACSL4; silencing GCH1 or inhibiting BH4 abolished the protective effects of CTRP13. | PMID:39541845 | International immunopharmacology |
| 2024 | Low | CTRP13 prevents HUVEC ferroptosis induced by ox-LDL via the AMPK/KLF4 pathway, reducing ROS overproduction and mitochondrial dysfunction; CTRP13 increased p-AMPK/AMPK and decreased KLF4 expression. | PMID:38273650 | Medical science monitor |
| 2024 | Medium | CTRP13 reduces endothelial cell proliferation via AMPK (specifically alpha-2 AMPK), reduces cell cycle progression, increases p53 phosphorylation and p21 expression, and reduces Rb phosphorylation; these effects depended on alpha-2 AMPK as shown by adenoviral dominant-negative and wild-type AMPK overexpression. | PMID:39120321 | Cells |
| 2025 | Medium | Brain-wide light-sheet microscopy using a novel C1ql3-2HA epitope-tagged knock-in mouse revealed an expanded neuroanatomical map of endogenous C1QL3 expression in cortical and subcortical regions and the retina; super-resolution STED microscopy localized C1QL3-2HA to hippocampal mossy fiber synapses positioned between pre- and post-synaptic markers; native PAGE determined the endogenous oligomeric state of C1QL3. | PMID:41959109 | bioRxiv |
| 2025 | Medium | Conditional deletion of C1ql3 from neurons specifically in the prefrontal cortex of adult mice was not sufficient to impair attentional set-shifting behavior, indicating C1ql3's role in cognitive flexibility requires expression in other brain circuits and/or neurodevelopmental processes. | PMID:40541605 | Neuroscience letters |

## Citations

- PMID:21378161
- PMID:23638159
- PMID:27478018
- PMID:28553739
- PMID:30222079
- PMID:31145871
- PMID:31676569
- PMID:32554851
- PMID:32966772
- PMID:33337553
- PMID:34338573
- PMID:37844630
- PMID:38273650
- PMID:38379452
- PMID:38772224
- PMID:39120321
- PMID:39541845
- PMID:40541605
- PMID:41959109
