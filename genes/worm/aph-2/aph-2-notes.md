# aph-2 notes

Notch pathway family curation (nematode_notch_signaling module batch). Fetched first with
`just fetch-gene worm aph-2`; full GOA set reviewed row by row. Phylo run for IBA rows
(`aph-2-phylo.yaml`). Primary papers quoted verbatim from cached `publications/` files;
abstract-only cache noted where applicable (PMID:12110170 and PMID:10804188 are abstract-only
in cache, quotes are from their abstracts).

Core call: Nicastrin subunit of gamma-secretase at the cell surface: essential non-catalytic component contributing to intramembrane cleavage of GLP-1/LIN-12 Notch receptors.

Boundary/deferrals: reviewed family members on main (lag-1, lag-2, apx-1, sel-8/lag-3,
sel-12, sup-17, lin-12, glp-1) were not re-curated; peripheral DSL ligands
(arg-1, dsl-1..dsl-7) are module annotons without individual reviews in this batch.

Claude-review fix (PR #11561): PMID:11792846 (full text, already in this PR) now cited for APH-2 surface localization, Aph pharynx/embryo phenotypes, cell-fate and egg-laying rows, replacing decorative abstract-only PMID:10804188 quotes; contributes_to NEW regrounded on the essential-subunit/catalyzes sentence.
