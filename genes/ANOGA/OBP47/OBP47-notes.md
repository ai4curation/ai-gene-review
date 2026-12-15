# OBP47 review notes

Automated deep research was not available in this checkout: the Falcon provider
exited immediately because `agentapi` was absent, and the `perplexity-lite`
fallback exited because the installed `deep-research-client` exposed only
`claude_code`. This note records the manual database and literature review for
`Q7PF80`, the UniProtKB/Swiss-Prot `OBP47_ANOGA` entry.

## Evidence reviewed

- `just fetch-gene ANOGA OBP47` created the UniProt, GOA, and seeded review
  files for the two electronic GOA rows. The GOA set has no IBA row.
- UniProt curates Q7PF80 as Anopheles gambiae OBP47/AgamOBP47/OBPjj2, a
  secreted PBP/GOBP-family OBP in InterPro:IPR054577, InterPro:IPR052295,
  InterPro:IPR036728, PANTHER:PTHR21066:SF3, and Pfam:PF22651
  [file:genes/ANOGA/OBP47/OBP47-uniprot.txt].
- Qiao et al. expressed recombinant OBP47 and assayed ligand binding across a
  panel of organic ligands as part of an A. gambiae OBP study; UniProt curates
  specific binding to N-phenyl-1-naphthylamine, menthol, citronellal,
  1-dodecanol, decanal, p-tert-butylbenzophenone,
  4-hydroxy-4'-isopropylazobenzene, 2-pyrrolyl-p-methyl-azobenzene, and indole
  from that paper [PMID:20957509;
  file:genes/ANOGA/OBP47/OBP47-uniprot.txt].
- Lagarde et al. solved the crystal structure of AgamOBP47 and described it as
  a C-plus class OBP with six disulfide bridges and a binding site between the
  classic OBP core and additional terminal domains [PMID:21561433].
- PubMed title/abstract searches on 2026-12-13 for `OBP47[Title/Abstract] AND
  gambiae`, `AgamOBP47[Title/Abstract]`, and `OBPjj2[Title/Abstract]` found
  the Qiao and Lagarde papers plus later structure/modeling papers that use
  AgamOBP47 as a comparator or in-silico scaffold, but did not turn up
  in-vivo loss-of-function evidence for A. gambiae OBP47.
- No biological-process row was proposed from the UniProt keywords `Olfaction`,
  `Sensory transduction`, and `Transport`; the OBP47 papers establish soluble
  small-ligand binding and head-without-antennae expression, but not a direct
  requirement for olfactory perception or a specific endogenous taste/olfaction
  process.

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. OBP47 has direct ligand-binding evidence
  on the exact A. gambiae protein and the C-plus class PBP/GOBP fold, so the
  broad InterPro2GO odorant-binding row is supported.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts OBP47 to be
  secreted, consistent with soluble insect OBPs acting in extracellular
  sensillum or chemosensory lymph rather than as intracellular proteins. The
  `Secreted` call is an ECO:0000305 inference, and UniProt has no annotated
  SIGNAL feature for Q7PF80; the displayed sequence instead has a downstream
  M35 followed by an internal hydrophobic segment at residues 41-56, and the
  3PM2 crystal construct starts at residue 58 immediately before the first
  curated disulfide at C60, consistent with a suspected 34-residue spurious
  N-terminal extension.

## PANTHER triage

OBP47 maps to PTHR21066:SF3/IP02236P in the reviewed UniProt record, within the
PTHR21066 `ODORANT-BINDING PROTEIN 59A-RELATED` family. The current seeded GOA
set has no IBA row for OBP47 and only the two electronic GOA rows, so no
PANTHER node currently propagates odorant binding to Q7PF80. The missing IBA
row is a candidate PAINT coverage gap for review of PTHR21066:SF3, whose
reviewed A. gambiae members are directly assayed OBP47 and predicted Obp67.
