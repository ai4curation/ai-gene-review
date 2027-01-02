# clsA curation notes

Reviewed UniProt Q88C19 is cardiolipin synthase A. It contains two PLD
phosphodiesterase domains and is assigned the PG+PG cardiolipin reaction
RHEA:31451 [source: file:PSEPK/clsA/clsA-uniprot.txt "Reaction=2 a 1,2-diacyl-sn-glycero-3-phospho-(1'-sn-glycerol) = a cardiolipin + glycerol"].

P. putida KT2440 lipidomics detects cardiolipin and the pathway reconstruction
includes two cardiolipin synthase loci [source: PMID:21895997 "cls, cls‐2 – cardiolipin synthase"].
This supports the pathway context but does not resolve the condition-specific
division of labor among KT2440 paralogs.

The exact synthase activity, cardiolipin biosynthesis, and inner-membrane
location are appropriate core annotations. Comparative deletion lipidomics is
needed to distinguish ClsA from ClsB and candidate ClsC-like enzymes.

## 2026-11 update

Re-reviewed to completion alongside the E. coli exemplar in `genes/ECOLI/` used by the
module `bacterial_phosphatidylglycerol_cardiolipin_biosynthesis`. Broad parent terms
(membrane, phospholipid or lipid biosynthesis, generic transferase or catalytic activity)
that were previously kept as non-core are now refined with MODIFY to the specific terms
the gene carries, so that same-term rows are treated the same way across the PSEPK and
E. coli orthologues. Every row now cites vetted family-level or curated evidence. No
deep-research provider key was available.
