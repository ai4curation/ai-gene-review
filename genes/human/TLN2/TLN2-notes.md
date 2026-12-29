# TLN2 curation notes

Deep research providers were unavailable for this session (`falcon` and the
Perplexity fallback both exited before producing provider output), so the TLN2
review rests on GOA references, cached primary or review publications, the
existing TLN1 review, UniProt, and the new PTHR19981 PAINT/tree summaries.

PTHR19981 is a compact talin family in the reviewed-protein slice: human TLN1
is already reviewed, human TLN2 was missing, and the remaining representative
reviewed entries are chicken and mouse talins plus Dictyostelium talA/talB and
short FERM-domain proteins. `just paint-losses human TLN2` reports no IRD or
IKR loss on the TLN2 lineage.

The PTHR19981 family review calls the cytoplasm and actin-cytoskeleton PAINT
rows sound at the root, keeps the plasma-membrane, integrin-binding and
focal-adhesion rows for human TLN2 while recommending that PAINT move them to
the bilaterian node PTN000463399, and marks the root cell-cell adhesion IBD as
far too broad from its single Drosophila seed.

The TLN2-specific PMID:27223613 camptodactyly paper only shows predominant
cytoplasmic localization of overexpressed wild-type and S339L TLN2 in HEK293
cells. It does not resolve the HPA cytosol call, so the GO_REF:0000052 cytosol
row is left UNDECIDED rather than accepted with a cytoplasm quote.
