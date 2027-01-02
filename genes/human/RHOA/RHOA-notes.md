# RHOA (human, P61586) curation notes

Deep research providers were unavailable in this environment; evidence below is from cached
publications and the UniProt record.

## Localization (benchmark-relevant)
- RHOA is **intracellular**: UniProt `SUBCELLULAR LOCATION: Cell membrane; Lipid-anchor; Cytoplasmic
  side.` plus cytosol (RhoGDI-bound), cell cortex, cleavage furrow, midbody, apical junction complex
  and postsynapse. It is not surface-exposed.
- `GO:0009898 cytoplasmic side of plasma membrane` accepted as the most precise membrane term;
  `cytoplasm` and `cell periphery` marked TOO_GENERAL; `cytoskeleton` modified to cell cortex +
  cleavage furrow (RHOA regulates rather than constitutes the cytoskeleton).
- Equatorial cortex recruitment: UniProt "Translocates to the equatorial region before furrow
  formation in a ECT2-dependent manner."

## Core functions
1. GTPase switch driving actomyosin contractility: "Regulates a signal transduction pathway linking
   plasma membrane receptors to the assembly of focal adhesions and actin stress fibers".
2. Cleavage furrow specification and cytokinesis: "Involved in a microtubule-dependent signal that
   is required for the myosin contractile ring formation during cell cycle cytokinesis";
   "Plays an essential role in cleavage furrow formation."
3. Apical junction assembly in epithelia: "Required for the apical junction formation of
   keratinocyte cell-cell adhesion".
- Postsynaptic actin remodelling retained as accepted process/location rows
  "Local, persistent activation of Rho GTPases during plasticity of single dendritic spines" (PMID:21423166).

## Review decisions
- 54 generic `GO:0005515` rows REMOVEd under the protein-binding policy; myosin binding and protein
  kinase binding retained as informative.
- `GO:0090324 negative regulation of oxidative phosphorylation` and `GO:1903427 negative regulation
  of ROS biosynthetic process` marked over-annotated (electronically transferred, no mechanism).
- Numerous tissue/organismal outputs (bone, tooth, T-cell development, angiogenesis, valve
  formation) kept as non-core.

## 2026-11-24 ORGANELLES endosome batch 2

- One GO:0005768 endosome row (IMP, PMID:19887681, AgBase); no stage rows. The paper (full text
  cached) is about the Salmonella effector SseJ. Its only endosome observation is constitutively
  active RhoA G14V co-transfected with SseJ on the enlarged endosomal compartment that ectopic
  SseJ creates [source: PMID:19887681 "We found that when cotransfected, CA RhoA and SseJ colocalized as expected, and the endosomal compartments appeared enlarged (Fig. S2) as compared to cells expressing SseJ alone."]; wild-type myc-RhoA stayed evenly distributed.
- Verdict: KEEP_AS_NON_CORE to MARK_AS_OVER_ANNOTATED (readable source, perturbed-only line,
  the only endosome claim). The GO:0031982 vesicle IDA row from the same paper kept its action,
  but its reason no longer cites an endosomal localization; it may deserve the same scrutiny in
  a vesicle pass.

## Endothelial RHOA activation by tension on JAM-A

Scott et al. used a magnet to pull on anti-JAM-A beads attached to human umbilical vein endothelial cells. After three minutes, a Rhotekin RBD pull-down showed an increase in active RHOA relative to beads alone (Figure 2A–D) [source: PMID:26985018 "Tension on anti–JAM-A coated beads increased RhoA activity, whereas addition of beads alone had no effect"]. Force on poly-L-lysine beads provided a control for pulling elsewhere on the cell surface [source: PMID:26985018 "tension on poly-l-lysine (PLL)–coated beads did not activate RhoA"].

Figure 5A–B places GEF-H1 and p115 RhoGEF between receptor loading and RHOA activation. Each single knockdown preserved the response [source: PMID:26985018 "However, knockdown of both GEFs concomitantly prevented RhoA activation in this system."]. Figure 2E–G separately measured stiffening during successive force pulses. C3 transferase and the ROCK inhibitor Y-27632 suppressed stiffening. Those inhibitor data establish pathway dependence and leave the individual ROCK isoforms unresolved.

The receptor bears the applied load. RHOA participates in the response as a downstream GTPase switch, consistent with the nucleotide-exchange and ROCK-output steps of the [Rho protein signal transduction module](../../../modules/rho_gprotein_signaling.yaml).

## Endothelial alignment under laminar flow

Wojciak-Stothard and Ridley applied laminar shear to subconfluent human umbilical vein endothelial cells. RhoA activity peaked early and fell below baseline within the next ten minutes. The N19RhoA perturbation inhibited retraction and alignment, while migration speed under flow was preserved. The perturbation is the basis for the IMP evidence code. The endogenous RhoA activity measurement provides a separate readout in the same cells. [source: PMID:12719476 "RhoA activity increased threefold at 5 min after exposure to shear stress, and then decreased sharply below control levels within the next 10 min (Fig. 2) ."] [source: PMID:12719476 "This shear stress–induced cell alignment was inhibited by N19RhoA, Y-27632, and N17Rac1 but not N17Cdc42 or LY294002, which is consistent with the effects on stress fiber alignment (Fig. 3 C and Fig. 4)."]

Song et al. tested the same signaling step in a microfluidic vessel. Compared with controls, HUVECs expressing dominant-negative RhoA-T19N aligned and elongated less under luminal flow. Their sprouting experiment tested interstitial flow through matrix. [source: PMID:23073300 "After reconfiguring the device to impart physiological shear stress in the microfluidic vessel lumen (Figure 1A, 3 dyn/cm2), HUVEC-T19N cells were less able to align and elongate in the direction of flow compared to HUVECCTRL cells (Figures 3A-D, p < 0.0001), in accordance with previously reported results."]

QuickGO exact-term checks on 2026-12-31 found no GO:0097700 row for human RHOA (P61586), RAC1 (P63000) or CDC42 (P60953). GNAS (P63092) and PKN2 (Q16513) each carry it by TAS from Reactome R-HSA-9856530, a single precedent for downstream signaling proteins. GO:0097700 has no stricter is_a/part_of descendants. Its ancestors include GO:0097699 and GO:0071499. The separate GO:0071260 proposal concerns force applied directly to JAM-A. The flow experiments leave the upstream force receptor unidentified.
