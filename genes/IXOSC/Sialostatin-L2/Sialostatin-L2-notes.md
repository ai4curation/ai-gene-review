# Sialostatin-L2 notes

## Deep research

`just deep-research IXOSC B7PKZ1 --provider perplexity-lite` was attempted on
2026-12-08 but the configured local provider list only exposed the
`claude_code` provider. The VectorBase campaign is not launching sub-workers, so
this review used the fetched UniProt record, GOA rows, PANTHER family files and
locally cached primary papers instead of writing a synthetic provider file.

## Literature synthesis

- Sialostatin-L2 is the reviewed Swiss-Prot accession B7PKZ1/CYTL2_IXOSC, a
  132 aa I. scapularis salivary cystatin precursor with a predicted 1-18 signal
  peptide, a 19-132 mature chain and a 28-117 cystatin domain.
- Kotsyfakis et al. 2007 described the duplicated I. scapularis salivary
  cystatins and found that the two inhibitors have overlapping but distinct
  target-protease profiles. The RNAi phenotype came from combined knockdown of
  Sialostatin-L and Sialostatin-L2, so this review did not add a single-gene
  tick-feeding process row for B7PKZ1.
- Kotsyfakis et al. 2008 vaccinated guinea pigs with Sialostatin-L2 and found
  that the host antibody response neutralized this single salivary protein's
  protease-inhibitor activity and impaired I. scapularis nymph feeding,
  supporting a natural salivary role for Sialostatin-L2 during attachment.
- Kotsyfakis et al. 2010 solved the Sialostatin-L2 structure, showed that its
  unusual mature N terminus shapes target specificity, refined its target
  profile to strong papain and cathepsin L inhibition plus weak cathepsin S
  inhibition, and found that Sialostatin-L2, unlike Sialostatin-L, enhanced
  B. burgdorferi growth in a murine skin coinjection model.
- Chen et al. 2014 showed that Sialostatin-L2 suppresses host macrophage
  caspase-1-mediated IL-1beta/IL-18 release during A. phagocytophilum
  infection. The cached paper is abstract-only; the abstract reports that the
  effect was not direct caspase-1 enzymatic inhibition and involved NADPH
  oxidase-derived ROS and Sialostatin-L2 loop 2.
- Lieskovska et al. 2015 showed that Sialostatin-L2 suppresses
  IFN-beta-triggered JAK/STAT signaling in mouse dendritic cells, which led to
  lower IRF7 and IP-10 induction in LPS-stimulated cells and increased
  tick-borne encephalitis virus replication.
- A separate Lieskovska et al. 2015 Borrelia paper compared Sialostatin-L and
  L2. Sialostatin-L2 was the stronger inhibitor of Borrelia-induced MIP-1alpha
  and IP-10 production in dendritic cells and attenuated TLR2/LTA-induced
  Erk1/2, PI3K/Akt and NF-kappaB signaling. In contrast, Sialostatin-L was the
  paralog that reduced TLR7-induced IFN-beta and pDC CD86 maturation.
- Wang et al. 2016 identified host ANXA2 as a Sialostatin-L2 loop-2 binding
  partner and linked the interaction to lower NLRC4 oligomerization and
  caspase-1 activation during A. phagocytophilum infection. The cached paper is
  abstract-only but its abstract is sufficient for the broad exogenous protein
  binding and host inflammasome suppression rows.
- Wu et al. 2024 treated a mannan-induced psoriasis-like mouse model with
  recombinant Sialostatin-L2 and three other tick cystatins. Sialostatin-L2
  reduced some inflammatory cell populations and cytokine outputs, supporting
  retained immunomodulatory activity in vivo but not a separate natural
  tick-feeding process annotation.

## Annotation decisions

- Accepted all three `GO:0004869` rows because B7PKZ1 directly inhibits C1
  cysteine proteases and is itself an IBD seed for the PTHR46186 activity node.
- Accepted both `GO:0005576` rows because Sialostatin-L2 is a cleaved salivary
  effector. The PTHR46186 extracellular-region node is seeded by the
  Sialostatin-L accession B7PKZ2 and other secreted type-2 cystatins.
- Marked both cytoplasm rows and both vesicle rows as over-annotated. PAINT
  places all four IBDs at PTN005285938, which is biologically right for the
  activity and extracellular location but too generic for cytoplasm and vesicle.
  `just phylo` confirmed that B7PKZ1 is inside the broad Bilateria seed clade
  for the cytoplasm row, but the nearest seed is a remote C. elegans ortholog;
  the vesicle seeds sit in a rat duplication clade 12 steps below the PAINT
  node, outside Sialostatin-L2's branch. Sialostatin-L2 has host intracellular
  effects after secretion, but the direct literature does not identify the
  mature tick protein as a tick-cytoplasm or tick-vesicle resident.
- Added `GO:0140272` for direct binding to host mouse ANXA2, with target
  specificity carried in the IPI supporting entity.
- Added three direct host-pathway rows: host JAK-STAT cascade suppression for
  the IFN-beta paper, host TLR signaling suppression for the Borrelia/TLR2
  paper, and host inflammasome signaling suppression for the Anaplasma/ANXA2
  papers. No direct pathogen-transmission row was added because the pathogen
  growth phenotypes are downstream of host immune modulation. No direct
  tick-feeding row was added because the reverse-genetic feeding phenotype came
  from combined Sialostatin-L/Sialostatin-L2 knockdown, and the single-protein
  neutralization phenotype is an in vivo perturbation rather than a direct
  tick-feeding activity.
- Dropped the broad GO:0052170 host innate immune suppression proposal from
  Sialostatin-L2 because GO:0141081 is already a descendant of GO:0052170,
  GO:0039514 and GO:0039722 are not, and the broad cathepsin/feeding evidence
  does not establish an innate-immune-specific process beyond the three direct
  host-pathway rows. Sialostatin-L keeps GO:0052170 because that paralog has a
  broader immune-suppression record and less direct host-pathway annotation.
