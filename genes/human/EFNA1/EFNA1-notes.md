# EFNA1 (Ephrin-A1, P20827) review notes

## Identity and architecture
- HGNC:3221, human EFNA1 / ephrin-A1; aliases LERK-1 (EPLG1), immediate-early response
  protein B61, TNF alpha-induced protein 4 (TNFAIP4). 205 aa precursor.
- Class-A ephrin: **GPI-anchored** cell-surface ligand. Signal peptide 1-18, mature chain
  19-182 (Ephrin-A1), C-terminal propeptide 183-205 removed, GPI-anchor amidated Ser182
  [file:human/EFNA1/EFNA1-uniprot.txt FT LIPID 182 "GPI-anchor amidated serine"]. Ephrin
  receptor-binding domain (RBD) 19-151, cupredoxin fold (IPR001799, IPR034252). Member of
  PANTHER PTHR11304 (EPHRIN), subfamily SF19 (EPHRIN-A1).
- Unlike ephrin-B1/B2 (single-pass transmembrane, cytoplasmic tail for reverse signalling),
  class-A ephrins are GPI-anchored and lack a cytoplasmic domain.

## Core function
- Cell-surface GPI-bound ligand for EphA receptor tyrosine kinases [UniProt CC FUNCTION
  "Cell surface GPI-bound ligand for Eph receptors"]. Binds promiscuously EphA receptors on
  adjacent cells → contact-dependent bidirectional (forward + reverse) signalling.
- UniProt SUBUNIT: binds EPHA2, EPHA3, EPHA4, EPHA5, EPHA6, EPHA7, low affinity EPHA1.
  EPHA2 is the preferred/best-characterised receptor.
- Crystal structure of the EphA2/ephrin-A1 complex [PMID:19525919 "present the crystal
  structures of an A-class complex between EphA2 and ephrin-A1"]; cluster architecture
  [PMID:20505120]; cross-class EphA4 binding context [PMID:19836338/19875447].
- Activates EphA2 forward signalling: within 1 min of ephrin-A1 stimulation SHP2 is
  recruited to EphA2, FAK/paxillin are dephosphorylated and integrins/adhesion are
  suppressed [PMID:10655584 "Within one minute after stimulation of EphA2 with its ligand,
  ephrin-A1, the protein tyrosine phosphatase SHP2 is recruited to EphA2"]. In T cells,
  ephrin-A1 triggers EphA3 phosphorylation, c-Cbl phosphorylation and EphA receptor
  down-regulation [PMID:12794130].

Core MF = **GO:0048018 receptor ligand activity** (matches EFNB1 review + module
ephrin_receptor_signaling.yaml; supersedes keeping GO:0046875 as core). Directly involved
in **GO:0048013 ephrin receptor signaling pathway**. Location **GO:0005886 plasma membrane**.
(NB: the GPI-specific terms GO:0031362 and GO:0046658 are both flagged obsolete in the repo's
GO snapshot, so no NEW GPI-anchor location row was added; plasma membrane is the sanctioned
fallback.)

## Key biology / physiological roles (peripheral / non-core BP)
- **Angiogenesis**: EFNA1/B61 is the original TNF/IL1-inducible angiogenic ephrin; regulates
  vascular endothelial differentiation and migration via EPHA2 [UniProt FUNCTION "Involved in
  angiogenesis, regulating vascular endothelial cell differentiation and migration through
  activation of EPHA2"]. GO:0045765 regulation of angiogenesis, GO:0043535 regulation of
  blood vessel endothelial cell migration (IEA from mouse ortholog) → KEEP_AS_NON_CORE.
- **Heart/valve development** (via EphA3, inhibiting cardiac-cushion EMT): aortic/mitral
  valve morphogenesis, endocardial cushion EMT, negative regulation of EMT. Mouse BHF-UCL
  ISS/IEA → KEEP_AS_NON_CORE (developmental context downstream of ligand activity).
- **Soluble secreted form**: cleaved from the membrane by a metalloprotease to a soluble
  monomeric functional ligand [PMID:18794797 "ephrinA1 is released from GBM and breast
  adenocarcinoma cells as a soluble, monomeric protein"; "ephrinA1 is cleaved from the plasma
  membrane of GBM cells, an event which involves the action of a metalloprotease"]. Supports
  GO:0005576 extracellular region (KEEP_AS_NON_CORE, processed soluble form).
- **Axon guidance / growth-cone collapse**: conserved class-A ephrin role; IBA. KEEP_AS_NON_CORE.
- **Amyloid/APP (Alzheimer context)**: ligand-activated EphA4 signalling regulates APP/C99/AICD
  proteolysis and Aβ via a Lyn pathway [PMID:24217950 "ligand-activated EphA4 signaling governs
  the proteostasis of C99, AICD, and Aβ"]. EFNA1 is the upstream activating ligand; the
  proteolysis is performed by secretases/proteasome downstream → the distal process terms
  (GO:1902004 amyloid-beta formation, GO:1902993 APP catabolic process, GO:0050821 protein
  stabilization) are MARK_AS_OVER_ANNOTATED for the ligand; GO:0048013 (ephrin receptor
  signaling pathway) and GO:1902533 (positive regulation of intracellular signal transduction)
  retained (ACCEPT / KEEP_AS_NON_CORE).

## Annotation decisions (summary)
- GO:0005515 protein binding (IPI, partners EPHA2/EPHA4/EPHA1) → **MODIFY → GO:0048018
  receptor ligand activity** (cognate EphA receptors it activates), per ephrin convention.
- GO:0046875 ephrin receptor binding (IBA, IEA, IPI) → **MODIFY → GO:0048018** (no phylo
  needed for MODIFY). IBA IBD node PTN000885159 in PTHR11304.
- GO:0048018 receptor ligand activity (existing IDA rows) → **ACCEPT** (core).
- GO:0048013 ephrin receptor signaling pathway (IBA/IDA/IEA/IGI) → **ACCEPT** (core).
- GO:0005886 plasma membrane (EXP/IBA/IC/IEA/NAS/TAS) → **ACCEPT**.
- GO:0016020 membrane (IEA InterPro) → **MODIFY → GO:0005886 plasma membrane**.
- GO:0005925 focal adhesion (is_active_in, IDA 10655584) → **MARK_AS_OVER_ANNOTATED**
  (FAK/focal-adhesion effects occur in the EphA2-bearing responding cell, not a site where
  the ligand executes its MF).
- GO:0033629 obsolete negative regulation of cell adhesion mediated by integrin (IDA),
  GO:0034446 substrate adhesion-dependent cell spreading (IDA) → **MARK_AS_OVER_ANNOTATED**
  (obsolete term / downstream integrin-adhesion effect in the responding cell).
- GO:0000122 negative regulation of transcription by RNA Pol II (IEA+ISS, mouse ortholog)
  → **MARK_AS_OVER_ANNOTATED** (a GPI-anchored extracellular ligand does not itself regulate
  Pol II transcription; distal readout).

## New pubs cached this session
None (all cited PMIDs already cached; 17332925, 23661698, 7838529 not cached but not quoted).
