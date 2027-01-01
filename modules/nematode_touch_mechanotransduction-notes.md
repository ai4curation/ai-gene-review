# Nematode touch mechanotransduction module — drafting notes

## 2026-12-31 (DRAFT)

Added alongside the mec-4 gene review (PR #11267) at Chris's request to
consider modules for the worm batch. Warranted despite a single curated gene:
the mechanism is a multi-part complex (MEC-4/MEC-10 pore plus MEC-2 and
MEC-6/POML-1 expression factors), so the module records partner roles the
mec-4 review alone cannot, following the complex-module precedent
(e.g. `dmel_crac_channel_complex`).

- Only mec-4 is accession-pinned and function-asserted (GO:0140135, its review
  core); mec-10/mec-6/mec-2 are gene-level pending their own reviews.
- Force-gating mechanism (membrane tension vs tether) left unasserted.
- Quotes verbatim from publications already on the PR branch
  (PMID:26941331, PMID:18094248, PMID:12478294).

## Completeness expansion (2026-12-31, Chris: modules include all relevant genes)

- Curated in this PR: mec-10, mec-2, mec-6, poml-1, unc-24 (full reviews).
  Key calls: mec-2/unc-24 inhibitor IBA wrong sign (positive regulators);
  mec-6/poml-1 esterase over-annotated, ER chaperone core.
- Annotons: mec-5/mec-9 ECM, mec-7/mec-12 microtubules, mec-14 (main review,
  process only), mec-18 (process only).
- Boundary: mec-1/mec-3/mec-8/mec-15/mec-17 developmental/maintenance
  follow-ups, not parts.
