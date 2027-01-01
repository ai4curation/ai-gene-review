# PIEZO2 curation notes

## 2026-11-27

Deep research via Falcon with the Perplexity Lite fallback was attempted, but
both providers were unavailable in this checkout. The review was assembled
manually from GOA, UniProt, the mouse UniProt record that donates the ISS
rows, and primary cached papers.

PIEZO2 is a direct mechanotransduction channel. Coste et al. 2010 cloned mouse
Piezo2 from dorsal-root-ganglion neurons and found that heterologous Piezo2
drives mechanically activated nonselective cation currents in N2A and HEK293T
cells [source: PMID:20813920 "N2A and HEK293T cells transfected with Piezo2 and gene encoding GFP showed large MA currents"]. The same paper placed endogenous
Piezo2 in mouse DRG neurons and showed that Piezo2 siRNA selectively reduced
rapidly adapting mechanically activated currents [source: PMID:20813920 "specifically and significantly reduced in neurons transfected with Piezo2 siRNA"].

The transferred mouse sensory rows are supported by several native-cell
experiments:

- Woo et al. 2014 found that Piezo2 is expressed in mouse Merkel cells and that
  epithelial Piezo2 loss abolishes their poking-evoked mechanically activated
  currents [source: PMID:24717433 "none of Piezo2-deficient Merkel cells (n=13) showed MA currents"].
- Ranade et al. 2014 localized Piezo2 to a broad set of low-threshold
  mechanoreceptor endings and showed that deleting Piezo2 from adult sensory
  neurons and Merkel cells removes most rapidly adapting DRG mechanically
  activated currents and severely impairs light-touch behavior
  [source: PMID:25471886 "mice lacking Piezo2 in both adult sensory neurons and Merkel cells exhibit a profound loss of touch sensation"].
- Woo et al. 2015 found Piezo2 at muscle-spindle and Golgi-tendon-organ
  proprioceptive endings and showed that Piezo2-deficient proprioceptive
  neurons mostly lose rapidly adapting mechanically activated currents and
  stretch-evoked muscle-afferent activity [source: PMID:26551544 "a dramatic decrease in stretch-sensitive neuronal activity in proprioceptive muscle afferents ex vivo"].

Human biallelic PIEZO2 loss-of-function papers support the same somatosensory
reading as the mouse loss-of-function work: Chesler et al. 2016 found selective
loss of discriminative touch and profound loss of proprioception in two patients
with compound-inactivating variants [source: PMID:27653382 "Each patient carried compound-inactivating variants in PIEZO2, and each had a selective loss of discriminative touch perception"], and Mahmud et al. 2017 reported a
homozygous truncating PIEZO2 variant in three siblings with proprioception and
touch-sensation deficits [source: PMID:27607563 "These siblings also displayed deficits in proprioception and touch sensation"].

The hair-cell stereocilium and cuticular-plate rows come from Lee et al. 2024,
which reported Pz1/Pz2 signal at stereocilia and cuticular plate membranes and
argued that Piezo channels may be components of the hair-cell MET complex
[source: PMID:38228630 "co-localize at the tips and sides of stereocilia and cuticular plate membranes"]. This is retained as a non-core compartment because mouse
Piezo2's dominant force-sensing biology remains somatosensory and
proprioceptive.

## 2026-12-17 — Muscle spindle stretch and proprioception

Woo et al. separated failure to detect stretch from failure to fire. Muscle
afferent stretch responses fell after Piezo2 loss [source: PMID:26551544 "a dramatic decrease in stretch-sensitive neuronal activity in proprioceptive muscle afferents ex vivo"], while depolarizing current still evoked spikes
[source: PMID:26551544 "action potentials could be elicited in all WT and Piezo2 cKO neurons by current injection"]. Espino et al. isolated a subsequent step in
mouse spindle afferents. Sensory-neuron Scn1a deletion impaired sustained
firing [source: PMID:36278870 "action potential failures during static muscle stretch; conversely, afferent responses to dynamic vibrations were unaffected."].

In two people with PIEZO2 deficiency, the passive joint movement task directly
tested proprioception [source: PMID:27653382 "the PIEZO2-deficient patients identified the direction of the movements with 40 to 60% accuracy, a rate no better than chance"]. This supports the human GO:0019230 IMP row. The receptor current and
sustained-firing experiments in the module are mouse experiments.

[Muscle spindle stretch module](../../../modules/piezo2_muscle_spindle_stretch.yaml)

## Renal blood-flow detection

Hill et al. observed smaller juxtaglomerular calcium oscillations and elevated plasma renin after renin-lineage Piezo2 deletion in mice. Ren1c-Cre also reaches efferent arteriolar cells. Their human kidney experiment detected PIEZO2 and PDGFRB transcripts in the cortex. It provides evidence for expression in the tissue. [Hill et al., Figures 3, 4 and S3](https://doi.org/10.1016/j.cell.2025.11.013)

Nagalakshmi et al. found comparable basal renin in Ren1d-Cre mutants and controls. In a separate experiment, they deleted Piezo2 in adult juxtaglomerular cells with inducible Akr1b7-Cre and constricted the aorta between the renal arteries. Mutants retained the renal renin response to the pressure difference at 72 hours. That endpoint leaves open an earlier effect on calcium. The drivers and readouts differ across the studies. Neither experiment identifies the amount of arteriolar blood flow as the specific input to PIEZO2 in juxtaglomerular cells. The mouse evidence therefore falls short of the human GO:0002000 transfer. [Nagalakshmi et al., Figures 2 and 4](https://doi.org/10.1042/CS20242089) · [GO:0002000](https://www.ebi.ac.uk/QuickGO/term/GO:0002000)

## Discriminative touch in humans

Chesler et al. tested two people with biallelic inactivating PIEZO2 variants. On glabrous skin, controls distinguished one point from two points spaced 10–13 mm apart on every trial. The patients were correct on 40% of trials, consistent with chance. Both detected slow brushing on the hairy forearm on every trial. GO:0050975 describes the perceptual task and allows for this preserved sensitivity. The passive joint movement task in the same study measures proprioception separately. [Chesler et al., Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911918/)

Schrenk-Siemens et al. reported loss of mechanosensitivity after PIEZO2 deletion in human stem cell-derived touch receptors. Nickolls et al. found that induced sensory neurons from two patients and an independent PIEZO2 knockout were insensitive to mechanical stimulation. Correcting PIEZO2 in the second patient's line restored rapidly adapting current. The authors report chromosome 18 isodisomy in corrected clones, a qualification on that comparison. These cellular studies identify the transduction step that supplies tactile input. The perception annotation rests on the human behavioral experiment. [Schrenk-Siemens et al.](https://pubmed.ncbi.nlm.nih.gov/25469543/) · [Nickolls et al., Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC7059559/)

QuickGO distinguishes detection at the receptor (GO:0050976, part_of GO:0050975) from perception of touch (GO:0050975). The broader GO:0050974 detection row retained for the mouse transfer does not entail touch perception. The human TMC7 GO-CAM models inhibition of the channel, and the muscle-spindle module models proprioceptive stretch transduction. Neither describes the cutaneous discrimination task. [QuickGO touch term](https://www.ebi.ac.uk/QuickGO/term/GO:0050975)

Exact-term QuickGO searches on 2026-12-31 found no human GO:0050975 records for PIEZO1, PIEZO2, TMEM87A or KCNK4. Human P2RX4 carries that term by ISS and fly nompC by IMP. Human TMEM87A carries the receptor-detection term GO:0050976 by IMP. These comparisons distinguish annotation of a reported sensory task from annotation of receptor activity.
