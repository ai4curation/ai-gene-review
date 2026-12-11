---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AGRP
affinage_run_date: 2026-06-09T22:02:42
uniprot_accession: O00253
self_evaluation_pairwise: tie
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

# Affinage mechanistic annotation for AGRP (human)

## Current model (mechanistic narrative)

AGRP encodes an orexigenic neuropeptide produced predominantly by hypothalamic arcuate nucleus AgRP neurons, whose activity is both necessary and sufficient to drive feeding, lower energy expenditure, and increase fat stores [PMID:21364278]. As a secreted ligand, AgRP acts at melanocortin receptors as an inverse agonist of MC3R/MC4R constitutive activity and an antagonist of α-MSH/ACTH, an activity modulated by MRAP2 [PMID:28512117]; MC3R expressed cell-autonomously on AgRP neurons themselves is in turn required to relay fasting, cold, and ghrelin signals into neuronal activation [PMID:37792535]. The behavioral output of these neurons is carried by co-released transmitters with division of labor: NPY is uniquely required for the long-lasting feeding response and signals through NPY1R for food intake and respiratory quotient and NPY2R for energy expenditure and locomotion [PMID:31033437, PMID:35167990], while GABAergic output to the parabrachial nucleus prevents lethal anorexia and inhibits lateral hypothalamic orexin neurons [PMID:21211531, PMID:32667686]. AgRP transcription and neuronal excitability are governed by a leptin/insulin-responsive transcriptional axis in which FOXO1 activates Agrp through coactivator–corepressor exchange opposed by STAT3, acting via the downstream effector Gpr17 [PMID:16604086, PMID:26180086], reinforced by cis-regulatory elements upstream of the gene [PMID:15345681] and by epigenetic control through TET3-mediated promoter 5-hydroxymethylcytosine and Dnmt3a-dependent methylation [PMID:36189793, PMID:31792207]. Acute energy-state signals converge on these neurons through AMPK–PAK-driven synaptic plasticity during fasting [PMID:27321921], ghrelin–CaMK1D–CREB signaling [PMID:37277610], asprosin–Ptprd–SK3 channel coupling [PMID:36812308], and circadian timing imposed by the suprachiasmatic nucleus [PMID:37957320]. Beyond feeding, AgRP neuron output controls whole-body substrate utilization and lipogenesis [PMID:30659173], fasting-induced hepatic autophagy via an NPY→PVH→corticosterone/glucocorticoid receptor axis [PMID:37075752], hepatic glucose production through insulin receptor signaling [PMID:28385803], bone metabolism via sympathetic tone and a PDK1–FoxO1–GHRH–GH–IGF1 axis [PMID:26411686, PMID:28462077], and systemic TNF-α release during endotoxemia through neuronal glucocorticoid receptor [PMID:36182699].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0048018 receptor ligand activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism, R-HSA-112316 Neuronal System
- **partners:** MC4R, MC3R, MRAP2
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | Chemogenetic (DREADD) activation of AgRP neurons in mice is sufficient to rapidly and dramatically induce feeding, reduce energy expenditure, and increase fat stores; conversely, inhibiting AgRP neuron activity in hungry mice reduced food intake, demonstrating AgRP neuron activity is both necessary and sufficient for feeding. | PMID:21364278 | The Journal of clinical investigation |
| 2006 | High | FoxO1, a transcription factor, directly regulates Agrp expression in hypothalamic arcuate neurons downstream of leptin signaling; constitutively nuclear FoxO1 blocks leptin's ability to suppress Agrp, while a transactivation-deficient FoxO1 prevents fasting-induced Agrp induction. FoxO1 and STAT3 exert opposing actions on Agrp and Pomc promoters, with FoxO1 promoting coactivator-corepressor exchange that activates Agrp and inhibits Pomc. | PMID:16604086 | Nature medicine |
| 2019 | High | NPY co-released from AgRP neurons is uniquely required for the long-lasting effects of AgRP neuron stimulation on feeding; deletion of NPY (but not AgRP peptide or GABA) from AgRP neurons abolished optogenetically-stimulated feeding, which was rescued by re-expression of NPY selectively in AgRP neurons. | PMID:31033437 | eLife |
| 2011 | High | GABAergic output from AgRP neurons to the parabrachial nucleus (PBN) is necessary to prevent anorexia; chronic delivery of a GABA-A receptor partial agonist (bretazenil) into the PBN rescues feeding and body weight after acute AgRP neuron ablation, whereas melanocortin 4 receptor blockade is insufficient. | PMID:21211531 | European journal of pharmacology |
| 2016 | High | Fasting increases AMPK activity specifically in AgRP neurons; increased AMPK activity in AgRP neurons is both necessary and sufficient for fasting-induced spinogenesis and increased excitatory synaptic activity; the AMPK phosphorylation target mediating this synaptic plasticity is p21-activated kinase (PAK). | PMID:27321921 | Neuron |
| 2003 | Medium | Zebrafish AGRP is expressed exclusively in the hypothalamus, and fasting significantly upregulates AGRP transcript levels without altering POMC levels, demonstrating that metabolic-state regulation of AGRP is evolutionarily conserved in vertebrates. | PMID:14709799 | Endocrine |
| 2004 | High | A 42.5-kb region upstream of the Agrp transcription unit, containing three evolutionarily conserved regions between mouse and human, is necessary and sufficient for arcuate nucleus-specific and fasting-responsive Agrp expression in transgenic mice. | PMID:15345681 | Endocrinology |
| 2017 | Medium | AgRP is expressed in adrenal medullary chromaffin cells that also synthesize catecholamines and NPY; short-term fasting increases adrenal AgRP expression; AgRP antagonizes presynaptic MC3/4 receptors on preganglionic neurons to modulate sympathetic input strength, but does not alter optogenetically evoked catecholamine release from isolated chromaffin cells. | PMID:28531318 | Endocrinology |
| 2017 | Medium | AgRP (chicken) functions as an inverse agonist at cMC3R and cMC4R constitutive activity and as an antagonist of ACTH/α-MSH action at both receptors, as demonstrated in CHO cells using luciferase reporter assays; MRAP2 co-expression modulates constitutive activity and ligand sensitivity of both receptors, with physical interaction confirmed by co-immunoprecipitation. | PMID:28512117 | The Journal of endocrinology |
| 2019 | High | Activation of hypothalamic AgRP neurons rapidly alters whole-body substrate utilization, increasing carbohydrate utilization and decreasing fat utilization independent of caloric intake; these effects are coupled to increased lipogenesis, and inhibition of fatty acid synthase blunts the metabolic effects of AgRP neuron activation. | PMID:30659173 | Nature communications |
| 2022 | High | TET3, a DNA dioxygenase, epigenetically controls AgRP expression in AGRP neurons; CRISPR-mediated Tet3 ablation in AGRP neurons activates these neurons, upregulates Agrp, Npy, and the vesicular GABA transporter Slc32a1, and impedes leptin signaling. TET3 dynamically associates with the Agrp promoter in response to leptin, inducing 5-hydroxymethylcytosine modification associated with a chromatin-modifying complex that inhibits Agrp transcription. | PMID:36189793 | The Journal of clinical investigation |
| 2023 | High | Fasting-induced liver autophagy is regulated by hypothalamic AgRP neurons via NPY release in the paraventricular nucleus (PVH), where NPY acts on NPY1R-expressing neurons to activate PVHCRH neurons; AgRP neuron activation increases circulating corticosterone, and hepatic glucocorticoid receptor is required for AgRP neuron-dependent activation of hepatic autophagy. | PMID:37075752 | Cell metabolism |
| 2019 | High | DNA methyltransferase Dnmt3a in AgRP neurons is required for normal epigenetic development and neuron-specific gene expression; deletion of Dnmt3a in AgRP neurons causes sedentary phenotype, reduced voluntary exercise, and increased adiposity, associated with promoter hypomethylation and increased expression of Bmp7 in AgRP neurons. | PMID:31792207 | Nature communications |
| 2015 | Medium | FOXO1 in AgRP neurons controls food intake and glucose homeostasis via the downstream effector Gpr17; AgRP neuron-specific Gpr17 knockout mice phenocopy FOXO1 knockouts (reduced food intake, leanness, increased insulin and leptin sensitivity), positioning Gpr17 as an effector of FOXO1 orexigenic signaling in AgRP neurons. | PMID:26180086 | Diabetes |
| 2023 | High | CaMK1D is activated in AgRP/NPY neurons by ghrelin and mediates ghrelin-dependent food intake; CaMK1D deletion in AgRP/NPY (but not POMC) neurons confers resistance to ghrelin, reduces body weight, and protects against diet-induced obesity; mechanistically, CaMK1D loss attenuates CREB phosphorylation and CREB-dependent AgRP/NPY neuropeptide expression in projections to the PVN. | PMID:37277610 | Nature metabolism |
| 2023 | High | Asprosin activates AgRP neurons via binding to Ptprd (protein tyrosine phosphatase receptor δ); intracellularly, this activates small-conductance calcium-activated potassium (SK3) channels, with the SK3 current increasing upon asprosin deficiency and decreasing upon elevated asprosin. AgRP-specific SK3 deletion blocks asprosin-induced AgRP activation and hyperphagia; Ptprd knockout abolishes asprosin's effects on SK current and AgRP neuronal activity. | PMID:36812308 | Science advances |
| 2018 | High | Dlx1/2 transcription factors repress AgRP neuronal identity by directly binding and repressing expression of Otp, a transcription factor required for AgRP neuron generation; Dlx1/2-deficient mice show loss of GHRH neurons and an increase in AgRP neurons, while Otp is required for AgRP neuron generation. | PMID:29795232 | Nature communications |
| 2020 | Medium | AgRP neurons inhibit lateral hypothalamic orexin neurons via GABA, forming an inhibitory AgRP→orexin circuit; chemogenetic suppression of AgRP neurons increases innate avoidance behavior in an orexin receptor-dependent manner, and optogenetic evidence directly demonstrates GABAergic connectivity. | PMID:32667686 | The Journal of physiology |
| 2017 | Medium | Agrp neuron electrical and biochemical hyperactivity induced by dietary doses of ethanol in brain slices is required for ethanol-induced overeating in vivo; chemogenetic suppression of Agrp neurons in single-housed mice prevents ethanol-induced overconsumption. | PMID:28072397 | Nature communications |
| 2022 | High | NPY originating specifically from AgRP neurons controls feeding via NPY1R (mediating increased food intake and respiratory quotient) and controls energy expenditure and locomotion via NPY2R, as demonstrated by conditional Npy deletion in AgRP neurons with selective receptor ligand rescue experiments. | PMID:35167990 | Molecular metabolism |
| 2023 | High | MC3R expression within AgRP neurons is required for normal activation of AgRP neurons in response to fasting, cold exposure, or ghrelin; conditional MC3R knockout in AgRP neurons abolishes these activations while leaving inhibitory responses (food detection) intact, demonstrating MC3R acts cell-autonomously at the AgRP soma to relay hormonal and neuronal energy-need signals. | PMID:37792535 | Cell reports |
| 2020 | Medium | Central α-klotho suppresses NPY/AgRP neuron activity at least in part by enhancing miniature inhibitory postsynaptic currents; this effect is mediated through FGFR1 signaling and PI3K, and mechanistically involves phosphorylation of AKT, ERK, and FOXO1 with consequent blunting of AgRP gene transcription. | PMID:32332158 | Diabetes |
| 2017 | Medium | Heparin increases food intake and AgRP release by stimulating AgRP neurons; mechanistically, heparin competes with insulin for insulin receptor binding on AgRP neurons, thereby inhibiting FoxO1 activity to promote AgRP release. | PMID:28877477 | Cell reports |
| 2023 | High | Daily AgRP neuron activity follows the circadian rest-activity cycle via a process requiring an intact suprachiasmatic nucleus (SCN) and synchronization by light, rather than acting primarily as a food-deprivation counter; imposing novel feeding patterns resynchronizes AgRP neuron activity rhythm and drives anticipatory behavior through DMHPDYN neurons. | PMID:37957320 | Nature neuroscience |
| 2019 | Medium | AGRP neurons modulate fasting-induced anxiolytic effects; chemogenetic activation of AgRP neurons reduces anxiety in fed mice, while chemogenetic inactivation reduces fasting-induced anxiolysis, establishing that AgRP neuron activity is necessary and sufficient for the anxiolytic component of fasting. | PMID:30850579 | Translational psychiatry |
| 2022 | Medium | Food-induced dopamine release in the arcuate nucleus acts via dopamine receptor D1 (Drd1) expressed in AgRP/NPY neurons to promote feeding; Drd1 deletion in AgRP/NPY neurons attenuates foraging and refeeding of high-fat diet, while stimulation of Drd1+AgRP/NPY co-expressing neurons induces voracious feeding. | PMID:36450244 | Cell reports |
| 2021 | Medium | Cold-responsive neurons in the medial preoptic area (mPOA) make excitatory synapses onto ARCAgRP neurons; inhibition of either ARCAgRP neurons or ARC-projecting mPOA neurons attenuates cold-evoked feeding, while activation of the mPOA-to-ARC projection increases food intake, defining an mPOA→ARCAgRP neural pathway for cold-evoked feeding. | PMID:34380037 | Cell reports |
| 2015 | Medium | AgRP neurons regulate bone mass; impairment of AgRP neuronal function (via Ucp2 deletion, early postnatal neuron ablation, or Sirt1 deletion in AgRP neurons) causes osteopenia; this effect is independent of leptin receptor signaling in AgRP neurons and is mediated by suppression of sympathetic tone, as reversal of sympathetic suppression rescues osteopenia in AgRP-Sirt1 KO mice. | PMID:26411686 | Cell reports |
| 2023 | Medium | The mouse Agrp gene has three distinct promoter/enhancer regions directing transcription of separate Agrp transcripts; one region (Agrp-B) is regulated by bile acids. AGRP-B-expressing cells are located in pituitary pars tuberalis endocrine cells and folliculostellate cells, co-express diacylglycerol lipase B, and are distinct from hypothalamic AgRP neurons. Chemogenetic inhibition of AGRP-B cells improves glucose tolerance by enhancing glucose-stimulated insulin secretion. | PMID:36787185 | The Journal of clinical investigation |
| 2023 | Medium | Hypothalamic AgRP neurons exert immunoregulatory control over systemic TNF-α release during endotoxemia; chemogenetic activation of AgRP neurons reduces acute TNF-α release, and this effect requires glucocorticoid receptor expression in AgRP neurons; glucocorticoid receptor deletion from AgRP neurons prevents endotoxemia-induced neuronal desensitization and counteracts fasting-induced TNF-α suppression. | PMID:36182699 | Current biology |
| 2024 | Medium | Iron overload in AgRP neurons (mediated by transferrin receptor 1, Tfrc) promotes obesity by increasing AgRP neuron activity; mechanistically, iron overload activates oxidative stress, endoplasmic reticulum stress, NF-κB signaling, and SOCS3 expression, impairing insulin and leptin sensitivity in AgRP neurons. | PMID:38460132 | Cell reports |
| 2017 | Medium | PDK1-FoxO1 signaling in AgRP neurons controls bone metabolism via the GHRH-GH-IGF-1 axis; AgRP-neuron-specific PDK1 knockout reduces bone mineral density, stature, plasma GH and IGF-1, and GHRH mRNA, and these defects are rescued by expression of a transactivation-defective FoxO1 (Δ256) in the same neurons. | PMID:28462077 | Molecular metabolism |
| 2012 | Low | Phylogenetic analysis identifies AgRP as the most distantly related member of the Agouti-like peptide family, splitting from a common ancestor before ASIP and A2 diverged; A2 sequences (including ASIP2/AgRP2) reside in a chromosomal region syntenic with Hsa 8, and novel Agouti-like homologues with the C-x(6)-C-C motif were identified in arthropods and fungi. | PMID:22815886 | PloS one |
| 2024 | Medium | miR-33 expressed in AgRP neurons controls multiple bioenergetic processes including mitochondrial biogenesis and fatty acid metabolism; loss of miR-33 leads to increased feeding and obesity, with identified miR-33 target genes in these pathways serving as regulatory nodes for AgRP neuron activation. | PMID:38459068 | Nature communications |
| 2019 | Medium | Insulin receptor signaling in AgRP neurons is required for hepatic insulin action: mice lacking insulin receptor in AgRP neurons (AgRP IR KO) exhibit impaired ability of insulin to suppress hepatic glucose production, but unaltered adipose tissue lipolysis regulation. | PMID:28385803 | Diabetes |
| 2023 | Medium | Microglia regulate postnatal development of AgRP neurons by engulfing perineuronal net (PNN) components surrounding AgRP neurons; microglial depletion during a critical postnatal period increases AgRP neuron number and fiber density, enhances leptin sensitivity in the ARC, and increases neonatal feeding, identifying PNN plasticity as the mechanistic link. | PMID:38001338 | Molecular psychiatry |

## Citations

- PMID:14709799
- PMID:15345681
- PMID:16604086
- PMID:21211531
- PMID:21364278
- PMID:22815886
- PMID:26180086
- PMID:26411686
- PMID:27321921
- PMID:28072397
- PMID:28385803
- PMID:28462077
- PMID:28512117
- PMID:28531318
- PMID:28877477
- PMID:29795232
- PMID:30659173
- PMID:30850579
- PMID:31033437
- PMID:31792207
- PMID:32332158
- PMID:32667686
- PMID:34380037
- PMID:35167990
- PMID:36182699
- PMID:36189793
- PMID:36450244
- PMID:36787185
- PMID:36812308
- PMID:37075752
- PMID:37277610
- PMID:37792535
- PMID:37957320
- PMID:38001338
- PMID:38459068
- PMID:38460132
