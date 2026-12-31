# Nematode glutamatergic synaptic transmission module — drafting notes

## 2026-12-31 (DRAFT)

Added alongside the glr-1 gene review (PR #11268) at Chris's request to
consider modules for the worm batch. Warranted despite a single curated gene:
the excitatory AMPA arm is a heteromeric complex (GLR-1/GLR-2 pore, SOL-1/
SOL-2 auxiliary subunits) plus an abundance-control layer, and it complements
the existing inhibitory `nematode_glutamate_gated_chloride_channels` module.

- Only glr-1 is accession-pinned and function-asserted (GO:0004971, its review
  core); glr-2/sol-1/sol-2/usp-46 are gene-level pending their own reviews.
- NMDA/kainate arms and presynaptic eat-4/VGLUT release are context/inputs.
- Quotes verbatim from publications already on the PR branch.

## Completeness expansion (2026-12-31, Chris: modules include all relevant genes)

- Curated in this PR: glr-2, sol-1, sol-2, usp-46 (full reviews). sol-1
  synapse row miscited slo-1 paper (symbol collision), re-sourced.
- eat-4 presynaptic annoton from main review core; nmr-1 NMDA annoton,
  nmr-2 coexpression annoton; stg-1/stg-2 TARP gene annotons.
- Peripheral optional parts: glr-3..glr-8 expression annotons, glt-3/6/7
  distal clearance annotons. Boundary: glt-1/4/5, lin-10/cni-1 trafficking,
  inhibitory chloride channels separate module.
