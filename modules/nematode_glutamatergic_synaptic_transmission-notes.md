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
