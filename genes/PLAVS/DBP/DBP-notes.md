# PLAVS DBP notes

## Scope

- Plasmodium vivax Sal-1 DBP (`P22290`, `PVDR_PLAVS`) has five current GOA rows:
  two IntAct IPI rows from PMID:21743458 and three electronic rows for membrane,
  host cell surface receptor binding, and symbiont adhesion.
- Unlike the first P. falciparum batch, DBP has no PANTHER family in the current
  UniProt record. `just paint-losses PLAVS DBP` therefore has no lineage to
  inspect: the actionable cross-clade gap is PANTHER family classification of
  Plasmodium EBL/DBL ligands, not a missed PTN propagation within an existing
  family.

## Evidence synthesis

- Batchelor et al. 2011 crystallized the PvDBP region II DBL domain and showed
  that PvDBP binds the N-terminal host ACKR1/DARC receptor region and uses a
  receptor-promoted RII dimer as the erythrocyte-binding architecture
  [PMID:21743458].
- The ACKR1/DARC IPI row should be refined from bare `GO:0005515` to
  `GO:0046789 host cell surface receptor binding`; the existing InterPro2GO row
  already carries that term electronically.
- The homodimer IPI row is more specific than bare protein binding and should be
  kept because dimer-interface mutations abolished rosetting and a compensating
  salt-bridge switch partially rescued it.
- The `GO:0044650 adhesion of symbiont to host cell` row follows directly from
  DBP's host receptor binding. DBP is the parasite ligand engaging the host
  erythrocyte ACKR1/DARC receptor during the adhesion step of reticulocyte
  invasion.
- The `GO:0016020 membrane` row is broad, but it is the only exact current
  location GOA asserts and it matches UniProt's type I membrane topology. I did
  not add a more specific merozoite plasma-membrane or microneme term because
  the 2011 paper uses EBL localization as background and this PR should avoid
  adding unsupported P. vivax-specific localization.
