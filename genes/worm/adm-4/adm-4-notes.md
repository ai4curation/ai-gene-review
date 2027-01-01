# adm-4 notes

Notch pathway family curation (nematode_notch_signaling module batch). Fetched first with
`just fetch-gene worm adm-4`; full GOA set reviewed row by row. Phylo run for IBA rows
(`adm-4-phylo.yaml`). Primary papers quoted verbatim from cached `publications/` files;
abstract-only cache noted where applicable (PMID:12110170 and PMID:10804188 are abstract-only
in cache, quotes are from their abstracts).

Core call: ADAM17/TACE-family metalloendopeptidase at the plasma membrane that, redundantly with SUP-17/ADAM10, mediates S2 ectodomain shedding of LIN-12/GLP-1 Notch receptors.

Boundary/deferrals: reviewed family members on main (lag-1, lag-2, apx-1, sel-8/lag-3,
sel-12, sup-17, lin-12, glp-1) were not re-curated; peripheral DSL ligands
(arg-1, dsl-1..dsl-7) are module annotons without individual reviews in this batch.

Claude-review fix (PR #11561): GO:0006508/GO:0008237 reworded so each row's own evidence supports the term; core metalloendopeptidase regrounded on TACE orthology plus the Peptidase_M12B domain line; NEW GO:0007220 gains the sup-17 comparator check.
