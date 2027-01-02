# MYH9 review notes

## 2026-09-27 (claude-code)

Sources: UniProt P35579, cached GOA-cited publications (many abstract-only), PMID:37987147 (amoeboid nucleokinesis).
Falcon deep research was not available when the review was finalized.

Core biology
- Heavy chain of non-muscle myosin IIA; actin-activated Mg-ATPase that translocates actin
  [source: PMID:12237319 "The R702C mutant displays 25% of the maximal MgATPase activity of wild type heavy meromyosin and moves actin filaments at half the wild type rate"].
- Forms bipolar filaments after RLC phosphorylation [source: PMID:24072716 "Phosphorylation of the regulatory light chain leads to assembly into filaments, which bind to actin in the presence of ATP"].
- Contractile ring / cleavage furrow [source: PMID:11029059 "GFP-tagged full-length NMHC II-A or II-B, but not delta N592, were localized to the cytokinetic ring during mitosis"].
- Only class II myosin in T cells; uropod and motility [source: PMID:15064761 "MyH9 function is required for maintenance of the uropod and for T cell motility but is dispensable for synapse formation"].

Nucleokinesis (module context)
- MYH9-GFP accumulates behind the nucleus during amoeboid (dendritic cell) nucleokinesis; myosin II forces drive it
  [source: PMID:37987147 "Amoeboid nucleokinesis comprises a two-step polarity switch and is driven by myosin-II forces that readjust the nuclear to the cellular path"].
- The neuronal nucleokinesis papers used by the module are either paralog-agnostic (blebbistatin) or MYH10-specific
  (PMID:19607793 studies Myosin IIB in cerebellar granule neurons). No MYH9-specific neuronal evidence found in cache,
  so no NEW nuclear migration annotation was added.

Citation problem
- PMID:2732579 (cited by GOA for RAB3A binding, lysosome localization, regulated exocytosis, regulation of plasma
  membrane repair) is a 1989 Japanese case report on hypoparathyroidism. Same WITH/FROM partner (RAB3A) and content as
  PMID:27325790 (Rab3a/Slp4-a/NMHC-IIA), whose id it truncates. Recorded as WRONG_IDENTIFIER with replacement.

Decisions summary
- Protein binding: S100A4/S100 papers -> MODIFY to GO:0044548 S100 protein binding; RAB3A -> GO:0031267 small GTPase binding;
  ITGB3 -> integrin binding; the rest REMOVE (uninformative).
- ACE shedding (membrane protein ectodomain proteolysis) -> MODIFY to negative regulation (GO:0051045).
- Exosome/RNA-binding/COP9/cadherin HDA rows -> MARK_AS_OVER_ANNOTATED.
- Nucleus (PMID:14508515) -> UNDECIDED (abstract-only, cannot see nuclear data).

## 2026-09-27 update: Falcon deep research incorporated

- MYH9-deep-research-falcon.md arrived after the first pass. It is review-based (Brito & Sousa 2020; Asensio-Juarez 2020;
  Feroz 2024 and others; no new primary PMIDs) and agrees with the review: core = actin-activated Mg-ATPase motor forming
  bipolar minifilaments; MYH9-RD; megakaryocytes express only NMIIA.
- Used as retrieval support only: added to the platelet formation row (non-core, unchanged) and to the leukocyte-migration
  core function, for its caveat "many pharmacologic studies inhibit all NMII isoforms, whereas MYH9-specific knockout,
  knockdown or mutation gives stronger isoform-level evidence". This matches the nucleokinesis paralog question.
- No action changes: nothing in the report contradicts a decision or adds new primary evidence for any row.

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- One Golgi row: IEA GO_REF:0000107, projected from mouse Myh9 (Q8VDD5). QuickGO (2026-11-18) shows
  the donor is an MGI IDA from PMID:14617807 (Togo and Steinhardt 2004), abstract-only here; PMC
  (PMC329289) and Europe PMC both refused the full text. The abstract says myosin IIA "was
  concentrated at the trans-Golgi network"; the marker and cells cannot be read.
- Independent readable support: PMID:22525330 (Petrosyan et al. 2012, full text cached): endogenous
  NMIIA stains the cytoplasmic boundary of giantin-marked Golgi stacks in Panc1 cells; NMIIA siRNA or
  blebbistatin blocks brefeldin A-driven Golgi-to-ER return of C2GnT-M and giantin.
- Action kept KEEP_AS_NON_CORE (recruited motor; core is actin-based contraction elsewhere), reason
  rewritten. No sub-compartment row: one unreadable TGN line versus a stack-boundary line.
- Neither new reference is cited for any other row.

## 2026-12-13 mechanobiology force-generation pass

- MYH9 sits in the Cytoskeletal force transmission module of the mechanobiology project as
  a force-transducing component, not a direct mechanosensor. The review already captures
  the core chain as regulatory light-chain phosphorylation by ROCK/MLCK followed by NMIIA
  filament assembly, actin-activated ATPase activity, stress-fiber/cortex/contractile-ring
  contraction, and force-dependent leukocyte rear retraction or amoeboid nuclear
  repositioning.
- No `GO:0050982` detection of mechanical stimulus or `GO:0009612` response to mechanical
  stimulus row was added. In the inspected evidence, MYH9 generates and transmits contractile
  force downstream of ECM rigidity or blood-flow shear and RhoA/ROCK and adhesion/cortical
  systems; the supported molecular functions are the myosin motor and actin-filament-binding
  activities already present in `core_functions`, rather than a direct mechanical-stimulus
  detection activity.
- The Falcon report's "Adhesion and mechanosensing" section says "NMIIA contracts stress
  fibers and loads integrin-associated adhesions" to support "extracellular-matrix rigidity
  sensing", and its hematopoiesis section says "localized NMIIA constriction and blood-flow
  shear partition proplatelet extensions into platelets". These passages put NMIIA-generated
  force in mechanosensitive adhesion and shear contexts, but do not make MYH9 the upstream
  ECM-rigidity or shear detector.

## 2026-12-29 — Myosin IIA recruitment to a mechanically loaded cortex

Schiffhauer et al. (PMID:27185555, Results and Figures 1–2) tested tagged proteins in both human and mouse cells. “We characterized more than 20 actin-binding, signaling, and lipid-binding proteins by transiently expressing fluorescently-tagged constructs in Jurkat T-cells (Fig. 1), NIH 3T3 fibroblasts (Fig. S1A), HeLas (Fig. S1B), and HEK 293Ts (Fig. S1C).” “In response to dilational stress, we found myosin IIA and IIC exhibited a characteristic accumulation curve in all cell types, showing a short (30-70s) delay followed by a sigmoidal rise in protein intensity, plateauing by 150-200s (Fig. 2A,C).” They compared the fluorescence at the pipette tip with the opposite cortex of the same cell. Local myosin IIA redistribution supports GO:0071260. This assay leaves the initiating sensor, and the effects of matrix rigidity or blood-flow shear, open.

Maupin et al. (PMID:7699007, abstract) distinguish cell-cycle states. “We used purified polyclonal antibodies to human cytoplasmic myosin-IIA and myosin-IIB directly labeled with fluorescent dyes to localize these myosin-II isozymes in HeLa cells, melanoma cells and blood cells.” “This concentration of myosin-II isozymes in the cleavage furrow is maintained until the daughter cells separate.” “Both antibodies react strongly with myosin-II isozymes in HeLa cells, melanoma cells and blood eosinophils, but only anti-myosin-IIA antibodies stain platelets, lymphocytes, neutrophils and monocytes in smears of human blood.” The antibodies distinguish IIA from IIB. Eosinophils stained for both. Platelets stained for IIA alone in this comparison, which did not test IIC.

QuickGO exact-term queries on 2026-12-29 returned GO:0071260 for human CNN2 (IDA, PMID:16236705) and PECAM1 (IMP, PMID:15985432 and PMID:26706435). Human MYH9, MYH10 and MYH14 had no exact match. No imported MYH9 process entails this cellular response in the is_a/part_of closure. The indexed human MYH9 GO-CAM concerns a different process.

The IntAct and UniProt assignments for CXCR4, menin and nucleolin each have a separate IPI entry. QuickGO gives the IntAct CXCR4 row a leading-edge extension and the IntAct menin O00255 row a cleavage-furrow extension. The P19338 rows have identical qualifiers and no extension in either resource.

The nuclear IDA from the menin study (PMID:14508515) remains UNDECIDED pending a verified excerpt for the HeLa fractionation and its compartment controls in Figure 4a–d. The cached abstract reports a different observation. “Moreover menin was seen to colocalize with this myosin isoform in the cleavage furrow of dividing cells by indirect immunofluoresence.”

In MDA-MB-231 cells (PMID:35309869, Figures 7A–B), “Compared to NT siRNA controls, MYH9 protein (Figure 7A, 7B) levels were decreased by ~40–50% in whole cell lysates, cytoplasmic and nuclear fractions in MYH9 siRNA transfected cells.” This tests band identity across fractions. The localization result and its stated limits are explicit in the same paper. “Immunofluorescence staining showed robust MYH9 presence in the perinuclear region, but not in the nucleus (Figure 2E).” “Currently, we cannot exclude the possibility that the MYH9 detected in the nuclear extract is derived from the perinuclear region (Figure 2E and 2G) or from cells undergoing cell division as intense MYH9 staining is observed in cells undergoing cytokinesis (Figure 2F).”
