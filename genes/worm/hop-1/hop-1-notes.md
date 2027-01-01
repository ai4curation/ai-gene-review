# hop-1 notes

Notch pathway family curation (nematode_notch_signaling module batch). Fetched first with
`just fetch-gene worm hop-1`; full GOA set reviewed row by row. Phylo run for IBA rows
(`hop-1-phylo.yaml`). Primary papers quoted verbatim from cached `publications/` files;
abstract-only cache noted where applicable (PMID:12110170 and PMID:10804188 are abstract-only
in cache, quotes are from their abstracts).

Core call: Catalytic presenilin subunit of gamma-secretase: intramembrane aspartic endopeptidase cleavage (S3) of LIN-12/GLP-1 Notch receptors, redundant with SEL-12 in development and uniquely required for adult germline stem-cell maintenance.

Boundary/deferrals: reviewed family members on main (lag-1, lag-2, apx-1, sel-8/lag-3,
sel-12, sup-17, lin-12, glp-1) were not re-curated; peripheral DSL ligands
(arg-1, dsl-1..dsl-7) are module annotons without individual reviews in this batch.

Claude-review fix (PR #11561): GO:0006509 reason mirrors sel-12 (S3 intramembrane cut, not S2 shedding; GO:0031293 added to core directly_involved_in); amyloid REMOVE now quotes PMID:8265668; GO:0004175 reworded so the row's own catalytic evidence supports the term.
