# EFNA2 (Ephrin-A2, O43921) review notes

## Identity and architecture
- HGNC:3222, human EFNA2 / ephrin-A2; aliases LERK-6 (EPLG6), HEK7 ligand (HEK7-L).
  213 aa precursor. Chromosome 19p13.3.
- Class-A ephrin: **GPI-anchored** cell-surface ligand. Signal peptide 1-24, mature chain
  25-188, C-terminal propeptide 189-213 removed, GPI-anchor amidated Asn188
  [file:human/EFNA2/EFNA2-uniprot.txt FT LIPID 188 "GPI-anchor amidated asparagine"].
  Ephrin RBD 34-174, cupredoxin fold (IPR001799, IPR034252). PANTHER PTHR11304 (EPHRIN),
  subfamily SF4 (EPHRIN-A2). GPI-anchor is by similarity (ECO:0000305) but UniProt keyword
  GPI-anchor and family conservation are strong.

## Core function
- Cell-surface GPI-bound ligand for EphA receptor tyrosine kinases [UniProt CC FUNCTION
  "Cell surface GPI-bound ligand for Eph receptors"]; binds promiscuously EphA receptors on
  adjacent cells → contact-dependent bidirectional (forward + reverse) signalling.
- UniProt SUBUNIT: binds EPHA3, EPHA4, EPHA5; interacts with and **activates EPHA8**
  [UniProt "Interacts with EPHA8; activates EPHA8. {ECO:0000269|PubMed:19836338}"].
- Crystal structure of the EphA4 ligand-binding domain in complex with ephrin-A2
  [PMID:19836338 "We have solved the crystal structure of the EphA4 ligand binding domain
  alone and in complex with (1) ephrinB2 and (2) ephrinA2"; "higher affinity for class A than
  class B ligands"]. PDB 2WO3.
- Cloning/tissue-expression [PMID:9826538]: restricted, developmentally regulated expression
  (fetal brain + intestine; adult lung + intestine); describes ephrins as "membrane-bound
  members that display promiscuous binding to Eph receptors".

Core MF = **GO:0048018 receptor ligand activity** (matches EFNB1 + module). Directly involved
in **GO:0048013 ephrin receptor signaling pathway** and **GO:0007411 axon guidance** (class-A
ephrins guide retinotectal/olfactory axons; olfactory bulb development annotation supports this).
Location **GO:0005886 plasma membrane**. (NB: GPI-specific terms GO:0031362/GO:0046658 are
flagged obsolete in the repo's GO snapshot, so no NEW GPI-anchor location row was added.)

## Physiological roles (peripheral / non-core)
- **Axon guidance / olfactory bulb development**: conserved class-A ephrin topographic-mapping
  role; axon guidance treated as a core BP (ACCEPT IBA + IEA rows); olfactory bulb development
  (rat ortholog IEA) KEEP_AS_NON_CORE.
- **Bone remodeling / osteoclast differentiation**: with EPHA2, role in osteoclasto/
  osteoblastogenesis [UniProt "With the EPHA2 receptor may play a role in bone remodeling
  through regulation of osteoclastogenesis and osteoblastogenesis"]. IBA/IEA/ISS (mouse
  ortholog) → KEEP_AS_NON_CORE (peripheral physiological context; kept, so no phylo needed).
- **Neural localisation** (rat ortholog IEA): neuromuscular junction, perikaryon →
  KEEP_AS_NON_CORE.

## Annotation decisions (summary)
- GO:0005515 protein binding (IPI EPHA4) → **MODIFY → GO:0048018 receptor ligand activity**.
- GO:0046875 ephrin receptor binding (IBA PTN000885159, IEA) → **MODIFY → GO:0048018**
  (no phylo for MODIFY).
- GO:0048013 ephrin receptor signaling pathway (IBA/IEA/ISS) → **ACCEPT** (core).
- GO:0005886 plasma membrane (IBA/IEA/TAS) → **ACCEPT**.
- GO:0016020 membrane (IEA InterPro) → **MODIFY → GO:0005886**.
- GO:0007411 axon guidance (IBA + IEA) → **ACCEPT** (core BP).
- GO:0007267 cell-cell signaling (TAS 9826538) → **MODIFY → GO:0048013** (ephrin-A2 is a
  cell-surface Eph ligand; the intercellular signalling it mediates is ephrin receptor
  signalling; lateral biological refinement, per EFNB1 precedent).
- GO:0007154 cell communication (IEA ARBA), GO:0023052 signaling (IEA ARBA) →
  **KEEP_AS_NON_CORE** (true but unspecific ARBA umbrellas; not strict is_a ancestors of the
  asserted specific pathway term, so not TOO_GENERAL per the batch-13 ruling).
- GO:0021772 olfactory bulb development, GO:0031594 neuromuscular junction, GO:0043204
  perikaryon (rat ortholog IEA) → **KEEP_AS_NON_CORE**.
- GO:0030316 osteoclast differentiation, GO:0046849 bone remodeling (IBA/IEA/ISS) →
  **KEEP_AS_NON_CORE**.

## New pubs cached this session
None (both cited PMIDs already cached).
