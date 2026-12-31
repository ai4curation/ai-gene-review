# IKBKE (IKK-epsilon / IKK-i), human Q14164: review notes

These notes record the literature checked for the GO annotation review of human
IKBKE. `just deep-research` was not run for this gene; the research below was done
by reading cached PubMed abstracts and, where available, PMC full text. The
phylogenetic tree extract (`just phylo`) was not available, so IBA rows were judged
on non-tree evidence only and none was removed.

## Identity and family

- 716 aa Ser/Thr kinase of the "I-kappa-B kinase subfamily" of the protein kinase
  superfamily (UniProt SIMILARITY). Domain layout mirrors its paralog TBK1: kinase
  domain (9-315), ubiquitin-like domain (TBK1_ULD, IPR041087) and coiled-coil
  scaffold-dimerisation domain (TBK1_CC1, IPR041309). It is a "noncanonical" IKK:
  it does not belong to the IKKA/IKKB/NEMO IKK complex.
- First cloned as an LPS-inducible kinase in mouse macrophages:
  [source: PMID:10421793 "IKK-i is an inducible IkappaB kinase which may play a special role in the immune response"].
  Unlike TBK1, expression is inducible and concentrated in immune cells.
- Activation: Ser172 activation-loop phosphorylation is needed for activity
  [PMID:11839743]. K63 ubiquitination (K30/K401), and SUMOylation at K231 by TOPORS
  after DNA damage [PMID:20188669].

## Molecular function: Ser/Thr protein kinase

- Kinase activity on many substrates is well supported: IRF3/IRF7
  [source: PMID:12702806 "IKKepsilon and TANK-binding kinase 1 are components of the virus-activated kinase that phosphorylate IRF-3 and IRF-7"],
  STAT1 S708 [source: PMID:17332413 "IKKepsilon directly phosphorylates signal transducer and activator of transcription 1 (STAT1)"],
  CYLD S418 [source: PMID:19481526 "We confirmed that CYLD is directly phosphorylated by IKKepsilon and that IKKepsilon phosphorylates serine 418 in vivo"],
  RELA S536/S468 [source: PMID:16407239 "we identify IKKepsilon as a novel NF-kappaB p65 kinase that mediates inducible phosphorylation of Ser468 and Ser536 in response to T cell costimulation"],
  TRAF2 S11 [source: PMID:23007157 "IKKε interacts with and phosphorylates tumor necrosis factor receptor-associated factor 2 (TRAF2) at Ser11 in vitro and in vivo"],
  AKT [source: PMID:21464307 "atypical IκB kinase ε and TANK-binding kinase 1 (IKKε/TBK1) phosphorylate AKT on both the hydrophobic motif and the activation loop"],
  and Act1 S311 in mouse IL-17 signalling [source: PMID:21822257 "IKKi was required for IL-17-induced phosphorylation of Act1 on Ser311"].
- IkappaB kinase activity (GO:0008384) is weak and probably not physiological.
  Recombinant IKKe phosphorylates only one of the two degron serines
  [source: PMID:10882136 "recombinant IKKepsilon directly phosphorylates only serine 36 of IKBalpha"],
  and the PMA-induced IkBa kinase activity of the complex was attributed to another
  kinase [source: PMID:10882136 "this activity is due to the presence of a distinct kinase in this complex"].
  Recombinant IKK-i prefers other peptides over the IkBa peptide
  [source: PMID:11839743 "the mitogen-activated protein kinase kinase activation loop of IKK-2 being a more favorable substrate than the IkappaBalpha peptide"].
  The IKKe effect on p65 in T cells happened
  [source: PMID:16407239 "without affecting cytosolic IkappaBalpha degradation"].
  Conclusion: the IkappaB kinase activity annotations are marked as over-annotated, not removed.
- Polyubiquitin reading: TRIM6/UbE2K-made unanchored K48 chains activate IKKe
  [source: PMID:24882218 "TRIM6 and the E2-ubiquitin conjugase UbE2K cooperated in the synthesis of unanchored K48-linked polyubiquitin chains, which activated IKKε for subsequent STAT1 phosphorylation"].

## Biological processes

### Type I IFN induction (shared, redundant with TBK1)
- [source: PMID:12692549 "are also essential components of the IRF3 signaling pathway"].
- Knockout data show redundancy with TBK1: dsRNA responses are intact in single
  IKK-i KO cells but
  [source: PMID:15210742 "completely abolished in IKK-i/TBK1 doubly deficient cells"].
- Adaptor complexes TANK / NAP1 (AZI2) / SINTBAD (TBKBP1):
  [source: PMID:21931631 "They are associated with three adaptor proteins called TANK, Sintbad (or TBKBP1) and NAP1 (or TBKBP2, AZI2)"];
  [source: PMID:17142768 "IkappaB kinase-related kinase epsilon and TANK-binding kinase 1 participated in IFN-beta induction"].

### Type I IFN receptor signalling (a distinct, non-redundant IKKe function)
- [source: PMID:17332413 "although mice lacking IKKepsilon produce normal amounts of IFNbeta, they are hypersusceptible to viral infection because of a defect in the IFN signaling pathway"].
- STAT1 S708 phosphorylation tips the balance from GAF towards ISGF3:
  [source: PMID:22171011 "the phosphorylation of STAT1 by IκB kinase epsilon (IKKε) inhibits STAT1 homodimerization, and thus assembly of GAF, but does not disrupt ISGF3 formation"];
  [source: PMID:24882218 "S708 is phosphorylated by IKKε during IFN signaling"].

### NF-kappaB activation
- Dominant-negative IKKe blocks PMA/TCR-induced NF-kB
  [source: PMID:10882136 "A dominant-negative mutant of IKKepsilon blocks induction of NF-kappaB by both PMA and activation of the T cell receptor"].
- Basal p65 S536 phosphorylation
  [source: PMID:16840782 "involved in regulating NF-kappaB activity through its ability to control basal/constitutive, but not cytokine-induced, p65/RelA phosphorylation at Ser-536"].
- Breast-cancer oncogene that drives NF-kB
  [source: PMID:17574021 "IKKepsilon activates the nuclear factor-kappaB (NF-kappaB) pathway in both cell lines and breast cancers"].
- STING to NF-kB, redundantly with TBK1:
  [source: PMID:32268090 "TBK1 acts redundantly with IκB kinase ε (IKKε) to drive NF-κB upon STING activation"];
  [source: PMID:39262777 "we show IKKε is recruited to STING forming active signaling complexes along with TBK1"].
  This supports a NEW annotation to cGAS/STING signaling pathway (GO:0140896).

### DNA damage
- [source: PMID:20188669 "Genotoxic stress allows for kinase-dependent entry of IKKepsilon into the nucleus"];
  [source: PMID:20188669 "an additional role of IKKepsilon as a mediator protecting from DNA-damage-induced cell death"].
  So the IMP annotation to "intrinsic apoptotic signaling pathway in response to DNA
  damage" has the wrong sign: IKKe is anti-apoptotic here (negative regulation).

### Metabolic and inflammatory phenotypes (mouse; indirect)
- [source: PMID:19737522 "IKKepsilon knockout mice are protected from high-fat diet-induced obesity, chronic inflammation in liver and fat, hepatic steatosis, and whole-body insulin resistance"].
- Atherosclerosis model behind the "positive regulation of lipid storage" ISS:
  [source: PMID:23741427 "revealed less severe atherosclerotic lesions in the DK group than in the AK group"].
  These are whole-animal phenotypes and do not show a direct role in lipid storage.

## Localization
- Mostly cytosolic; UniProt: "Located diffusely throughout the cytoplasm but locates
  to punctate cytoplasmic bodies when coexpressed with TRIM6".
- Moves to the nucleus and PML bodies after DNA damage [PMID:20188669].
- Recruited to MAVS at mitochondria during virus infection
  [source: PMID:16876765 "the virus-induced IKK epsilon kinase, but not TBK1, co-localizes strongly with MAVS at the mitochondrial membrane"].
  This is transient recruitment to a signalling platform, not residence in the membrane.

## Paralog note on the "protein phosphatase binding" ISS row
- The ISS row is transferred from UniProtKB:O88351. QuickGO shows that O88351 is mouse
  Ikbkb (IKK-beta), a paralog, and its source is an IPI with Ptpn11 (PMID:17954568).
  No evidence ties IKKe to phosphatase binding, so the transfer is not supported.

## Open questions
- How much of IKKe's NF-kB role is IkBa phosphorylation, as opposed to phosphorylating
  RELA, CYLD and TRAF2, in primary cells with endogenous levels?
- Which subset of ISGs needs the STAT1 S708 phosphorylation in human cells?
