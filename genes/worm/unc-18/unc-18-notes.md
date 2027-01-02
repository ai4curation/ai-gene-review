# unc-18 (C. elegans Munc18-1/Sec1, UniProt P34815) - curation notes

## Identity
- Swiss-Prot UNC18_CAEEL, P34815, 591 aa. Sole worm member of the Sec1/Munc18 (SM) protein family;
  orthologs are yeast SEC1, Drosophila Rop and vertebrate Munc18-1/STXBP1
  [source: PMID:12973353 "The UNC-18 protein is similar to the yeast SEC1 protein"].

## Core biology: SM protein that binds syntaxin and delivers vesicles to the release site
- unc-18 mutants have severely reduced readily releasable pool and neurotransmission
  [source: PMID:12973353 "In the absence of UNC-18, the size of the readily releasable pool is severely reduced."].
- The Weimer 2003 analysis excluded the alternative models and favoured docking: UNC-18 is not
  required to traffic or stabilize syntaxin sufficiently to explain the phenotype, is not required
  to open syntaxin, and its loss reduces docked vesicles at the active zone
  [source: PMID:12973353 "syntaxin distribution in unc-18 mutant animals is indistinguishable from that in wild type"] [source: PMID:12973353 "we found a reduction of docked vesicles at the active zone in unc-18 mutants"].
  Syntaxin levels are halved in unc-18 mutants, but halving syntaxin genetically does not phenocopy
  unc-18 [source: PMID:12973353 "Quantitative western analysis demonstrated that syntaxin levels are reduced roughly by half in unc-18 mutants"].
- Higher-resolution (high-pressure-freeze) EM resolved two UNC-18-dependent pools: vesicles tethered
  within 25 nm of the plasma membrane and vesicles docked at it, and attributed tethering to the
  UNC-18/closed-syntaxin interaction
  [source: PMID:21423527 "those tethered within 25 nm of the plasma"] [source: PMID:21423527 "suggesting UNC-18/closed syntaxin interactions are responsible for vesicle tethering"].
  The contrast with unc-13 (priming-defective, tethered vesicles accumulate) separates the two steps
  [source: PMID:21423527 "In contrast, priming defective unc-13 mutants accumulate tethered vesicles, while docked vesicles are greatly reduced"].
- UNC-18 requires syntaxin for its own plasma-membrane localization, and tomosyn (TOM-1) competes for
  syntaxin, so TOM-1 loss increases membrane UNC-18 and both vesicle pools
  [source: PMID:21423527 "Since UNC-18 requires syntaxin (UNC-64) for plasma membrane localization"] [source: PMID:21423527 "tom-1 mutants exhibit enhanced UNC-18 plasma membrane localization"].
- Direct syntaxin binding is the molecular function, and it is regulated: PKC-2 phosphorylates
  UNC-18 on Ser322, reducing binding to closed syntaxin, and this modification in AFD neurons sets
  the temperature dependence of locomotion
  [source: PMID:22593072 "support a role for PKC phosphorylation in reducing closed-conformation syntaxin binding"].
- UNC-18 is a cytosolic/peripherally membrane-associated protein and, in a UNC-4/UNC-37 study, was
  explicitly used as a non-vesicular neuronal marker
  [source: PMID:11245684 "are not affected, however"].
- A separate axonal role: UNC-18 is part of a transport complex with syntaxin-1a and Kinesin-1
  assembled through the FEZ1/UNC-76 adaptor, and unc-76 mutation impairs axonal syntaxin transport
  [source: PMID:22451907 "Mutation of the FEZ1 ortholog UNC-76 in Caenorhabditis elegans causes defects in the axonal transport of Stx"].

## GO decisions (summary)
- Core: syntaxin-1 binding (GO:0017075, replacing the generic syntaxin binding for the worm
  UNC-64-specific IPI) at the plasma membrane, promoting vesicle tethering/docking and hence
  positive regulation of neurotransmitter secretion (GO:0001956) with establishment of vesicle
  localization (GO:0051650).
- The generic protein binding IPI (UNC-76/FEZ1) is removed as uninformative; the underlying
  transport-complex role is retained under intracellular protein transport.
- Dense-core-vesicle rows citing PMID:18031683 are left UNDECIDED: that paper's abstract documents
  UNC-31 (not UNC-18) as required for DCV docking, and the full text is not cached, so the
  unc-18-specific evidence cannot be checked.

## Additional UniProt-named roles (checked 2026-10-30)
- Ethanol sensitivity: UNC-18 point mutants change the locomotor response to acute ethanol. A
  D214N rescue, which weakens binding to the assembled SNARE complex, is resistant to ethanol
  [source: PMID:18923141 "Strikingly, D214N worms were strongly resistant to both stimulatory and sedative effects of acute ethanol."].
  E465K and R39C enhance sensitivity, with different rab-3 dependence
  [source: PMID:24244732 "We found that expressing the orthologous E466K mutation (unc-18 E465K) enhanced alcohol sensitivity."].
  These are effects of engineered alleles on a drug response. They follow from UNC-18's role in
  SNARE-dependent release, so no separate GO term is proposed.
- Molting quiescence in ALA: UniProt cites PMID:17891142 for unc-18 acting in ALA downstream of
  LIN-3/LET-23 and PLC-3. The cached abstract mentions only "regulators of synaptic vesicle
  release" and does not name unc-18, so the claim could not be checked here. It would be a
  context-specific case of UNC-18's general role in neurotransmitter release, so nothing is added.
