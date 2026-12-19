# AIF1 review notes

## Literature

Canonical human AIF1/Iba1 is a small EF-hand protein with direct cytoskeletal evidence. The VSMC study in PMID:12714565 identifies actin as an AIF-1 interactor, verifies the interaction by co-immunoprecipitation, shows direct F-actin binding/polymerization in vitro, and reports PDGF-stimulated movement to lamellipodia. PMID:16049345 independently places AIF-1 in the cytoplasm, connects it to calcium binding, actin polymerization and MOLT-4 T-cell migration/proliferation. PMID:18699778 directly compares human Iba1 with AIF1L/Iba2 and supports shared F-actin binding and cross-linking, HeLa F-actin colocalization, and recruitment to Shigella-induced actin-rich invasion zones.

PMID:17011575 provides structural support for AIF1 calcium binding through the mouse Iba1 second EF-hand and a human Iba1 apo structure. This supports AIF1 but not AIF1L: PMID:18699778 reports that Iba2 did not bind Ca2+ up to 0.1 mM and lacks residues needed for strong Ca2+ coordination.

The additional microglia/macrophage Iba1 literature is consistent with the non-core ruffle/phagocytosis/Rac rows and with the core F-actin mechanism. PMID:10934045 places Iba1 with F-actin and Rac in M-CSF-induced ruffles and zymosan phagocytic cups and reports that Iba1 mutants suppress ruffling and phagocytosis. PMID:11916959 connects Iba1-dependent ruffling to PLC-gamma/Rac signaling in PDGF-stimulated heterologous cells. PMID:14756805 identifies L-fimbrin as an Iba1 interactor that coaccumulates in MG5 microglial ruffles/phagocytic cups and whose actin-bundling activity is enhanced by purified Iba1.

AIF1 has many cellular-phenotype annotations from vascular, lymphocyte, endothelial, monocyte and inflammatory systems. The strongest rows were kept as non-core outputs: IFN-gamma induction in rat allograft or human VSMCs [PMID:7769138, PMID:9614071], VSMC proliferation/chemotaxis and G1/S progression [PMID:15117732, PMID:22116621], endothelial migration/proliferation [PMID:19745784], and recombinant AIF-1-induced chemokine and IL-6 secretion by CD14-positive PBMCs [PMID:24796669]. These are downstream or context-specific compared with the conserved actin-binding family mechanism.

Two abstract-only caches required restraint. PMID:22116621 establishes that AIF-1 and IRT-1 have contrasting distributions and VSMC effects, but not which UniProt isoform maps to each imaged product in the abstract, so nucleus and cytosol rows were left UNDECIDED. PMID:12887599 reports H2O2-induced AIF-1 induction and release from SKNSH neurons, but not whether AIF1 itself mediates the oxidative-stress response, so GO:0034599 was also left UNDECIDED.

PMID:32814053 is a neurodegeneration-focused Y2H interactome and supports only bare protein binding rows. Those rows were removed under the protein-binding policy.

## PAINT and family review

PTHR10356 has human AIF1 in SF4 and human AIF1L in SF5. The six PAINT IBD rows are all on PTN000039781, the Unikonts root. The family review marks all six gains as TOO_DEEP: actin filament, ruffle membrane, actin filament binding and actin filament bundle assembly should move to the PTN000039788 chordate AIF1/AIF1L duplication node, while calcium binding and ruffle assembly should move to the PTN008305033 AIF1/SF4 node.

The distinction is driven by paralog biology. AIF1L directly binds/cross-links F-actin and can enter bacteria-induced ruffle zones, so the actin/ruffle-membrane assertions are not AIF1-only. AIF1L lacks detectable Ca2+ binding and is not shown to execute ruffle assembly, so those two assertions should not propagate to SF5.

## 2026-12-12 small-GTPase BP cleanup

AIF1's two mouse-derived `GO:0016601 Rac protein signal transduction` rows were
modified to the existing `GO:1900029 positive regulation of ruffle assembly`
term under the project-local small-GTPase option-C cleanup. The same source
lines already assert `GO:0097178 ruffle assembly`, so a new Rac-dependent child
would be redundant; `PMID:11916959` supports the positive-regulation
replacement by showing that Iba1 add-back restores ruffling in PDGF Tyr-1021
receptor-mutant cells. `PMID:10934045` also showed that Iba1 mutants suppress
dominant-active Rac1V12-induced membrane ruffling without suppressing
Cdc42V12-induced microspikes or RhoAV14-induced stress fibers, a Rac-specific
detail that belongs in a future GO-CAM or module rather than in a new
precomposed GO class.
