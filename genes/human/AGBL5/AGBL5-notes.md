# AGBL5 review notes

Seeded for the PTHR12756 cytosolic carboxypeptidase family. The GOA file was non-empty and every GOA row was kept as a separate `existing_annotations` entry, including rows that differ only by `WITH/FROM`.

Deep research with `just deep-research-falcon human AGBL1 --fallback perplexity-lite` failed because the configured providers were unavailable in this session, so this review used the UniProt records, current GOA rows, the PANTHER 19 PAINT/phylogeny extracts, cached literature for PMID:17244817, PMID:21303978, PMID:23085998, PMID:24094747 and PMID:25103237, and the already-reviewed AGTPBP1/CCP1 file.

PTHR12756 PAINT places the broad cytoplasm, microtubule-cytoskeleton, metallocarboxypeptidase and tubulin-binding IBDs on the family root, whose sibling branches are PTN000298148 for eukaryotic CCPs and a single Rhodobacterales-like leaf. The family review requests moving those IBDs to PTN000298148; this does not weaken the five human AGBL calls. The centriole and ciliary-basal-body IBDs are single-human-seed placements too high in the tree, so the directly curated AGBL2 and AGBL4 component rows are kept, while the AGBL3 inherited centriole row is over-propagated.
