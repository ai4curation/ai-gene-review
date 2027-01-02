---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/OXT
affinage_run_date: 2026-06-10T05:19:53
uniprot_accession: P01178
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 17
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for OXT (human)

## Current model (mechanistic narrative)

OXT encodes the precursor of the nonapeptide hormone oxytocin (oxytocin-neurophysin I), a hypothalamic neuropeptide whose locus maps to chromosome 20p13 immediately adjacent to the vasopressin gene [PMID:1486803]. Mature oxytocin signals through the oxytocin receptor (OTR), a receptor pharmacologically distinct from the related V1a/V1b vasopressin receptors as shown by selective-antagonist dissection across pancreatic, dorsal-horn, and uterine systems [PMID:10409128, PMID:29169960]. OTR engagement drives Gq-type signaling: it triggers PIP2-dependent capacitative Ca2+ entry and inhibits the Kir7.1 inwardly rectifying K+ channel in retinal pigment epithelium [PMID:28603013], and stimulates phosphoinositide hydrolysis and downstream PGF2alpha secretion in myometrium during the follicular/luteolytic window [PMID:16143221]. Through these receptors oxytocin exerts broad physiological actions, including OTR-mediated inhibition of Adelta- and C-fiber nociceptive transmission in the medullary dorsal horn [PMID:29169960] and OTR-specific stimulation of pancreatic glucagon release [PMID:10409128]. Beyond the hypothalamo-pituitary axis, OXT and OTR are endogenously expressed in the enteric nervous system, where OTR localizes to the plasmalemma at enterocyte adherens junctions and to intrinsic primary afferent neurons in a developmentally regulated manner [PMID:19003903]. OXT transcription is tightly controlled at the chromatin and DNA level: G9a-mediated H3K9me2 represses the OXT promoter in the basolateral amygdala, where stress-induced derepression raises OXT and produces depression-like behavior reversible by exercise or OXT knockdown [PMID:25863961], and OXT promoter CpG methylation in humans tracks with attachment, social cognition, maternal behavior, and brain structure/function [PMID:27325757, PMID:30690225, PMID:34789725]. A functional promoter SNP altering an Oct-1 binding site directly modulates OXT transcriptional output [PMID:28290268].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1474165 Reproduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1988 | Medium | [Thr4,Gly7]oxytocin, when tritiated, labels oxytocin receptors selectively in rat hippocampal synaptic plasma membranes, mammary gland, and uterus with high affinity (Kd 1.0–2.0 nM) at a single population of receptor sites; competition experiments confirmed high affinity of arginine vasopressin for hippocampal OT receptors, with no tissue-specific discrimination between OT and AVP at mammary/uterine receptors regardless of Mg2+ concentration. | PMID:2827511 | The American journal of physiology |
| 1992 | High | The human OXT gene (encoding oxytocin-neurophysin I) was physically mapped to chromosome 20p13 by both radioactive and fluorescence in situ hybridization, and the OXT and ARVP genes were found to be linked on chromosome 20 separated by approximately 12 kb of intergenic sequence. | PMID:1486803 | Cytogenetics and cell genetics |
| 1999 | High | OT-induced glucagon release from perfused rat pancreas is mediated specifically through OT receptors (not V1a or V1b receptors), as demonstrated by selective abolition of OT (30 pM)-induced glucagon release by the OT-receptor antagonist L-366,948 but not by the V1a antagonist d(CH2)5[Tyr(Me)2]AVP; fluorescence microscopy confirmed OT receptor binding in islets of Langerhans. AVP-induced glucagon release operates through V1b receptors. | PMID:10409128 | The American journal of physiology |
| 2000 | Medium | Opioids (morphine, butorphanol tartrate, nociceptin/orphanin FQ) antagonize LiCl-induced conditioned taste aversion and suppress activation of hypothalamic OT and VP cells (in PVN and SON) as well as NTS neurons, as assessed by c-Fos immunohistochemistry, placing OT cells in the opioid-regulated aversive signaling pathway. | PMID:11004021 | American journal of physiology. Regulatory, integrative and comparative physiology |
| 2005 | Medium | In cyclic gilts, OT receptor (OTr) concentrations in endometrium and myometrium are low during the luteal phase and increase markedly during the follicular phase (up to 377 fmol/mg in endometrium at day 21). Endometrial OTr are undetectable in early pregnancy. OT stimulates PGF2α secretion only after initiation of luteolysis (days 15–17), and increases inositol phosphate accumulation in myometrial (but not endometrial) cells via functional OTr, indicating OT acts through phosphoinositide hydrolysis in myometrium but is not responsible for initiating luteal regression in pigs. | PMID:16143221 | Animal reproduction science |
| 2009 | High | OXT and OTR are endogenously expressed in the enteric nervous system (ENS); OTR immunoreactivity co-localized 100% with the neural marker Hu in postnatal day 3 myenteric plexus neurons and 71% in adult. Intrinsic primary afferent neurons are OTR-expressing. OTR protein localizes to the plasmalemma at enterocyte adherens junctions (by immunoelectron microscopy), and OT/OTR expression is developmentally regulated, peaking at postnatal day 7. OTR transcripts and protein were also detected in nodose ganglia. | PMID:19003903 | The Journal of comparative neurology |
| 2009 | Low | PCBs congeners (PCB 77, PCB 126, PCB 153) and their mixture Aroclor 1248 increase NP-I/OT gene (the OXT precursor) mRNA expression in bovine granulosa cells; DDT and DDE also increase NP-I/OT mRNA in granulosa cells. PCB 77 and PCB 153 increase NP-I/OT mRNA in luteal cells, as do DDE isomers. These xenobiotics also modulate expression of PGA (peptidyl glycine alpha-amidating monooxygenase), the terminal enzyme in the OXT biosynthetic pathway. | PMID:19383538 | Reproductive toxicology |
| 2010 | Low | Sexual experience and paternal experience in male mandarin voles increased OT immunoreactive neuron numbers in brain and were associated with increased alloparental behavior; OT expression changes correlated with altered ERα expression, implicating central OT-ERα interactions in parental behavior. | PMID:20678985 | Behavioural brain research |
| 2014 | Low | New father male mandarin voles had more OT-immunoreactive and TH-immunoreactive neurons, increased OTR mRNA in nucleus accumbens and medial amygdala, and higher D1R and D2R mRNA in nucleus accumbens compared to paired or virgin males, linking OT neuronal expression with dopamine system changes in brain regions regulating parental behavior. | PMID:25496756 | Hormones and behavior |
| 2014 | Medium | OXT and OXTR show coevolutionary signals in primates; three novel OXT sequence variants were identified in New World monkeys (including Leu8Pro), and molecular dynamics simulations showed these OXT variants share the same three low-energy conformations but differ in side chains. OXT position 8 significantly correlated with litter size (P=0.013). Several OXTR amino acid changes promote gain or loss of putative phosphorylation sites affecting receptor internalization/desensitization. | PMID:25535371 | Proceedings of the National Academy of Sciences of the United States of America |
| 2015 | High | G9a histone methyltransferase suppresses OXT (and AVP) expression in the basolateral amygdala (BLA) via H3K9me2 at the OXT promoter. Chronic restraint stress reduced G9a and H3K9me2 levels at the OXT promoter, increasing OXT expression and producing depression-like behavior. Conversely, exercise restored G9a and H3K9me2, suppressing OXT expression and reversing depressive behavior. siRNA knockdown of OXT transcripts in BLA blocked stress-induced depressive behavior, and stereotaxic injection of an OXT receptor agonist in BLA induced depression-like behavior. | PMID:25863961 | Molecular neurobiology |
| 2016 | Medium | Lower OXT promoter DNA methylation in humans (measured in saliva) was associated with more secure attachment styles, improved emotional facial expression recognition, greater superior temporal sulcus activity during social-cognitive fMRI tasks, and larger fusiform gyrus gray matter volume, establishing that epigenetic modification of the OXT structural gene locus is linked to multiple dimensions of sociability. | PMID:27325757 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | Oxytocin dose-dependently inhibits nociceptive neuronal firing (Aδ- and C-fiber-evoked activity) in the medullary dorsal horn (Sp5c/C1) via OT receptor (OTR) activation; this antinociceptive effect was abolished by the selective OTR antagonist L-368,899 but was unaffected by the V1A receptor antagonist SR49059, establishing OTR as the mediating receptor for this analgesic effect. | PMID:29169960 | Neuropharmacology |
| 2017 | Medium | OXT activates its receptor (OXTR) in retinal pigment epithelium (RPE), triggering capacitative Ca2+ entry (CCE) through a PIP2-dependent mechanism. The activated OXTR inhibits the Kir7.1 inwardly rectifying potassium channel, an important mediator of subretinal waste transport and K+ homeostasis. This was demonstrated using an established human RPE cell line and a HEK293 heterologous OXTR expression system with pharmacological Ca2+ signaling inhibitors. | PMID:28603013 | Cellular signalling |
| 2017 | Medium | A SNP (g.438T>C) in the goat/sheep OXT promoter alters a putative Oct-1 transcription factor binding site; luciferase reporter assay confirmed that the C variant significantly reduces OXT promoter transcriptional activity, identifying a functional regulatory polymorphism in the OXT gene. | PMID:28290268 | The Journal of dairy research |
| 2019 | Medium | OXT promoter DNA methylation in maternal peripheral blood exhibits dynamic changes during pregnancy (decreasing from early to mid-pregnancy, stable thereafter); higher OXT promoter methylation in late pregnancy predicted greater maternal intrusiveness (a dimension of maternal behavior) at 6 months postpartum, linking epigenetic OXT regulation to postpartum maternal behavior. | PMID:30690225 | Psychoneuroendocrinology |
| 2021 | Medium | In maltreated children, OXT promoter hypermethylation (measured in saliva DNA) was negatively correlated with gray matter volume in the left superior parietal lobule and with right putamen activation during a reward task; physical abuse during ages 5–8 was the most influential contributor to OXT hypermethylation, suggesting that traumatic stress epigenetically silences OXT and dysregulates reward and visual association brain circuits. | PMID:34789725 | Translational psychiatry |

## Citations

- PMID:10409128
- PMID:11004021
- PMID:1486803
- PMID:16143221
- PMID:19003903
- PMID:19383538
- PMID:20678985
- PMID:25496756
- PMID:25535371
- PMID:25863961
- PMID:27325757
- PMID:2827511
- PMID:28290268
- PMID:28603013
- PMID:29169960
- PMID:30690225
- PMID:34789725
