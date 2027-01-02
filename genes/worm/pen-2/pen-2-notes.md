# pen-2 notes

Notch pathway family curation (nematode_notch_signaling module batch). Fetched first with
`just fetch-gene worm pen-2`; full GOA set reviewed row by row. Phylo run for IBA rows
(`pen-2-phylo.yaml`). Primary papers quoted verbatim from cached `publications/` files;
abstract-only cache noted where applicable (PMID:12110170 and PMID:10804188 are abstract-only
in cache, quotes are from their abstracts).

Core call: Essential non-catalytic gamma-secretase subunit in ER/Golgi membranes: required for complex activity, presenilin accumulation and intramembrane cleavage of LIN-12/GLP-1.

Boundary/deferrals: reviewed family members on main (lag-1, lag-2, apx-1, sel-8/lag-3,
sel-12, sup-17, lin-12, glp-1) were not re-curated; peripheral DSL ligands
(arg-1, dsl-1..dsl-7) are module annotons without individual reviews in this batch.

Claude-review fix (PR #11561): five non-core rows whose IMP/IGI evidence is in the uncached Francis et al. full text no longer quote decorative abstract sentences; each carries a full_text_request (FIND_SUPPORT) with the claim to check. Fly-cell cleavage evidence framed as such.
