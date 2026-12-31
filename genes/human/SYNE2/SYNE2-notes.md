# SYNE2 (nesprin-2) review notes

## Session 2026-09-27 (claude-code)

Sources: UniProt Q8WXH0, cached GOA publications, PMID:19874786, PMID:32619477,
PMID:39115447 (newly cached; PubMed-verified via eutils), SYNE2-deep-research-falcon.md.

Key biology:
- Giant isoform: CH-domain actin binding [source: PMID:12118075 "Domain analysis shows that the actin-binding domain binds to Factin in vitro"].
- KASH binds SUN1/SUN2 promiscuously [source: PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2."].
- TAN lines with SUN2 couple nucleus to retrograde actin flow [PMID:20724637].
- Motor coupling for neuronal nuclear migration: BICD2-dynein [PMID:32619477]; 2024 work
  [source: PMID:39115447 "Nesprin-2 recruits dynein-dynactin-BicD2 independently of the nearby kinesin-binding LEWD motif."]
  and "Both motor binding sites are required to rescue nuclear migration defects caused by the loss of function of Nesprin-2."

Decisions of note:
- Meiotic LINC complex (GO:0034993) rows MODIFIED to non-meiotic parent GO:0106094.
- Protein binding: LMNA row MODIFIED to lamin binding; the rest REMOVED (SUN binding is captured
  by GO:0140444 and LINC complex membership).
- NEW GO:0021817 nucleokinesis (ISS from rat/mouse data, PMID:32619477, PMID:19874786, PMID:39115447).
- HPA intermediate filament cytoskeleton row UNDECIDED (image not evaluable; no mechanism).

Points for the nucleokinesis module:
- Module says BICD2 binds the nesprin-2 LEWD motif. PMID:32619477 interpreted the LEWD (LEAA)
  mutation as mainly affecting dynein recruitment, but PMID:39115447 shows LEWD is the
  kinesin-1 (KLC) site and dynein-dynactin-BicD2 binds independently via Spindly/CC1-like motifs.
- Module says kinesin-1 restrains nuclear movement (inhibition accelerates migration; cortex,
  PMID:32619477). In cerebellar granule neurons PMID:39115447 finds both motor-binding sites are
  required and kinesin contributes productively; the relationship appears cell-type dependent.

## 2026-11-03 ORGANELLES batch 4 (mitochondrion rows)

- Rows: GO:0005739 IDA (PMID:15671068) and IEA (GO_REF:0000044, SL-0173), located_in. Both stay KEEP_AS_NON_CORE; reasons extended.
- PMID:15671068 is abstract-only in the cache and Europe PMC has no full text. Immunogold EM with three epitope antibodies [source: PMID:15671068 "detected nesprin-2 isoforms at multiple locations including intranuclear foci, both membranes of the NE, mitochondria, sarcomeric structures and plasma membrane foci"]. The curator's organelle call is deferred to (rule 2).
- UniProt lists "Mitochondrion." without an evidence tag, beside locations tagged with PMID:15671068; the SL-0173 mapping is sound.
- Outcome: root only. The KASH tail anchor is placed by UniProt in the outer nuclear and SR membranes, not mitochondria; nothing resolves a mitochondrial sub-compartment or the isoform involved.

## 2026-12-12 MECHANOBIOLOGY Batch C alignment

- SYNE2 is the best defined actin/TAN-line KASH anchor in the Batch C LINC layer. Keep the direct molecular
  function as GO:0140444 cytoskeleton-nuclear membrane anchor activity at GO:0005640 nuclear outer membrane,
  with GO:0106094 LINC complex membership and the existing nuclear-migration process rows.
- PMID:20724637 used mouse NIH3T3 fibroblasts to show nesprin-2G and SUN2 TAN lines linking the nucleus to
  retrograde dorsal actin cables; the paper explicitly interprets those arrays as transmitting retrograde
  actin-flow force to the nucleus. This supports LINC force transmission and GO:0031022 nuclear migration
  along microfilament, not first-step GO:0050982 detection of mechanical stimulus.
- PMID:18396275 supports the shared LINC bridge through KASH2 binding to SUN1/SUN2 and through bulk LINC
  disruption weakening fibroblast mechanical stiffness. Treat ESCRT-mediated counteraction of nesprin-2G
  mechanical force during nuclear-envelope repair (PMID:34818527) as a peripheral interaction context unless
  a row specifically addresses nuclear-envelope repair.

## Load across nesprin-2G during nuclear force transmission

Arsenovic et al. measured tension with a FRET biosensor for nesprin-2G.
The abstract links that load to contractility [source: PMID:26745407 "the forces across nesprin-2G are dependent on actomyosin contractility and cell elongation"].
The human comparison also used the reporter [source: PMID:26745407 "nesprin-2G tension is reduced in fibroblasts from Hutchinson-Gilford progeria syndrome patients"].
These measurements characterize the reporter. The construct design, headless
control and baseline cell line are the subjects of the full-text request.

Luxton et al. tested the coupling in mouse NIH3T3 fibroblasts. Depleting
nesprin-2G uncoupled rearward nuclear movement from moving dorsal actin cables
[source: PMID:20724637 "nuclei in nesprin2G-depleted fibroblasts barely moved"]
[source: PMID:20724637 "nesprin2G is not required for the organization or retrograde transport of dorsal cables"]. An actin-binding mini-nesprin restored positioning
[source: PMID:20724637 "The centrosome and nuclear defects in nesprin2G-depleted cells were rescued by expression of GFP-mini-N2G"]. These Results support
the mouse-to-human transfer of nuclear migration along microfilament (GO:0031022).
Together the studies support force transmission through the cytoskeleton–nuclear
membrane anchor (GO:0140444). The assays establish the anchor’s role in
carrying force. Whether nesprin-2G initiates a sensory response is a separate
question.

## Cyclic stretch in primary human dermal fibroblasts

Xu et al. compared fibroblasts from healthy skin with myofibroblasts from hypertrophic scars. [source: PMID:34558192 "Myofibroblasts and fibroblasts were isolated from HTS and healthy skin tissues of the same patient."] [source: PMID:34558192 "After the cell model was confirmed, fibroblasts transfected with siRNA targeting human Nesprin-2 were exposed to cyclic stretch."] [source: PMID:34558192 "Fibroblasts were exposed to cyclic stretch with 10% magnitude and a frequency of 0.1 Hz for 3 days, 5 days, and 7 days, respectively."]

At day 5, Figure 3 compares stretched fibroblasts (SF), knockdown cells under the same stretch (SF + siRNA), and unstretched scar myofibroblasts (USM). The knockdown reduced α-SMA mRNA and the levels of collagen I and TGF-β1 in the culture supernatant. [source: PMID:34558192 "The mRNA expression levels of α‐SMA, Nesprin‐2 and lamin A/C in SF + siRNA was lower than those in SF and USM at day 5 (all, P < 0.05, n = 3)."] [source: PMID:34558192 "The SF + siRNA at day 5 produced significantly lower levels of collagen type I and TGF‐β1 than those in SF and USM at day 5 (all, P < 0.05, n = 3)."]

Figure 3A also shows lower proliferation in the knockdown group, limiting interpretation of the protein output per cell. [source: PMID:34558192 "The proliferation ability of SF transfected with siRNA (SF + siRNA) was lower than that in SF and USM at day 5 (P < 0.05, n = 3) (Figure 3A)."]

The human knockdown supports GO:0071260 at gene level. A separate tension reporter establishes that the giant form can carry load. [source: PMID:26745407 "To directly measure forces across the LINC complex, we generated a fluorescence resonance energy transfer-based tension biosensor for nesprin-2G, a key structural protein in the LINC complex, which physically links this complex to the actin cytoskeleton."] [source: PMID:26745407 "Using this sensor we show that nesprin-2G is subject to mechanical tension in adherent fibroblasts, with highest levels of force on the apical and equatorial planes of the nucleus."] Banerjee et al. independently observed impaired load-responsive transcription in their murine myocardial study. [source: PMID:24586179 "Loss of Nesprin 1 or 2, or both, led to impairment of gene expression changes in response to biomechanical stimuli."]

Ciucci et al. use the term mechanosensor in a cardiac setting. [source: PMID:42024763 "These changes affect chromatin accessibility at proliferation-related loci, with Nesprin-2 identified as a key mechanosensor."] The abstract does not specify which experimental system or SYNE2 perturbation distinguished initial force detection from transmission. The proposed dermal-fibroblast row concerns the measured response.

QuickGO, 2026-12-30. The exact GO:0071260 term was absent on human SYNE2 (Q8WXH0), SYNE1 (Q8NF91) and SUN2 (Q9UH99). Human PECAM1 (P16284) carries it with IMP. The GO definition includes a change in cellular state or activity after a mechanical stimulus. Cyclic stretch was applied to dermal fibroblasts, so the muscle-stretch term GO:0035994 does not describe the assay. No retained biological-process term or proposed replacement in the SYNE2 review entails GO:0071260 through is_a or part_of. The LINC module describes force transmission at the anchor, and the GO-CAM index has no activity for Q8WXH0.
