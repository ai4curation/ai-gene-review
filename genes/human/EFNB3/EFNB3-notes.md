# EFNB3 (Ephrin-B3, Q15768) curation notes

Part of LIGANDS_IN_SIGNALING batch 14 (human ephrin family). Reviewed against the merged
`genes/human/EFNB1` review and `modules/ephrin_receptor_signaling.yaml`.

## Identity / architecture (UniProt Q15768)
- Single-pass type I transmembrane protein. Signal 1–27; extracellular 28–226; TM 227–247;
  cytoplasmic tail 248–340 with a C-terminal PDZ-binding MOTIF 338–340. "Belongs to the ephrin
  family." PANTHER PTHR11304 (EPHRIN). InterPro IPR001799, IPR019765.
- UniProt FUNCTION: "Cell surface transmembrane ligand for Eph receptors ... contact-dependent
  bidirectional signaling ... forward signaling ... reverse signaling. May play a pivotal role in
  forebrain function. Binds to, and induce the collapse of, commissural [axons] ...". EFNB3 is
  one of the two transmembrane (B-class) ephrins; highly expressed in CNS (floor plate, roof plate,
  hindbrain, forebrain).

## Core function
- **Forward ligand step (primary core):** plasma-membrane **receptor ligand activity**
  (GO:0048018), directly contributing the ligand-engagement step of the **ephrin receptor
  signaling pathway** (GO:0048013). EFNB3 binds and activates EphB receptors and, cross-class, EphA4.
  - [PMID:8808709 "the two transmembrane ligands bind and activate the other major subclass of receptors (represented by Elk)"] — Elk-L3 = EFNB3, one of the two transmembrane Eph ligands; IDA for receptor binding and pathway.
  - [PMID:9126477 "This family encodes ligands of EPH-related tyrosine kinase receptors"] — EPLG8/LERK-8 = EFNB3.
- **Reverse signaling (second core):** cytoplasmic tail C-terminal PDZ-binding motif binds
  PDZ-domain proteins → **PDZ domain binding** (GO:0030165).
  - [PMID:36115835 "we measure the affinities of 65,000 interactions involving PDZ domains and their target PDZ-binding motifs (PBM)"] — the ~18 partners in this dataset (DLG, MAGI, scribble, PICK1, etc.) bind the EFNB3 C-terminal PBM.

## Biology (non-core contexts)
- CNS midline axon guidance; patterning of the corticospinal tract and spinal locomotor circuitry
  (ephrin-B3 is the midline EphA4 ligand); negative regulation of axonogenesis (mouse ortholog
  O35393, ISS/IEA). Glutamatergic synapse / dendritic spine and synapse development.

## Action decisions
- GO:0005005 transmembrane-ephrin receptor activity (TAS PMID:9126477, assigned_by PINC 2003) →
  MODIFY → GO:0048018 **receptor ligand activity**, + source_defect (WRONG_TERM, PINC): GO:0005005
  is defined "Combining with a transmembrane ephrin to initiate a change in cell activity" (OLS) —
  i.e. the **receptor's** activity. EFNB3 is the **ligand**, so the receptor-activity term was
  applied to the wrong side of the interaction; the informative ligand-side term is GO:0048018.
- GO:0046875 ephrin receptor binding (IBA; IDA PMID:8808709; IPI PMID:11519828 EphA1 P29320) →
  MODIFY → GO:0048018 (convention; MODIFYed IBA needs no phylo).
- GO:0048013 ephrin receptor signaling pathway (IBA; IDA PMID:8808709) → ACCEPT (core).
- GO:0005515 protein binding rows by partner:
  - EphA4 (P54764; PMID:19875447, 23812375, 28514442, 33961781) → MODIFY → GO:0048018.
  - PDZ partners (PMID:36115835 set; DLG1 Q12959, PICK1 Q9NRD5 from PMID:33961781) → MODIFY → GO:0030165.
- GO:0005886 plasma membrane (IBA; IDA 17251577; IEA ARBA; TAS 9126477; TAS Reactome×27) → ACCEPT (core location).
- GO:0016020 membrane (IEA IPR+SubCell) → MODIFY → GO:0005886.
- GO:0007267 cell-cell signaling (IEA ARBA; TAS 9126477) → MODIFY → GO:0048013 (matches EFNB1).
- GO:0007399 nervous system development (IEA ARBA; TAS 9126477) → KEEP_AS_NON_CORE (general developmental;
  GO:0007411 axon guidance is NOT an is_a descendant of GO:0007399 per OLS, so not TOO_GENERAL).
- GO:0007411 axon guidance (IBA) → KEEP_AS_NON_CORE (consistent with EFNB1/EFNB2; no human experimental row).
- GO:0050771 negative regulation of axonogenesis (IEA/ISS, mouse ortholog) → KEEP_AS_NON_CORE.
- Synaptic location/process terms (GO:0042734, GO:0098978, GO:0098686, GO:0099557) → KEEP_AS_NON_CORE (neuronal context).

## Cross-checks
- OLS confirms GO:0005005 is a receptor-side activity; GO:0048018 virus/receptor ancestry not relevant here.
- Only GO:0005005, GO:0046875, GO:0005515 MF rows are MODIFYed; no IBA row is REMOVEd/MARKed → no phylo needed.
- Shared terms with EFNB2 (GO:0046875, GO:0005886, GO:0007411, GO:0048013, GO:0016020, GO:0042734,
  GO:0098978, GO:0005515) take the same actions in both genes.
