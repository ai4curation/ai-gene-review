# HIPK1 curation notes

HIPK1 is one of four human PTHR24058 homeodomain-interacting protein kinases
reviewed in this branch. It has an N-terminal CMGC kinase domain, a nuclear
localization region and a large C-terminal regulatory region, and its GOA file
contains 46 existing rows.

Deep research note: `just deep-research-claude-code human HIPK1` was attempted
on 2026-12-05, but the only available provider exited with `Not logged in`.
The review is therefore being built manually from fetched GOA, UniProt, PAINT,
Reactome and PMID caches.

PANTHER note: PTHR24058 is already locally reviewed as a heterogeneous DYRK,
HIPK and PRP4-family kinase family. The broad serine/threonine kinase IBA
node is assessed as sound, while family-level localization and downstream
process transfers need subfamily-aware review rather than automatic acceptance.

Reviewed annotations: HIPK1's direct, core annotations are its CMGC
serine/threonine kinase activity, PAGE4 phosphorylation, nuclear localization
and TNF-triggered cytoplasmic ASK1/JNK apoptotic signaling. The mouse Hipk1/2
developmental eye, hematopoiesis and angiogenesis rows were kept as non-core.
The Hipk1-node PML-body, Smoothened/Hedgehog and DNA-damage p53 IBA transfers
were kept as non-core, the adherens-junction transfer was treated as
over-propagated, and exact HPA/Reactome subcompartment calls were left
undecided where the cached evidence only reached nucleus or cytoplasm.
