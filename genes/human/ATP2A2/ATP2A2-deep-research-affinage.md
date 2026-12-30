---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2A2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P16615
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 36
citation_count: 36
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2A2 (human)

## Current model (mechanistic narrative)

ATP2A2 encodes SERCA2, a sarco/endoplasmic reticulum P-type Ca2+-ATPase that pumps cytosolic Ca2+ into the ER/SR lumen through an E1/E2 transport cycle, thereby controlling intracellular Ca2+ homeostasis across keratinocytes, cardiomyocytes, neurons, β-cells, and endothelium [PMID:12975374, PMID:11387203]. The pump exists as kinetically distinct SERCA2a and SERCA2b isoforms; rapid-kinetic analysis defined the partial reactions of the catalytic cycle and showed that Darier disease mutations uncouple Ca2+ translocation from ATP hydrolysis or block specific phosphoenzyme transitions [PMID:12975374]. SERCA2 activity is tuned by a network of direct protein partners and post-translational modifications: phospholamban acts as a reversible inhibitor whose phosphorylation relieves suppression to accelerate cardiac relaxation [PMID:9202840], PDE3A binds the actuator domain to constrain a local cAMP pool [PMID:25593322, PMID:36876489], AKAP18δ anchors CaMKIIδ at the SERCA2-PLN complex to bidirectionally control Ca2+ reuptake [PMID:34814703], JNK2 phosphorylates and activates the pump [PMID:33334123], luminal calumenin inhibits it in the E1 state [PMID:19740751], HAX-1 controls its protein level [PMID:18971376], and MFN2 tethers it to mitochondria to govern mitochondrial Ca2+ supply [PMID:37738362]. The pump is further regulated by redox and covalent modifications—activating S-glutathiolation of Cys-674 [PMID:22472004] versus inhibitory serotonylation [PMID:32116663], Ser-663 phosphorylation [PMID:37291092], O-GlcNAcylation [PMID:32375037], and K460/K541 ubiquitination driving Sigmar1/Hrd1-Sel1L-dependent ERAD [PMID:35611810]—and at the transcriptional level by PPAR-γ, TFAM/TFB2M, ERK/NF-κB repression, and a thyroid hormone receptor/FOG-2 axis [PMID:22240811, PMID:21113058, PMID:25008120, PMID:18658259]. Loss-of-function mutations in ATP2A2 cause Darier disease, in which mutant SERCA2 aggregation and ER stress, ERK/MAPK hyperactivation, and disrupted sphingolipid signaling impair desmosome/adherens junction assembly and keratinocyte adhesion [PMID:10080178, PMID:24390139, PMID:37561594]. SERCA2 haploinsufficiency separately predisposes to squamous cell tumors without loss of heterozygosity and produces neuropsychiatric phenotypes through prolonged cytosolic Ca2+ transients and enhanced dopamine signaling [PMID:11389134, PMID:16204033, PMID:34104969].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity, GO:0005215 transporter activity
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-397014 Muscle contraction, R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease, R-HSA-8953897 Cellular responses to stimuli
- **partners:** PLN, PDE3A, AKAP18Δ, CALU, HAX1, MFN2, SIGMAR1, LC3B
- **complexes:** SERCA2-phospholamban complex, SERCA2/AKAP18δ/PDE3A1 signalosome

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | Mutations in ATP2A2 (encoding SERCA2, a sarco/endoplasmic reticulum Ca2+-ATPase) cause Darier disease; frameshift, in-frame, splice-site, and missense mutations in functional domains were identified, establishing that SERCA2 loss-of-function disrupts a Ca2+-signalling pathway regulating keratinocyte cell-to-cell adhesion and differentiation. | PMID:10080178 | Nature genetics |
| 2003 | High | Steady-state and rapid kinetic analyses of SERCA2a and SERCA2b isoforms revealed: SERCA2b has 10-fold lower Ca2+ dissociation rate from E1Ca2 (true high Ca2+ affinity) and slower dephosphorylation than SERCA2a; both SERCA2 isoforms show 2-fold slower E2→E1Ca2 transition than SERCA1a. Ten Darier disease mutants were functionally characterized: uncoupling of Ca2+ translocation from ATP hydrolysis and/or altered partial reaction rates (E1~P→E2-P block, E2-P→E2 rate reduction, or loss of phosphorylation) account for loss of function in 7/10 mutants. | PMID:12975374 | The Journal of biological chemistry |
| 2001 | High | Mice heterozygous for a null Atp2a2 allele (SERCA2 haploinsufficiency) develop squamous cell tumors of forestomach, esophagus, oral mucosa, tongue, and skin, without loss of heterozygosity, establishing that reduced SERCA2 Ca2+ pump levels predispose keratinocytes to neoplasia as a primary initiating event. | PMID:11389134 | The Journal of biological chemistry |
| 2001 | High | In SERCA2+/- mice, reduced SERCA2 causes shorter cytosolic Ca2+ transients (due to compensatory upregulation of specific plasma membrane Ca2+ pump isoforms) and ~50% reduction in Ca2+ oscillation frequency, yet agonist-stimulated exocytosis is preserved through adaptive upregulation of Ca2+ sensors synaptotagmins I and III, making exocytosis ~10-fold more sensitive to Ca2+. | PMID:11387203 | The EMBO journal |
| 2008 | High | HAX-1 (anti-apoptotic protein) binds directly to SERCA2 via residues 575–594 of SERCA2's nucleotide-binding domain interacting with HAX-1 C-terminal domain (aa 203–245). Overexpression of HAX-1 downregulates SERCA2 protein levels, reduces ER Ca2+ stores, and promotes cell survival after hypoxia/reoxygenation or thapsigargin treatment; conversely, SERCA2 overexpression abrogates HAX-1's pro-survival effect. | PMID:18971376 | Molecular biology of the cell |
| 2009 | High | Calumenin (a luminal EF-hand Ca2+-binding protein) interacts with SERCA2 via its residues 132–222 binding to SERCA2 luminal domain L4 (aa 853–892). The interaction is favored in the E1 conformation of SERCA2 (reduced by thapsigargin, vanadate, or ATP). Calumenin knockdown increases SERCA2 Ca2+ sensitivity and enhances Ca2+ transient amplitude in cardiomyocytes. | PMID:19740751 | The Journal of biological chemistry |
| 2012 | High | VEGF activates SERCA2b via •NO-mediated S-glutathiolation of cysteine-674, which stimulates ER Ca2+ uptake and is required for VEGF-induced endothelial cell Ca2+ influx and migration. A C674S SERCA2b mutant is unresponsive to VEGF/•NO-stimulated migration and Ca2+ uptake, and overexpression of glutaredoxin-1 (which reverses S-glutathiolation) blocks these effects. | PMID:22472004 | Antioxidants & redox signaling |
| 2015 | High | Phosphodiesterase 3A1 (PDE3A1) interacts with SERCA2 in a phosphorylation-dependent manner: PKA phosphorylation of PDE3A1 at Ser-292/Ser-293 (unique N-terminal site) promotes its incorporation into a SERCA2/AKAP18 signalosome in human sarcoplasmic reticulum, where it controls a local cAMP pool regulating phospholamban phosphorylation and SERCA2 activity. Deletion of the PDE3A1/2 N-terminus blocks SERCA2 interaction. | PMID:25593322 | The Journal of biological chemistry |
| 2023 | High | SERCA2 phosphorylation at serine 663 is increased in ischemic human and mouse hearts. Preventing S663 phosphorylation significantly increases SERCA2 activity and protects against cytosolic and mitochondrial Ca2+ overload and cell death, establishing S663 phosphorylation as a negative regulator of SERCA2 activity and a pathophysiological event in cardiac ischemia-reperfusion. | PMID:37291092 | Nature communications |
| 2023 | High | PDE3A binds directly to SERCA2 via PDE3A amino acids 277–402 interacting with SERCA2 actuator domain (aa 169–216). Disruption of this interaction with a peptide disruptor (OptF) increases SERCA2 activity independently of PLB and PKA, reduces cardiac mortality after aortic banding in mice, and has no effect in cardiomyocyte-specific SERCA2-inactivated mice, confirming the mechanism is SERCA2-dependent. | PMID:36876489 | Circulation |
| 2021 | High | AKAP18δ anchors CaMKIIδ to SERCA2-PLN and RYR complexes via two distinct regions: AKAP18δ-N inhibits CaMKIIδ (and binds CaM), while AKAP18δ-C activates CaMKIIδ by lowering the Ca2+ threshold and inducing CaM trapping. AKAP18δ-C facilitates faster Ca2+ reuptake via SERCA2, while AKAP18δ-N has opposite effects, defining AKAP18δ as both a CaM-KAP and a CaMKII regulator at SERCA2-PLN. | PMID:34814703 | Circulation research |
| 2020 | High | JNK2 (but not JNK1) associates with and phosphorylates SERCA2, increasing SERCA2 ATPase maximal rate (without altering Ca2+ affinity) and SR Ca2+ content load. This JNK2-driven SERCA2 activation is CaMKII-independent and, combined with JNK2-CaMKII-driven SR Ca2+ leak, exacerbates atrial arrhythmogenicity. | PMID:33334123 | Circulation research |
| 2023 | High | MFN2 (mitofusin-2) interacts with ER-embedded SERCA2, enhancing mitochondria-ER contact and facilitating mitochondrial Ca2+ influx required for mitochondrial metabolism. MFN2 also stimulates SERCA2 ER Ca2+ retrieval activity, preventing excessive mitochondrial Ca2+ accumulation and apoptosis in CD8+ T cells. The beneficial effects were largely prevented in SERCA2-knockout mice. | PMID:37738362 | Science immunology |
| 2014 | High | Darier disease keratinocytes display constitutive ER stress with impaired membrane localization of desmosomal cadherins (Dsg3, Dsc3), desmoplakin, E-cadherin, and catenins (retained in ER), and reduced intercellular adhesion strength. SERCA2 inhibition by thapsigargin in normal keratinocytes recapitulates these abnormalities, establishing SERCA2 loss-of-function as the cause of ER stress and defective desmosome/adherens junction formation in DD. | PMID:24390139 | The Journal of investigative dermatology |
| 2012 | Medium | SERCA2b loss-of-function (via thapsigargin inhibition or siRNA) in keratinocytes increases sphingosine levels and decreases sphingosine kinase (SPHK1) expression. Inhibiting sphingosine lyase rescues defects in keratinocyte differentiation, E-cadherin localization, desmoplakin translocation, and ER Ca2+ sequestration caused by SERCA2 inhibition, linking SERCA2-controlled ER Ca2+ to sphingolipid signaling in keratinocyte adhesion. | PMID:22277942 | The Journal of investigative dermatology |
| 2011 | Medium | SERCA2 mutant proteins associated with Darier disease are less soluble, aggregate, and are more polyubiquitinated in keratinocytes. Aggregated SERCA2 mutants (not ER Ca2+ depletion per se) initiate ER stress. Mutant SERCA2 aggregates in primary human keratinocytes cause cell rounding, detachment, and apoptosis; conversely, SERCA2 knockdown renders cells resistant to apoptosis. | PMID:22045735 | Journal of cell science |
| 2005 | Medium | Haploinsufficiency of Atp2a2 predisposes mice to squamous cell tumors via a novel mechanism not involving loss of heterozygosity (tumor cells retain the wild-type allele and express SERCA2 protein), absence of ras mutations, and upregulation of wild-type K-ras. Affected epithelium shows overexpression of hyperactivation-associated keratins as early as 2 months of age. | PMID:16204033 | Cancer research |
| 2009 | Medium | Reduced SERCA2 abundance (53% reduction) in inducible cardiomyocyte-specific knockout mice decreases SR Ca2+ content, Ca2+ transient amplitude and decay, and reduces the propensity for arrhythmogenic Ca2+ wave development (waves in 31% KO vs 57% WT cardiomyocytes) and ventricular extrasystoles. | PMID:20019150 | Cardiovascular research |
| 2012 | Medium | PPAR-γ directly binds a PPAR response element in the proximal SERCA2 gene promoter (−259 bp region) and transactivates SERCA2b expression in pancreatic β-cells. CDK5-induced phosphorylation of PPAR-γ at Ser-273 reduces SERCA2 expression; pioglitazone (PPAR-γ agonist) prevents this by blocking CDK5-mediated PPAR-γ phosphorylation, restoring SERCA2b levels and protecting against ER stress-induced β-cell death. | PMID:22240811 | Molecular endocrinology |
| 2010 | Medium | Mitochondrial transcription factors TFAM and TFB2M bind to the −122 to −114 nt (TFAM) and −122 to −117 nt (TFB2M) regions of the Serca2 gene promoter in the nucleus of cardiac myocytes, directly regulating SERCA2 gene transcription. Mutation of these binding sites reduces Serca2 transcription. | PMID:21113058 | Cardiovascular research |
| 2020 | Medium | SERCA2 is O-GlcNAcylated in mouse and human β-cells (identified via OGT-dependent modification), and pharmacological SERCA2 activation rescues palmitate-stimulated insulin secretion in OGT-deficient islets, establishing O-GlcNAcylation of SERCA2 as a mechanism coupling nutrient sensing to β-cell ER Ca2+ function and lipid-potentiated insulin secretion. | PMID:32375037 | Cell reports |
| 2020 | Medium | TG2 (transglutaminase 2) mediates serotonylation of SERCA2 (covalent modification by serotonin) under hypoxia, inhibiting SERCA2 activity and increasing intracellular Ca2+ via TRPC6. TG2 gene silencing or knockout prevents hypoxia-induced SERCA2 serotonylation and attenuates pulmonary vascular remodeling and hypertension in vivo. | PMID:32116663 | Frontiers in pharmacology |
| 2020 | Medium | Inactivation of SERCA2 cysteine 674 (C674S knock-in mice) causes intracellular Ca2+ accumulation that activates calcineurin, promoting nuclear translocation of NFAT and NFκB, resulting in smooth muscle cell phenotypic modulation and accelerating angiotensin II-induced aortic aneurysm development. Calcineurin inhibition reverses SMC modulation. | PMID:32035136 | Journal of molecular and cellular cardiology |
| 2022 | Medium | Sigma-1 receptor (Sigmar1) interacts with SERCA2 at residue Q615, and promotes SERCA2 proteasomal degradation through Hrd1/Sel1L-dependent ER-associated degradation (ERAD), with ubiquitination of SERCA2 at K460 and K541 mediating degradation. This Sigmar1-SERCA2 axis attenuates osteoclastogenesis. | PMID:35611810 | EMBO molecular medicine |
| 2021 | Medium | Brain-specific heterozygous loss of Atp2a2 in mice results in decreased ER Ca2+ uptake activity, slower cytosolic Ca2+ decay after neuronal depolarization, and elevated extracellular dopamine levels in the nucleus accumbens (measured by in vivo dialysis), linking SERCA2 haploinsufficiency in neurons to enhanced dopamine signaling and behavioral abnormalities. | PMID:34104969 | Human molecular genetics |
| 1997 | Medium | The relative ratio of phospholamban to SERCA2 is a critical determinant of myocardial contractility: cardiac muscles with lower PLB:SERCA2 ratios (atria vs. ventricle, 4.2-fold lower) show 3-fold faster rates of force development and relaxation; phospholamban knockout hearts (no PLB) show enhanced contractility parameters, establishing PLB as a reversible inhibitor of SERCA2 whose relief by phosphorylation regulates diastolic relaxation. | PMID:9202840 | Basic research in cardiology |
| 2014 | Medium | ERK1/2 activation during cardiac hypertrophy represses SERCA2 transcription via nuclear factor-κB (NFκB); pharmacological ERK inhibitors preserve SERCA2 mRNA during hypertrophy, and ERK activation alone is sufficient to reduce SERCA2 mRNA, establishing an ERK→NFκB→SERCA2 repression pathway. | PMID:25008120 | Journal of molecular and cellular cardiology |
| 2023 | Medium | SERCA2-deficient β-cells (βS2KO mice) have reduced ER Ca2+ levels and show decreased expression of active proinsulin processing enzymes PC1/3 and PC2, mis-localization of proinsulin and proPC2 to the ERGIC/cis-Golgi, and increased circulating proinsulin, establishing that SERCA2 regulates prohormone trafficking and processing enzyme maturation through ER Ca2+ homeostasis. | PMID:37537395 | Diabetologia |
| 2023 | Medium | SERCA2 interacts with LC3B via an LIR motif, facilitating WIPI2-independent autophagosome formation in triple-negative breast cancer cells. Autophagy-mediated SERCA2 degradation triggers transcriptional upregulation of SERCA2 through a Ca2+/CaMKK/CREB-1 feedback loop. | PMID:36561988 | Acta pharmaceutica Sinica. B |
| 2013 | Low | FE65 interacts with SERCA2 in human brain tissue, validated by pulldown/mass spectrometry and co-immunoprecipitation. FE65 knockout neurons show upregulation of SERCA2, and FE65 knockdown in HEK293T cells increases sensitivity to thapsigargin, suggesting FE65 modulates intracellular Ca2+ homeostasis via SERCA2. | PMID:24284412 | Molecular & cellular proteomics |
| 2008 | Medium | FOG-2 (friend of GATA-2) physically interacts with thyroid hormone receptor-α1 and abrogates T3-mediated SERCA2 promoter activity and expression; cardiac-specific FOG-2 overexpression in mice reduces SERCA2 transcript and protein levels, depresses cardiac function, and activates fetal gene program. | PMID:18658259 | Circulation research |
| 2023 | Medium | SERCA2 loss in retinal neurons occurs in ocular hypertension and optic nerve crush injury in mice and patients with primary open-angle glaucoma. Pharmacological SERCA2 activation or neuron-specific SERCA2 gene delivery rescues single-cell cytosolic Ca2+ clearance dynamics, reduces ER stress, promotes neuronal survival, and restores visual function in injured mice. | PMID:39615485 | Cell reports. Medicine |
| 2022 | Medium | SERCA2 oxidation (via xanthine oxidase activation) and inactivation is a key intermediary in ischemia/reperfusion-induced endothelial dysfunction: DAPA inhibits XO-mediated SERCA2 oxidation, preventing cytoplasmic Ca2+ overload and CaMKII activation, and the protective effects of DAPA on microvascular integrity are largely abrogated in SERCA2-knockout mice. | PMID:35836807 | Theranostics |
| 1998 | Medium | The SERCA2 gene contains a muscle-specific enhancer in its distal promoter (−1467 to −1105 bp). An E box/AT-rich element at −1115 bp is critical for maximal enhancer activity and binds a muscle-induced nuclear protein complex; CArG and MCAT elements within this region also bind specific nuclear factors and contribute to overall SERCA2 promoter activation in muscle cells. | PMID:9461473 | Nucleic acids research |
| 2021 | Low | Cardiac troponin I (cTnI, encoded by TNNI3) translocates to the nucleus in cardiomyocytes and directly binds to the Atp2a2 promoter region (−239 to −889 bp) at a CCAT motif. TNNI3 gain-of-function increases and loss-of-function decreases SERCA2 mRNA and protein levels, and increases Atp2a2 promoter activity in a luciferase reporter assay. | PMID:36157491 | Genes & diseases |
| 2023 | High | SERCA2 depletion in CRISPR/Cas9-generated human keratinocytes lacking SERCA2 causes excess MAPK/ERK signaling and deficiency of desmosomal and cytoskeletal proteins, weakening intercellular adhesion. MEK inhibition rescues adhesive protein expression and keratinocyte sheet integrity even in SERCA2-depleted or SERCA2-inhibited cells, positioning ERK signaling downstream of SERCA2 loss in Darier disease pathogenesis. | PMID:37561594 | JCI insight |

## Citations

- PMID:10080178
- PMID:11387203
- PMID:11389134
- PMID:12975374
- PMID:16204033
- PMID:18658259
- PMID:18971376
- PMID:19740751
- PMID:20019150
- PMID:21113058
- PMID:22045735
- PMID:22240811
- PMID:22277942
- PMID:22472004
- PMID:24284412
- PMID:24390139
- PMID:25008120
- PMID:25593322
- PMID:32035136
- PMID:32116663
- PMID:32375037
- PMID:33334123
- PMID:34104969
- PMID:34814703
- PMID:35611810
- PMID:35836807
- PMID:36157491
- PMID:36561988
- PMID:36876489
- PMID:37291092
- PMID:37537395
- PMID:37561594
- PMID:37738362
- PMID:39615485
- PMID:9202840
- PMID:9461473
