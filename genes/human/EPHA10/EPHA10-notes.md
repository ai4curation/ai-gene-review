# EPHA10 (Q5JZY3) curation notes

## Sources and search

No provider deep-research file is available (no API keys in this session). The
literature on EPHA10 is sparse. Cached publications used (fetched with
`just fetch-pmid`):

- PMID:15777695 (abstract only) - identification, isoforms, testis expression,
  ephrin-A binding
- PMID:34431498 (full text) - biochemistry of the EphB6/EphA10 intracellular regions
- PMID:36048850 (abstract only) - 5'UTR variant upregulating EPHA10 in
  autosomal dominant hearing loss (DFNA88)

The full-length paper on EphA10 itself is limited: [source: PMID:34431498 "Currently, our functional understanding of the EphB6 pseudokinase is limited, while EphA10 is unstudied."]

## Identity, isoforms, expression

- Last-identified EphA receptor; three isoforms (one soluble, two TM)
  [source: PMID:15777695 "We report the identification of three putative EphA10 isoforms: one soluble and two transmembrane isoforms. One of the latter isoforms lacked the sterile alpha motif commonly found in Eph receptors."]
- UniProt: isoform 2 (Epha10s) is the secreted form; the IDA/IPI rows in GOA are
  on Q5JZY3-2.
- Mainly testis [source: PMID:15777695 "expression studies show that EphA10 mRNA is mainly expressed in testis"].
  Also cochlea in mouse (PMID:36048850).

## Ligand binding

- [source: PMID:15777695 "Binding studies to ephrin ligands suggests that this receptor belongs to the EphA subclass of Eph receptors binding mainly to ephrin-A ligands."]
  GOA IPI partners are EFNA3 (P52797), EFNA4 (P52798), EFNA5 (P52803).
- Ephrin-A ligands are GPI-anchored, so the IDA row's term GO:0005005
  (transmembrane-ephrin, i.e. ephrin-B) names the wrong ligand class; the
  GPI-ephrin sibling GO:0005004 would have been the matching term, but both sit
  under transmembrane receptor protein tyrosine kinase activity. Abstract-only:
  the assay format (receptor-Fc vs soluble isoform) is not visible in the cache.

## Kinase-dead pseudokinase

- Lacks the beta3 Lys and catalytic/activation-loop Asp residues
  [source: PMID:34431498 "as would be expected for EphB6 and EphA10, which have substitutions of the β3 Lys, and Asp residues in both the activation and catalytic loops"].
- Binds ATP (KD ~95 uM) [source: PMID:34431498 "Each of EphB6 and EphA10 bound ATP with an apparent KD of 94 μM and 95 μM, respectively"].
- Intracellular region is monomeric in solution and conformationally flexible.
- No direct demonstration of catalytic inactivity for EPHA10 (the GOA NOT row
  is IKR, from the residue substitutions), consistent with [source: PMID:34431498 "The central pseudokinase domains of both EphB6 and EphA10 lack catalytic activity"].

## Physiology

- Hearing loss: a 5'UTR variant raises EPHA10 expression [source: PMID:36048850 "The variant caused upregulation of EPHA10 which may result from promoter activity enhancement after sequence change."]
  Mechanism unknown; fly Eph overexpression affected chordotonal organs.
- No experimental data on EPHA10 in ephrin signalling, axon guidance or dendrites.

## Ontology issue (kinase inheritance)

GO:0005005 is_a GO:0005003 is_a GO:0004714 (RTK activity), contradicting the
NOT|enables GO:0004672 IKR row. GO has no "ephrin binding" MF term (OLS search
for "ephrin binding" returns only ephrin receptor binding GO:0046875, which is the
ligand-side term). Decision: MODIFY the GO:0005005 rows and the ephrin-A IPI rows
to a proposed new term "ephrin binding" (NTR), recorded in proposed_new_terms. A
GO request to reparent the ligand-named ephrin receptor terms off the kinase
class is being drafted in the receptor-kinase inheritance project (open PR).

## Review decisions summary

- NOT protein kinase activity IKR: ACCEPT.
- GO:0005005 IBA and IDA (isoform 2): MODIFY -> NTR ephrin binding; IDA also gets
  a WRONG_TERM source defect (ligand class, PROBABLE).
- Protein binding IPI to EFNA3/4/5: MODIFY -> NTR ephrin binding.
- ATP binding IDA/IEA: KEEP_AS_NON_CORE.
- Plasma membrane IBA/IEA/TAS: ACCEPT; membrane IEA: TOO_GENERAL; extracellular
  region IEA (secreted isoform 2): KEEP_AS_NON_CORE.
- Ephrin receptor signaling pathway IBA and IEA (isoform 2), RTK signalling IEA,
  axon guidance IBA, dendrite IBA: MARK_AS_OVER_ANNOTATED (no EPHA10 data;
  testis-restricted pseudokinase).

## Revision after PR review (2026-12-07)

- Added the missing GOA row: GO:0005515 IPI (PMID:15777695) on isoform
  Q5JZY3-2 with EFNA4 (UniProtKB:P52798); MODIFY -> NTR ephrin binding like the
  other EFN rows. Coverage now 28 review rows for 28 GOA rows (checked by term,
  evidence, reference, isoform and WITH/FROM).
- Dropped the uncited "overexpressed in some cancers" clause from the description.
- Moved the ligand-sequestering decoy idea and the GO-gap remark out of
  core_functions (the decoy idea is covered by the ligand-sink suggested question).
- The NTR justification now cites GO:0019955 cytokine binding (is_a protein
  binding, checked in OLS) as precedent for a receptor-side ligand-binding term.
  EPHB6 now proposes the same NTR.
- Shared artifact: this review quotes
  `genes/human/EPHB6/EPHB6-bioinformatics/RESULTS.md` for the EPHA10 residue
  evidence. Editing that file can break EPHA10's quotes; run
  `just validate-quotes` after any change to it.

## Second revision after PR review (2026-12-08)

- Description and core function now say that ephrin-A binding was shown only
  on the soluble secreted isoform (Q5JZY3-2, Epha10s; the GOA IDA/IPI rows from
  PMID:15777695 are on that isoform); binding by the transmembrane isoforms is
  inferred from the shared Eph ligand-binding domain (isoform 2 keeps residues
  1-283 and lacks the fibronectin repeats and TM segment). GO:0005576 was not added to the core
  locations: its only GOA row is an IEA UniProt-SubCell mapping kept as non-core.
- Added a BIOLOGY knowledge gap (physiological function unknown; BP_DARK),
  resolved by the existing suggested experiments
  [source: PMID:34431498 "Currently, our functional understanding of the EphB6 pseudokinase is limited, while EphA10 is unstudied."].
- Reactome: one SUSPECTED / CHECK source defect on the R-HSA-3928578 plasma
  membrane TAS row. EPHA10 (Q5JZY3) is a participant of the autophosphorylation
  reaction and of R-HSA-3928607 (p-EPHs bind VAV2,3), read from the Reactome
  content service on 2026-12-08.
- The CREATE history record was restored to its original text (27 rows); the
  27 -> 28 correction lives only in the later EDIT record.
- Status set to COMPLETE.

## Follow-up revisions (2026-12-11)

Carried from the optional suggestions on ai4curation/ai-gene-review#7826.

- GO:0048013 IEA (GO_REF:0000108, isoform 2): MARK_AS_OVER_ANNOTATED changed to REMOVE. It is
  a mechanical inter-ontology product of the GO:0005005 IDA row, which this review modifies to
  ephrin binding, so its source term is retracted. It is scoped to the soluble isoform 2, so it
  does not contradict the family-level IBA row for the same term, which stays over-annotated.
- The plasma-membrane IBA reason now names the activity active there: ephrin-A binding by the
  transmembrane isoforms, inferred from the shared ligand-binding domain.
- The knowledge-gap boundary now says "in-cell signalling assay", since PMID:34431498 does
  assay the intracellular region biochemically (ATP binding, effector interactions).
- Already done in the PR's later rounds, so not changed here: the uncited cancer-overexpression
  claim is gone from `description`; the ephrin-binding term request cites GO:0019955 cytokine
  binding as precedent; the shared EPHB6 `RESULTS.md` artifact is flagged above; the ontology
  commentary and decoy speculation are out of `core_functions` (the decoy question is in
  `suggested_questions` and the knowledge gap).
