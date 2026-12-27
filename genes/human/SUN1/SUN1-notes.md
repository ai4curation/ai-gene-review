# SUN1 review notes

## 2026-09-27 (claude-code)

Sources: UniProt O94901, cached GOA-cited publications, PMID:19874786, PMID:17724119, SUN1-deep-research-falcon.md.

- Type II INM protein [PMID:17724119 "Topological analyses indicate that Sun1 is a type II integral protein of the INM"].
- Binds KASH of nesprins 1-3 [PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2"].
- SUN1-KASH1/4/5 6:6 structures [PMID:33393904 "SUN1-KASH4, SUN1-KASH5, and SUN1-KASH1 form 6:6 complexes in solution"]; SUN1-KASH6 9:6 [PMID:38291267].
- Nucleokinesis/INM, redundant with SUN2 [PMID:19874786 "We show that SUN1 and SUN2 redundantly form complexes with Syne-2 to mediate the centrosome-nucleus coupling during both INM and radial neuronal migration in the cerebral cortex"].
- NPC distribution [PMID:17724119 "Cells that are either depleted of Sun1 by RNA interference or that overexpress dominant-negative Sun1 fragments exhibit clustering of NPCs"].
- Deep research (Falcon) agrees: core = LINC INM anchor; also NPC/mRNA export (NXF1), meiotic telomere tethering via KASH5, laminopathy modifier. Used as retrieval support only.

Term notes
- GO:0034993 (meiotic LINC) is_a GO:0106094 (verified QuickGO). Rows from somatic SUN-KASH papers were MODIFIED to GO:0106094;
  IBA/ARBA and the SUN1-KASH5 structure row kept at GO:0034993 because SUN1 has a genuine meiotic role.
- PMID:22632968 and PMID:33058875 are SUN2 structural papers (full text); SUN1 not directly assayed.
- No KASH-domain-binding MF term exists; SUN-KASH protein binding rows modified to GO:0140444.

## 2026-12-12 MECHANOBIOLOGY Batch C alignment

- SUN1 belongs in the nuclear force-transmission layer of the mechanobiology project. Its core mechanical
  role is the inner-nuclear-membrane half of the LINC bridge: luminal SUN domains bind KASH peptides from
  outer-nuclear-membrane nesprins, while nucleoplasmic SUN1 contacts lamins and other nuclear structures.
  Keep the direct molecular function at GO:0140444 cytoskeleton-nuclear membrane anchor activity.
- PMID:18396275 supports SUN1/2-KASH1/2/3 binding and shared LINC-dependent fibroblast stiffness; it perturbs
  all SUN/KASH LINC bridges and should not be expanded to SUN1-specific detection of mechanical stimulus.
  PMID:33393904 directly supports 6:6 SUN1-KASH1/4/5 complexes, including the meiotic SUN1:KASH5 branch.
- The inherited human GO:0009612 response to mechanical stimulus row traces to a rat IEP row from PMID:24036726.
  The abstract-only rat source reports increased SUN1 protein abundance after mandibular distraction
  osteogenesis, along with FAK1, NESPRIN1, LAMIN A/C, BMP-2, SMAD1 phosphorylation and alkaline phosphatase.
  That is a distal expression response, so the row is MARK_AS_OVER_ANNOTATED rather than evidence that SUN1
  itself performs a defined response-to-mechanical-stimulus process. SUN1-specific knockdown/rescue data
  point to reverse force transmission through the LINC anchor, not a separate broad response BP; no GO:0050982
  detection of mechanical stimulus row should be added from the current evidence.

## 2026-12-18 Nuclear positioning and cell-generated traction

Ueda et al. measured the force HeLa cells exerted on deformable silicone. SUN1 depletion reduced
substrate wrinkling and impaired vinculin recruitment to focal adhesions [PMID:35663386 "the loss of
SUN1 suppressed the formation of wrinkles, indicating the significantly decreased contractile forces in
SUN1-depleted cells"]. This identifies a role in generating traction. The rat mandibular loading
experiment that underlies the human GO:0009612 projection measured the abundance of SUN1 in tissue
[PMID:24036726]. Neither measurement establishes a loading-evoked activity of SUN1.

Zhu et al. used centrifugation to separate the two directions of homeostatic nuclear positioning in
mouse wound-edge fibroblasts. Human SUN1 restored forward recentering after Sun1 knockdown. This
movement depends on nesprin-2G, dynein and microtubules. The study also tested the positioning
mechanism in undisturbed cells [PMID:28988861 "Both activities were necessary to maintain nuclear
position in uncentrifuged cells."]. Paralog specificity in this assay is compatible with overlapping
SUN1 and SUN2 functions during cortical neuronal migration [PMID:19874786].
