# Nematode DMRT male differentiation module — drafting notes

## 2026-12-31 (DRAFT)

Added alongside the mab-3/dmd-3 gene reviews (PR #8473) at Chris's request to
consider modules for the worm batch. This is the DMRT output layer downstream
of the companion `modules/nematode_sex_determination.yaml` (PR #8406, not yet
on main and not part of this PR; it carries mab-3/dmd-3 as TRA-1 targets);
the new module adds what that one deliberately does not:
the paralogs' differing regulatory sign and their tissue outputs.

### Design decisions

- **Sign asymmetry is explicit.** mab-3 = repressor (GO:0001227, direct
  vit-2/ref-1 repression); dmd-3 = unsigned GO:0000981, matching the two gene
  reviews' core functions. No family-level sign transfer between paralogs.
- **TRA-1 as input node only**, interface to the companion sex-determination
  module (PR #8406);
  upstream cascade not duplicated.
- **mab-23 noted, not modeled** (superseded by the completeness audit below,
  which adds its gene review and models it): acts with dmd-3 in ray neurons
  (PMID:22069471).
- All quotes verbatim from publications already on the PR branch
  (PMID:9927589, PMID:15935777, PMID:18550714, PMID:22069471).

## 2026-12-31 completeness audit: all dimorphic DMRTs modeled

Chris: modules should include all relevant genes, not just reviewed ones.
Boundary restated after claude-review (2026-12-31): the six DMRTs with
dimorphic expression and sex-specific functions in the literature reviewed
here are mab-3, mab-23, dmd-3, dmd-4, dmd-5, dmd-10. The four missing ones
were absent on main and in open PRs, so mab-23, dmd-4, dmd-5 and dmd-10
were curated in full for this PR and modeled as parts 4-6 (mab-23 ray/tail,
dmd-5/dmd-10 male AVG synaptic maintenance, dmd-4 hermaphrodite phasmid
pruning). Outputs renumbered to order 7.

Boundary decisions (curator judgement, explicitly not sourced expression
claims — no file in this PR sources dmd-6/7/8/9, and earlier unsourced
claims about their expression are withdrawn):
- **dmd-6/7/8/9 excluded** pending a sex-specific function in reviewed
  literature; stated boundary, not omission, and to be revisited if such a
  function is found. No claim is made here about total DM-domain gene count
  or about dmd-1/dmd-2, neither sourced in this PR.
- **dmd-11 = dmd-10** is the one checkable synonym claim
  [source: file:worm/dmd-10/dmd-10-uniprot.txt "GN   Synonyms=dmd-11
  {ECO:0000312|WormBase:C34D1.1};"], same locus C34D1.1 as dmd-10, so older
  literature counting them separately double-counts this gene.
- **dmd-4 included despite hermaphrodite specificity**: the one dimorphic
  DMRT acting in the other sex, with opposite TRA-1 sign (TRA-1 promotes
  DMD-4 expression; DMA ubiquitin binding stabilizes it). Excluding it
  would misrepresent the family output layer.
- Sign discipline extended: mab-23/dmd-5/dmd-10/dmd-4 unsigned GO:0000981
  matching their reviews; only mab-3 carries repressor sign.
