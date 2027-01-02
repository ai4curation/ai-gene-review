# SUN1 review notes

## 2026-09-27 (claude-code)

Sources: UniProt O94901, cached GOA-cited publications, PMID:19874786, PMID:17724119, SUN1-deep-research-falcon.md.

- Type II INM protein [source: PMID:17724119 "Topological analyses indicate that Sun1 is a type II integral protein of the INM"].
- Binds KASH of nesprins 1-3 [source: PMID:18396275 "the KASH domains of Nesprins 1, 2 and 3 interact promiscuously with luminal domains of Sun1 and Sun2"].
- SUN1-KASH1/4/5 6:6 structures [source: PMID:33393904 "SUN1-KASH4, SUN1-KASH5, and SUN1-KASH1 form 6:6 complexes in solution"]; SUN1-KASH6 9:6 [PMID:38291267].
- Nucleokinesis/INM, redundant with SUN2 [source: PMID:19874786 "We show that SUN1 and SUN2 redundantly form complexes with Syne-2 to mediate the centrosome-nucleus coupling during both INM and radial neuronal migration in the cerebral cortex"].
- NPC distribution [source: PMID:17724119 "Cells that are either depleted of Sun1 by RNA interference or that overexpress dominant-negative Sun1 fragments exhibit clustering of NPCs"].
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
substrate wrinkling and impaired vinculin recruitment to focal adhesions [source: PMID:35663386 "the loss of SUN1 suppressed the formation of wrinkles, indicating the significantly decreased contractile forces in SUN1-depleted cells"]. This identifies a role in generating traction. The rat mandibular loading
experiment that underlies the human GO:0009612 projection measured the abundance of SUN1 in tissue
[PMID:24036726]. Neither measurement establishes a loading-evoked activity of SUN1.

Zhu et al. used centrifugation to separate the two directions of homeostatic nuclear positioning in
mouse wound-edge fibroblasts. Human SUN1 restored forward recentering after Sun1 knockdown. This
movement depends on nesprin-2G, dynein and microtubules. The study also tested the positioning
mechanism in undisturbed cells [source: PMID:28988861 "Both activities were necessary to maintain nuclear position in uncentrifuged cells."]. Paralog specificity in this assay is compatible with overlapping
SUN1 and SUN2 functions during cortical neuronal migration [PMID:19874786].

## 2026-12-30 Nuclear pore positioning under basal and loaded conditions

In human HeLa cells, depletion of endogenous SUN1 changed the distribution of nuclear pores. Depiction of the assay and its paralog control in PMID:17724119, Figure 8 and Results: “(A) Immunofluorescence microscopy of HeLa cells 48 h after SUN protein depletion by RNAi.” “After Sun1 depletion, NPC aggregates or clusters could be observed leaving NPC-free areas of varying sizes.” “This effect was Sun1 specific because the depletion of Sun2 left NPC distribution unchanged.” Figure 2 provides independent spatial evidence for a local role: “Immunofluorescence microscopy of HeLa cells stably expressing mouse Sun1-GFP or human Sun2-GFP using antinucleoporin and anti-SUN protein antibodies.” “Double-label experiments using an antibody against Nup153, an NPC component, revealed that Sun1 but not Sun2 was concentrated at NPCs.” The human RNAi phenotype supports an IMP annotation to nuclear pore localization. QuickGO resolves the former identifier GO:0031081 to GO:0051664. Exact GO:0051664 comparisons on 2026-12-30 found human LMNA (P02545, IBA) and fly Lam (P08928, IMP). Repository GOA records also assign this exact term to human FXR1 (P51114, IDA, PMID:32706158), human LMNB1 (P20700, IBA) and C. elegans EGO-1 (G5EBQ3, IMP, PMID:15911573). These are precedents for term usage. The evidence for SUN1 comes from its own perturbation. Human SUN1 and SUN2 and mouse Sun1 lack this exact annotation. No retained SUN1 annotation entails pore localization, and the GO-CAM index has no human O94901 activity. The LINC module covers the force-transmitting anchor.

Smith et al. tested whether pore recruitment requires Sun1 in mouse embryo fibroblasts. PMID:36619427, Results and Figures 5–7: “To test the hypothesis that SUN1 might be required for the ability of NPCs to concentrate along ALL lines, we generated a CRISPR knockout of the SUN1 gene (Figure 5A) in mouse embryo fibroblasts (MEFs).” “We subjected each population of cells to 1 h of 15% uniaxial cyclic stretch at 0.5 Hz.” “LaminA/C and actin form ALL lines in SUN1 knockout cells, showing disruption of SUN1 does not interfere with the formation of ALL lines.” “We then compared FG414 signals along these same tracts and found a significant decrease in FG414 signal in the SUN1 knockdown cells, and an even greater decrease in the SUN1 knockout cells (Figure 7D).” “We found that accumulation of NPCs along ALL lines was completely restored in SUN1 knockout cells expressing the SUN1-GFP transgene (Figure 7B and D).” The deposited pCMV-SUN1 GFP plasmid encodes mouse Sun1, according to the [depositor’s record](https://www.addgene.org/187682/). Formation of the lines and recruitment of pores to them are distinct readouts.

The new mouse perturbation evidence changes the December 12 assessment of GO:0009612. The rat expression change remains weak on its own (PMID:24036726, abstract: “Increased lacunocanalicular flow resulted in increased FAK1 (P = 0.009), NESPRIN1 (P = 0.01), SUN1 (P = 0.01), and LAMIN A/C (P = 0.008) expression.”). In a separate isolated-nucleus assay the response to load was partly shared between SUN1 and SUN2 (PMID:24609268, Figure 2c: “To mimic the transmission of mechanical stress from the cytoskeleton to the nucleus, we applied force directly on isolated nuclei via the LINC complex component nesprin-1 (Figure 1a).” “We found that nuclei depleted of either SUN1 or SUN2 were still able to significantly increase their stiffness following force application, even though they displayed a decreased stiffening response compared to the control (Figure 2c).” “Simultaneous knockdown of both SUN1 and SUN2 completely prevented the nuclear response (Figure 2c), suggesting that SUN1 and SUN2 both participate in the force response and may have partially redundant roles, as reported by others 14.”). The rat donor IEP measures tissue abundance after loading. It supports the general mechanical-response term for the import. The independent Sun1 perturbation in mouse fibroblasts establishes a cellular readout for that ortholog. The distinction matters for human SUN1 because the experiments establishing human pore spacing and mouse stretch-induced pore recruitment measured different responses. The direct human HeLa assay tested pore positioning under basal conditions. Whether stretching human cells recruits pores by the same mechanism remains open.
