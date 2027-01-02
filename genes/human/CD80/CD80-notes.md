# CD80 review notes

Decisions in this review that are worth a second look.

## Wrong-reference queries

- `GO:0002710` negative regulation of T cell mediated immunity, IDA, **PMID:11015443** (UniProt). The full
  text of that paper is cached and was read here. It is the paper identifying PD-L1 as a ligand of PD-1;
  CD80/B7-1 appears only as an expression comparator on monocytes and dendritic cells, and the single B7-1
  binding experiment reported is negative ("Soluble forms of human B7-1 and B7-2 did not bind immobilized
  human PD-1.Ig"). The claim itself is sound for CD80 through CTLA-4, so the row is kept as non-core and the
  reference is filed as a `WRONG_REFERENCE` query at `PROBABLE`, naming PMID:11279502 as a candidate.
- `GO:0048018` and `GO:0050862`, IDA, **PMID:11279501** (UniProt). The structure in that paper is of CTLA-4
  with **B7-2 (CD86)**, not with CD80, though its abstract frames both B7 ligands as engaging CD28 and
  CTLA-4. The cached record is abstract-only, so this is filed only as a `SUSPECTED` `CHECK`, on the
  `GO:0048018` row, and both rows are accepted on their content.

## Coreceptor activity

Both `GO:0015026` rows (InterPro2GO IEA and a UniProt NAS) are removed. GO:0015026 is defined as combining
with a messenger and, in cooperation with a nearby primary receptor, initiating a change in cell activity;
that is CD28/CTLA-4 beside the T cell receptor, not the B7 ligand presented in trans on the
antigen-presenting cell. A `WRONG_TERM` defect is filed against the IPR037676 mapping, which will fire on
every CD80 orthologue carrying the signature; `GO:0048018` receptor ligand activity is the corresponding
ligand term and is already on four IDA rows here.

## NEW row: protein sequestering activity

`GO:0140311` is proposed (IDA, PMID:31000591) for the cis CD80/PD-L1 interaction, which UniProt curates as a
function but GOA records only as bare protein binding. CD80's ectodomain itself occupies PD-L1 so that it
cannot engage PD-1, and the soluble ectodomain reproduces the effect (PMID:23918985), which is what the term
describes. A curator may prefer to leave this as a process-level statement about PD-1 coinhibition instead.

## Not followed up

- The CD80-NGFR (p75NTR) interaction is reported by three independent extracellular interactome screens and
  carries seven IntAct experiments, but has no assigned consequence; the rows are removed as bare protein
  binding and the interaction is raised in `suggested_questions`.
- PANTHER data is unreachable here (`just phylo` fails), so no node placement was checked for the three IBA
  rows; none is overruled.
