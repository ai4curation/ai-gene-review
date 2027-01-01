# aph-1 notes

Notch pathway family curation (nematode_notch_signaling module batch). Fetched first with
`just fetch-gene worm aph-1`; full GOA set reviewed row by row. Phylo run for IBA rows
(`aph-1-phylo.yaml`). Primary papers quoted verbatim from cached `publications/` files;
abstract-only cache noted where applicable (PMID:12110170 and PMID:10804188 are abstract-only
in cache, quotes are from their abstracts).

Core call: Essential non-catalytic gamma-secretase subunit: stabilizes/assembles the complex, enables presenilin accumulation and APH-2/nicastrin cell-surface localization, and thereby contributes to intramembrane cleavage of LIN-12/GLP-1.

Boundary/deferrals: reviewed family members on main (lag-1, lag-2, apx-1, sel-8/lag-3,
sel-12, sup-17, lin-12, glp-1) were not re-curated; peripheral DSL ligands
(arg-1, dsl-1..dsl-7) are module annotons without individual reviews in this batch.

Claude-review fix (PR #11561): GO:0030674 adaptor IBA corrected to ACCEPT/core MF (IBD is the Eukaryota family root PTN000306732, not the vertebrate seed MRCA); amyloid REMOVE now quotes PMID:8265668 on APL-1 lacking the beta-amyloid peptide; decorative non-core quotes regrounded in the PMID:11792846 full text; fly-cell cleavage evidence framed as such.
