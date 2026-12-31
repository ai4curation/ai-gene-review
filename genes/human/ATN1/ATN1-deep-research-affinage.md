---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATN1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54259
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 24
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATN1 (human)

## Current model (mechanistic narrative)

ATN1/atrophin-1 is a ubiquitously expressed nuclear protein whose polyglutamine-expanded form causes the neurodegenerative disorder dentatorubral-pallidoluysian atrophy (DRPLA) through a gain-of-toxic-function mechanism [PMID:7842016, PMID:41624332]. The protein carries a polyglutamine tract beginning at residue 484 flanked by proline-rich and arginine-glutamic acid (RE) dipeptide repeat motifs that organize its protein interactions [PMID:7842016]. Full-length atrophin-1 localizes predominantly to the nucleus, and a caspase-3 cleavage event near the N-terminus (at 106DSLDG110) liberates a polyQ-containing fragment that partitions between nucleus and cytoplasm [PMID:9361003, PMID:9705838]. Nuclear accumulation of the mutant protein is the principal driver of pathology: disrupting its nuclear export signal increases nuclear burden and worsens lifespan, locomotor, and neuropathological phenotypes in vivo [PMID:40263757]. Within the nucleus the expanded protein acts as a transcriptional regulator, producing histone H3 hypoacetylation, global transcriptional repression, and age-dependent downregulation of synaptic and CREB-dependent genes that drives neuronal dysfunction prior to overt cell loss [PMID:16407196, PMID:19039037]. Atrophin-1 engages defined partners through the regions surrounding its repeats — the RE-repeat protein RERE, which is recruited into nuclear aggregates by expanded polyQ [PMID:10814707]; WW-domain proteins including HECT-domain ubiquitin ligases [PMID:9647693]; IRSp53 via a proline-rich/SH3 contact diminished by polyQ expansion [PMID:10222779]; and GAPDH [PMID:8612237]. Expansion promotes transglutaminase-dependent aggregation, disulfide-linked and ubiquitinated cytoplasmic inclusions, and neuronal intranuclear inclusions [PMID:9462738, PMID:9735324, PMID:10381356]. Downstream, the mutant protein causes lysosomal/autophagic flux blockade and mitochondrial dysfunction with oxidative stress [PMID:20543566]. ASO-mediated knockdown of human ATN1 rescues behavioral and transcriptional phenotypes in a humanized DRPLA mouse model, confirming that lowering the mutant protein is sufficient to reverse pathology [PMID:41624332].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005635 nuclear envelope
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-5357801 Programmed Cell Death, R-HSA-9612973 Autophagy
- **partners:** RERE, IRSP53, GAPDH, WWP1, WWP2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | ATN1 (DRPLA gene) encodes a 1184-amino acid protein containing a polyglutamine tract starting at amino acid 484, along with a homo-proline track, two stretches of arginine-glutamic acid dipeptide repeats, and a stretch of alternating histidine residues. The gene is ubiquitously expressed as a single 4.5 kb transcript. | PMID:7842016 | Nature genetics |
| 1995 | High | The ATN1/DRPLA gene product is a ~190 kDa protein localized predominantly in neuronal cytoplasm in normal human brain; DRPLA patient brains contain a larger ~205 kDa protein corresponding to the expanded polyglutamine form. | PMID:7647802 | Nature genetics |
| 1996 | Medium | ATN1/atrophin-1 protein selectively interacts with GAPDH, an interaction mediated by the polyglutamine domain. | PMID:8612237 | Nature medicine |
| 1997 | High | ATN1/DRPLA protein is cleaved by caspase-3 during apoptosis at the site 106DSLDG110 near the N-terminus. The cleavage is not modulated by polyglutamine length. This identifies ATN1 as a physiological substrate of caspase-3. | PMID:9361003 | The Journal of biological chemistry |
| 1998 | High | Truncated ATN1 protein with an expanded polyglutamine stretch forms filamentous peri- and intranuclear aggregates and induces apoptosis when expressed in COS-7 cells. Apoptotic cell death is partially suppressed by transglutaminase inhibitors cystamine and monodansyl cadaverine, implicating a transglutaminase reaction in aggregate formation and toxicity. | PMID:9462738 | Nature genetics |
| 1998 | Medium | Full-length ATN1 protein localizes predominantly in the nucleus regardless of polyglutamine length. The N-terminal-deleted caspase-3 cleavage fragment containing the polyQ domain localizes both in the nucleus and cytoplasm, and with expanded polyQ forms aggregates associated with apoptosis. | PMID:9705838 | Biochemical and biophysical research communications |
| 1998 | Medium | ATN1 interacts with five proteins containing WW domains via regions near the polyglutamine tract. Four interactions were confirmed by in vitro binding assays. Two classes of interactors were identified: (1) MAGUK-like proteins with PDZ domains (AIP1, AIP3/WWP3), and (2) ubiquitin ligases with HECT domains (AIP2/WWP2, AIP4, AIP5/WWP1). | PMID:9647693 | Molecular and cellular neurosciences |
| 1998 | Medium | ATN1 protein forms disulfide-bond complexes in human brain, and this complex formation is enhanced in DRPLA brains with expanded polyglutamine. The complex is found in the neuronal cytoplasm. | PMID:9735324 | Biochemical and biophysical research communications |
| 1999 | Medium | ATN1 protein complex in DRPLA brains is pathologically ubiquitinated specifically in affected lesions. Ubiquitinated ATN1 forms neuronal cytoplasmic inclusions. Complex formation is enhanced by the expanded glutamine repeat. | PMID:10381356 | Biochemical and biophysical research communications |
| 1999 | Medium | ATN1/DRPLA protein binds to IRSp53 (insulin receptor substrate protein of 53 kDa). The binding involves a proline-rich region near the polyglutamine domain of ATN1 and the SH3 domain of IRSp53. Extended polyglutamine significantly reduces this binding. | PMID:10222779 | Nihon rinsho. Japanese journal of clinical medicine |
| 2000 | Medium | ATN1 protein binds to RERE (a protein sharing the arginine-glutamic acid dipeptide repeat motif), with the RE repeat having a primary role in binding. Extended polyglutamine enhances this interaction. When RERE is overexpressed, endogenous ATN1 distribution changes from diffuse to speckled nuclear pattern, co-localizing with RERE. More RERE is recruited into nuclear aggregates of ATN1 with expanded polyQ. | PMID:10814707 | Human molecular genetics |
| 2000 | Medium | ATN1 protein complex in DRPLA brains is aberrantly phosphorylated. Both ubiquitinated cytoplasmic inclusions and the nuclear membrane show aberrant phosphorylation in DRPLA-affected neurons, suggesting the nuclear membrane is an additional pathological focus. | PMID:11042112 | The Biochemical journal |
| 2001 | Medium | In transgenic mouse models expressing mutant atrophin-1, the protein accumulates/aggregates exclusively in the nucleus (neuronal intranuclear inclusions), whereas mutant huntingtin also forms cytoplasmic aggregates. This differential localization corresponds to distinct behavioral phenotypes. | PMID:11442350 | Neurobiology of disease |
| 2005 | High | Mutant ATN1 with expanded polyglutamine (118Q) causes histone H3 hypoacetylation in brain tissue, indicating global transcriptional repression. Overexpression of wild-type ATN1 does not rescue the motor/survival defects in Q118 mice, indicating the mutant does not act in a simple dominant-negative manner. | PMID:16407196 | The Journal of biological chemistry |
| 2005 | Medium | Alternative splicing of ATN1 generates two protein isoforms differing by a single glutamine residue encoded by an alternative CAG exon. The glutamine-included isoform localizes more predominantly in the nucleus. The CAG-included mRNA form is the major isoform expressed in tissues. | PMID:16091834 | Journal of human genetics |
| 2008 | High | In Q129 DRPLA transgenic mice, age-dependent neuronal intranuclear accumulation (NIA) of mutant atrophin-1 is associated with presynaptic dysfunction in the globus pallidus and cerebellum, progressive shrinkage of Purkinje cell distal dendrites, decreased AMPA and GABA-A receptor currents in CA1 neurons, and age-dependent downregulation of synaptic and CREB-dependent genes—without overt neuronal loss, indicating neuronal dysfunction as the primary pathophysiological process. | PMID:19039037 | Human molecular genetics |
| 2025 | High | Mutation of the nuclear export signal (NES) of mutant atrophin-1 (65Q) increases nuclear accumulation of ATN1 and fragments, shortens lifespan, and worsens locomotor defects and brain pathology compared to NLS mutation. This demonstrates that nuclear localization of mutant ATN1 enhances neuropathology. | PMID:40263757 | Human molecular genetics |
| 2010 | Medium | In Drosophila models of DRPLA, atrophin protein causes lysosomal dysfunction and blocks autophagic flux after autophagosome-lysosome fusion, leading to clearance defects. Further induction of autophagy does not rescue neurodegeneration and is instead detrimental in this context. | PMID:20543566 | Autophagy |
| 2005 | Low | Apoptosis-inducing-signal kinase 1 (ASK1) activation is implicated in polyQ-expanded ATN1-induced apoptosis in PC12 cells. Humanin (HN), which inhibits ASK1, partially suppresses apoptotic cell death and aggregate formation induced by expanded polyQ ATN1. | PMID:15784964 | Journal of molecular neuroscience : MN |
| 1999 | Medium | When full-length mutant ATN1 protein (Q82) is expressed, aggregates form exclusively in the nuclei of neuronally differentiated PC12 cells, but in the cytoplasm of fibroblasts. Truncated ATN1-Q82 forms intranuclear inclusions preferentially in neuronally differentiated cells (>97%) versus fibroblasts (31%). Intranuclear aggregate formation alone is not sufficient to induce apoptosis with full-length ATN1. | PMID:10332031 | Human molecular genetics |
| 2025 | Low | In DRPLA patient-derived cortical glutamatergic neurons, mitochondrial dysfunction and oxidative stress occur before overt neuronal loss. Phenylbutyrate treatment improved neuronal survival and reduced mitochondrial ROS, identifying mitochondrial stress as an early driver of neurodegeneration in ATN1 CAG expansion disease. | PMID:bio_10.1101_2025.09.02.673807 | bioRxiv |
| 2025 | Low | In a Drosophila model expressing full-length human ATN1 with Q88, protein quality control pathways are disrupted. Genetic experiments identified Hsc70-3 (a chaperone) as a suppressor of ATN1 toxicity, while VCP (proteasome-related AAA ATPase), Rpn11 (proteasome-related deubiquitinase), and select DnaJ co-chaperones had variable/context-dependent protective effects. RNA-seq identified altered immune and protein quality control pathways. | PMID:bio_10.1101_2024.12.05.627083 | bioRxiv |
| 2025 | Low | RNA-seq of HEK293T cells stably expressing polyQ-expanded ATN1 revealed disrupted transcriptional networks including synaptic organization, extracellular matrix remodeling, ion channel expression, inflammation, chromatin remodeling, stress responses, and redox imbalance. Heat shock protein expression changes suggest proteotoxic stress and impaired protein quality control. | PMID:bio_10.1101_2025.08.08.669318 | bioRxiv |
| 2025 | High | An antisense oligonucleotide targeting human ATN1 (but not mouse Atn1) provides robust protection from behavioral phenotypes and transcriptional dysregulation in the cerebellum of a fully humanized DRPLA mouse model (Atn1 knock-in with 112 CAG repeats), demonstrating that ATN1 knockdown is sufficient to rescue pathology and that disease arises from a gain-of-function mechanism. | PMID:41624332 | Molecular therapy. Nucleic acids |

## Citations

- PMID:10222779
- PMID:10332031
- PMID:10381356
- PMID:10814707
- PMID:11042112
- PMID:11442350
- PMID:15784964
- PMID:16091834
- PMID:16407196
- PMID:19039037
- PMID:20543566
- PMID:40263757
- PMID:41624332
- PMID:7647802
- PMID:7842016
- PMID:8612237
- PMID:9361003
- PMID:9462738
- PMID:9647693
- PMID:9705838
- PMID:9735324
- PMID:bio_10.1101_2024.12.05.627083
- PMID:bio_10.1101_2025.08.08.669318
- PMID:bio_10.1101_2025.09.02.673807
