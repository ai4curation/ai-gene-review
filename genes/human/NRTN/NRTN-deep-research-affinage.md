---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/NRTN
affinage_run_date: 2026-06-10T05:19:52
uniprot_accession: Q99748
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 33
citation_count: 32
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for NRTN (human)

## Current model (mechanistic narrative)

NRTN is a secreted GDNF-family neurotrophic factor that signals by binding the GPI-anchored co-receptor GFRα2, which then recruits and dimerizes the RET receptor tyrosine kinase to trigger downstream signaling [PMID:31535977, PMID:31392261, PMID:17953664]. Structural studies define the assembly: NRTN and GFRα2 impose a specific RET dimerization mode that juxtaposes two kinase domains for cross-phosphorylation, with the RET cysteine-rich domain contacting NRTN and the RET calcium-binding site contacting GFRα2 domain 3; the resulting dimeric complex further packs into a tetramer that regulates RET endocytosis, and a heparan sulfate-binding site on NRTN participates in complex assembly and modulates in vivo exposure [PMID:31535977, PMID:31392261, PMID:29414779]. Downstream of RET, NRTN activates PI3K and MAPK and, in an isoform-specific manner (GFRα2c/RET9), drives serine-727 phosphorylation of mitochondrially localized STAT3 to support neurite outgrowth through a transcription-independent route [PMID:23872421, PMID:18673446]. Physiologically, NRTN functions as a target-derived retrograde trophic factor transported in a GFRα coreceptor-specific manner and required for postnatal survival and target innervation of parasympathetic neurons—including lacrimal, cardiac, and penile populations—as well as sensory neurons and retinal horizontal/amacrine cells [PMID:10531437, PMID:14507865, PMID:19176599, PMID:18417692, PMID:10770848, PMID:11069590]. Beyond classical neurotrophism, NRTN acts as a muscle-secreted myokine that retrogradely promotes slow motor neuron identity while raising muscle oxidative metabolism [PMID:34592133], supports a sympathetic-cholinergic neuro-osteocyte survival interface in bone [PMID:35276096], and dampens pro-inflammatory cytokine release from interferon-primed lung macrophages [PMID:33020210]. Its striatal production is controlled by Hedgehog signaling in primary cilia, linking pathogenic LRRK2 mutations to reduced NRTN output and dopaminergic vulnerability [PMID:40591712]. NRTN/GFRα2/RET signaling is also co-opted by pancreatic, colorectal, hepatocellular, and acute myeloid leukemia cells to drive proliferation, invasion, and survival [PMID:24067900, PMID:37211171, PMID:29654265, PMID:35114191].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity, GO:0008289 lipid binding
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-112316 Neuronal System, R-HSA-168256 Immune System
- **partners:** GFRA2, RET, GFRA1, TANGO1
- **complexes:** NRTN/GFRα2/RET ternary signaling complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2019 | High | Cryo-EM structure of the NRTN/GFRα2/RET extracellular ternary complex revealed that NRTN and GFRα2 induce a specific dimerization mode of RET that brings two kinase domains into proximity for cross-phosphorylation. The NRTN/GFRα2/RET dimeric complex further packs into a tetrameric assembly, and cell-based assays showed this tetramer regulates RET endocytosis. | PMID:31535977 | eLife |
| 2019 | High | Cryo-EM structure of the complete extracellular RET signaling complex with NRTN and GFRα2 (5.7 Å) identified two key interaction points: (i) the calcium-binding site in RET contacts GFRα2 domain 3, and (ii) the RET cysteine-rich domain directly interacts with NRTN. This structure provides a model for how ternary complex formation leads to RET dimerization and activation. | PMID:31392261 | Science advances |
| 2018 | High | Crystal structure of NRTN alone and in complex with GFRα2 (first structure of a GFRα with all three domains) showed that GFRα2 domain 1 does not interact directly with NRTN but may support interaction with RET/NCAM via a conserved surface. A heparan sulfate-binding site was identified on NRTN, and biophysical data showed relative GFRα2 concentration on cell surfaces affects NRTN functional affinity through avidity. A NRTN mutant with reduced heparan sulfate affinity showed increased in vivo exposure. | PMID:29414779 | The Journal of biological chemistry |
| 1999 | High | After sciatic nerve injection, NRTN was retrogradely transported by two populations of dorsal root ganglion sensory neurons: a major population of small, RET+/IB4+/non-TrkA neurons that also transport GDNF, and a minor calretinin-expressing population that does not transport GDNF. Cross-competition studies showed only limited competition between NRTN and GDNF, indicating GFRα coreceptor-specific transport in vivo. | PMID:10531437 | The Journal of neuroscience |
| 2001 | High | GDNF and NRTN are target-derived factors for developing ciliary ganglion neurons. GDNF and NRTN are secreted from eye muscle (the target tissue) during the period of ciliary axon innervation. In vitro and in vivo function-blocking of GDNF at early embryonic ages suppressed ciliary axon outgrowth. After GDNF expression declines in the target, GFRα1 and RET (but not GFRα2) are downregulated in innervating neurons, suggesting target-derived GDNF regulates coreceptor expression. | PMID:11585803 | Development |
| 2013 | Medium | NRTN signals through GFRα2c and RET9 isoforms specifically to induce serine-727 (but not tyrosine-705) phosphorylation of STAT3 in neurons. A serine-dominant-negative STAT3 mutant impaired NRTN-induced neurite outgrowth, while a tyrosine-dominant-negative mutant did not. Mitochondrially localized P-Ser-STAT3 was identified as the downstream mediator of NRTN-induced neurite outgrowth (transcription-independent mechanism). | PMID:23872421 | Biochimica et biophysica acta |
| 2007 | Medium | In ciliary ganglion neurons, NRTN promotes survival exclusively via its cognate receptor GFRα2 (demonstrated by receptor-specific neutralizing antibodies), and unlike GDNF, NRTN-mediated survival and signaling does not require TGFβ. TGFβ does not promote recruitment of GFRα2 to the plasma membrane (in contrast to GFRα1), and disruption of TGFβ signaling does not impair NRTN-mediated survival. | PMID:17953664 | Journal of neurochemistry |
| 2003 | High | NRTN-deficient (NRTN−/−) mice show reduced aqueous tear production, corneal sensation, mucin expression, and goblet cell density, with increased ocular surface inflammation (elevated IL-1β, TNF-α, MMP-9), demonstrating NRTN is required for parasympathetic innervation of the lacrimal gland and maintenance of ocular surface homeostasis. | PMID:14507865 | Investigative ophthalmology & visual science |
| 2009 | High | NRTN knockout mice contain only 35% the normal number of cardiac cholinergic neurons (15% smaller), with 87% reduction in cholinergic nerve density at the sinoatrial node, substantially lower atrial acetylcholine, and reduced vagal bradycardia. Post-junctional sensitivity to muscarinic agonists was normal, placing NRTN's role specifically in maintaining presynaptic cholinergic innervation and cholinergic control of heart rate. | PMID:19176599 | Cardiovascular research |
| 2008 | High | NRTN deficiency (knockout mice) led to diminished scotopic and photopic electroretinogram responses, thinning of the outer plexiform layer, reduction in horizontal cell dendrites and axons, and mislocalized synaptic complexes. GFRα2 expression was restricted to a subset of amacrine and ganglion cells; photoreceptors and Müller cells did not express GFRα1, GFRα2, or RET, indicating NRTN/RET signaling acts on horizontal and amacrine cells rather than photoreceptors. | PMID:18417692 | The Journal of neuroscience |
| 2000 | Medium | NRTN mRNA is expressed in smooth muscle of penile blood vessels and corpus cavernosum; GFRα2 and RET mRNAs are expressed in virtually all major pelvic ganglion neurons. 125I-NRTN injected into the penis was retrogradely transported to major pelvic and dorsal root ganglia. GFRα2-deficient mice had significantly fewer NOS-containing nerve fibers in penile nerves, establishing NRTN as a target-derived trophic factor for penile erection-inducing parasympathetic neurons via GFRα2/RET. | PMID:10770848 | Journal of neurobiology |
| 2000 | High | GFRα2-deficient mice show normal early gangliogenesis in cranial parasympathetic ganglia but postnatal amplification of neuron loss and atrophy in submandibular and otic ganglia, accompanied by complete loss of target innervation. Sphenopalatine neurons were not reduced numerically despite complete loss of target innervation. This establishes that NRTN/GFRα2/RET signaling is essential for the development and maintenance of parasympathetic target innervation (distinct from GDNF/GFRα1/RET, which is required for early gangliogenesis). | PMID:11069590 | The European journal of neuroscience |
| 2021 | High | Muscle-derived NRTN acts as a myokine that signals retrogradely to motor neurons to promote slow motor neuron identity (RNA sequencing of motor neuron somas from HSA-NRTN transgenic mice). In muscle, NRTN increased capillary density, oxidative capacity, and induced transcriptional reprogramming toward fatty acid metabolism. HSA-NRTN mice phenocopied muscle-specific PGC-1α1 overexpression. | PMID:34592133 | Cell metabolism |
| 2021 | Medium | Calcium imaging combined with differential Gfra1 and Gfra2 expression analysis in enteric neurons showed that GDNF and NRTN acutely and differentially regulate activity of ~50% of myenteric neurons, with distinct effects on smooth muscle contractions. | PMID:33444816 | Cellular and molecular gastroenterology and hepatology |
| 2022 | Medium | Sympathetic cholinergic nerve fibers establish a neurotrophic dependency with bone-embedded osteocytes via NRTN/GFRα2. An IL-6-induced cholinergic switch in sympathetic fibers occurs postnatally upon bone contact, and osteocytes require cholinergic innervation for survival and connectivity. Loss of cholinergic skeletal innervation caused osteopenia and impaired skeletal adaptation to exercise, establishing a NRTN-dependent neuro-osteocyte interface. | PMID:35276096 | Cell stem cell |
| 2013 | Medium | In pancreatic cancer cells, NRTN promoted proliferation and invasion via GFRα2. siRNA silencing of NRTN limited PCC proliferation and invasion. Depletion of NRTN from cancer tissue extracts and PCC supernatants decreased axonal sprouting in neuronal cultures. Paradoxically, NRTN silencing in PCCs boosted neural invasion. | PMID:24067900 | Carcinogenesis |
| 2012 | Medium | In chronic pancreatitis, NRTN/GFRα2 axis is activated (upregulated mature multimeric NRTN and elevated GFRα2). Depletion of NRTN from chronic pancreatitis tissue extracts using blocking antibodies reduced neurotrophic effects on DRG neurons in vitro (decreased axonal sprouting), while NRTN depletion did not affect glial cell density, establishing NRTN as a key mediator of reactive neural alterations in chronic pancreatitis. | PMID:22961804 | American journal of physiology. Gastrointestinal and liver physiology |
| 2013 | High | NRTN overexpression in keratinocytes (NRTN-OE mice) increased density of PGP9.5-positive free nerve endings, hypertrophied GFRα2-immunopositive sensory neuron somas, increased mRNAs for GFRα2, RET, P2X3, ASIC2a, and TRPM8 in sensory ganglia, and elevated behavioral sensitivity to mechanical stimuli, cool temperature, and menthol. The increase in cool/menthol sensitivity correlated directly with elevated TRPM8 expression. | PMID:23365243 | The Journal of neuroscience |
| 2006 | Medium | In adult mouse heart, NRTN mRNA is expressed in atrial and ventricular tissue, and >90% of cardiac parasympathetic ganglion neurons express both RET and GFRα2 (the NRTN receptor complex). GFRα2 is present in most cholinergic nerve fibers and Schwann cells, with some cholinergic sinoatrial node fibers also expressing RET, suggesting ongoing neurotrophic support of adult cardiac cholinergic innervation by NRTN. | PMID:16708241 | Cell and tissue research |
| 2007 | Medium | In chick embryo liver development, NRTN is expressed in endothelial cells of the ductus venosus while GFRα2 is expressed in the liver bud. Inhibition of GFRα2 signaling suppressed liver bud elongation along the ductus venosus without affecting cell proliferation or apoptosis. Ectopic NRTN expression perturbed directional migration. In vitro, liver buds selectively migrated toward NRTN-soaked beads, establishing NRTN as a chemoattractant for GFRα2-expressing liver bud cells. | PMID:17509555 | Developmental biology |
| 2000 | Medium | Seizure activity regulates GFRα2 gene expression in limbic structures, and mice lacking GFRα2 show markedly suppressed epileptogenesis in the hippocampal kindling model, with lower hyperexcitability at 6–8 weeks post-kindling. This places NRTN signaling through GFRα2 as a modulator of seizure susceptibility, potentially via hilar neuropeptide Y-containing interneurons and entorhinal cortical afferents. | PMID:11050250 | Proceedings of the National Academy of Sciences of the United States of America |
| 2011 | Medium | After peripheral nerve injury, GFRα2-positive cutaneous sensory neurons (normally NRTN-responsive) switch phenotype: GFRα2 immunoreactivity is rapidly lost and neurons begin expressing GFRα3 and TRPV1. NRTN failed to prevent neuronal death or ATF3 upregulation in vitro, while NGF and ARTN succeeded, correlating with the loss of GFRα2. This switch was correlated with downregulation of the transcription factor Runx1. | PMID:22216140 | PloS one |
| 2020 | Medium | Human lung-resident macrophages express GFRα2 and RET; type I interferon upregulates RET on macrophages. Epithelial-derived NRTN binding to the GFRα2/RET complex on macrophages dampens pro-inflammatory cytokine release and modulates matrix metalloproteinase production in response to viral stimuli, establishing a non-neuronal immunomodulatory role for NRTN in lung macrophages. | PMID:33020210 | Life science alliance |
| 2023 | Medium | TANGO1 interacts with NRTN in hepatocellular carcinoma cells (validated by endogenous Co-IP and confocal colocalization), and both proteins promote HCC progression by activating the PI3K/AKT/mTOR signaling pathway. | PMID:37211171 | Biochemical pharmacology |
| 2018 | Medium | AML cells activate RET signaling via NRTN/GFRα2 ligand/co-receptor complexes. Downstream, RET activates mTORC1-mediated autophagy suppression, which stabilizes leukemogenic drivers such as mutant FLT3. Genetic or pharmacologic RET inhibition impaired AML growth and was accompanied by upregulation of autophagy and FLT3 depletion. | PMID:29654265 | Leukemia |
| 2008 | Medium | In chicken retinospheres (3D model), exogenous NRTN activated PI3K and MAPK signaling pathways, with MAPK activation localizing specifically to acetylcholinesterase-positive cells in the innermost rows of the inner nuclear layer. NRTN application increased the number of acetylcholinesterase-positive cells at late culture stages; Müller glia did not express GFRα2 and were not involved in NRTN signaling. | PMID:18673446 | Journal of neurochemistry |
| 2016 | Low | NRTN and GDNF were identified as proneurogenic ligands in the embryonic cortex: cortical neurons (but not neural precursor cells) secrete factors promoting NPC differentiation, and NRTN promotes neurogenic differentiation of NPCs in vivo. | PMID:27545711 | Neuron |
| 2025 | Medium | Pathogenic LRRK2 mutations inhibit primary cilia formation in striatal cholinergic/parvalbumin interneurons and astrocytes, blocking Hedgehog signaling and reducing GDNF and NRTN production. MLi-2 LRRK2 inhibitor treatment restored primary cilia, Hedgehog-responsive Gdnf and Nrtn expression, and striatal dopaminergic process density. | PMID:40591712 | Science signaling |
| 2025 | Medium | NRTN when injected intramuscularly alongside tetanus neurotoxin fragment (HcT) to track signaling endosome transport in motor neurons in vivo produced no detectable change in retrograde endosome transport dynamics in either fast or slow motor neurons (negative result), in contrast to CNTF which markedly slowed endosome transport. | — | bioRxiv |
| 2017 | Medium | Subcutaneous NRTN administration to Zucker diabetic fatty rats prevented hyperglycemia, increased pancreatic insulin content and β-cell mass, and preserved islet organization. Acute NRTN treatment did not activate c-Fos in brain feeding centers or directly enhance glucose-stimulated insulin secretion from isolated β-cells, indicating the antidiabetic effect is not mediated through central appetite regulation or direct β-cell insulin secretion. | PMID:28408435 | Diabetes |
| 2025 | Medium | BHLHE40 binds to the NRTN promoter (confirmed by ChIP-qPCR and dual luciferase assay) and reduces NRTN transcriptional activity in macrophages. In OVA-challenged asthmatic mice, simultaneous knockdown of Bhlhe40 and Nrtn recovered alternative macrophage activation and rescued the asthma phenotype, placing NRTN as a downstream transcriptional target of BHLHE40 that promotes M2 macrophage activation. | PMID:40467844 | Communications biology |
| 2022 | Medium | In colorectal cancer cells, NRTN promoted migration/invasion by upregulating ZEB1 and N-cadherin (EMT markers) and promoted angiogenesis by upregulating VEGF-A. NRTN inhibition prevented CRC metastasis and angiogenesis in vivo. | PMID:35114191 | Experimental cell research |
| 2001 | Low | Targeted overexpression of NRTN in mouse testis caused transient degeneration of spermatids and pachytene spermatocytes between 3–5 weeks of age (in ~20% of transgenic lines), with no defect after 5 weeks and normal fertility, suggesting NRTN may regulate survival/differentiation of spermatocytes and spermatids but is not essential for spermatogenesis. | PMID:11694339 | Molecular and cellular endocrinology |

## Citations

- PMID:10531437
- PMID:10770848
- PMID:11050250
- PMID:11069590
- PMID:11585803
- PMID:11694339
- PMID:14507865
- PMID:16708241
- PMID:17509555
- PMID:17953664
- PMID:18417692
- PMID:18673446
- PMID:19176599
- PMID:22216140
- PMID:22961804
- PMID:23365243
- PMID:23872421
- PMID:24067900
- PMID:27545711
- PMID:28408435
- PMID:29414779
- PMID:29654265
- PMID:31392261
- PMID:31535977
- PMID:33020210
- PMID:33444816
- PMID:34592133
- PMID:35114191
- PMID:35276096
- PMID:37211171
- PMID:40467844
- PMID:40591712
