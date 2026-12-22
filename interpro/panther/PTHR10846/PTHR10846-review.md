# PANTHER Family Review: PTHR10846

## Family Overview

| Property | Value |
|----------|-------|
| **Family ID** | PTHR10846 |
| **Family Name** | SODIUM/POTASSIUM/CALCIUM EXCHANGER |
| **Structured review** | [PTHR10846-review.yaml](PTHR10846-review.yaml) |
| **Status** | DRAFT (2026-12-20) |

The family holds the animal K+-dependent Na+/Ca2+ exchangers (NCKX1-5, SLC24A1-5) and a
prokaryotic subfamily, SF8 (YrbG), whose archaeal members NCX_Mj (MJ0091) and MaX1 are
K+-independent Na+/Ca2+ exchangers. The bacterial members (YrbG, CaxA) have no measured
transport, and CaxA may be H+-coupled. SF8 is not flagged as diverged: it keeps the Ca2+/Na+
antiport read here as ancestral, and K+ coupling is read as a gain in the NCKX lineage. SF61
(NCKX5) is flagged, for its trans-Golgi location.

## PAINT rows reviewed

| Node | Term | Verdict | Proposed PAINT change |
|------|------|---------|-----------------------|
| PTN000090975 (root, LUCA) | GO:0005262 calcium channel activity | WRONG_NODE (term wrong for every member) | REMOVE_IBD |
| PTN000090975 | GO:0008273 calcium, potassium:sodium antiporter activity | TOO_DEEP (reaches K+-independent SF8) | MOVE_IBD to PTN000851899 |
| PTN000090975 | GO:0070588 calcium ion transmembrane transport | SOUND | none |
| PTN000090975 | GO:0006874 intracellular calcium ion homeostasis | UNRESOLVED | needs the tree |
| PTN000090975 | GO:0005886 plasma membrane | UNRESOLVED (seed bracketing and SF61 loss unread) | check the SF61 loss |
| PTN000851795 | GO:0060291 long-term synaptic potentiation | UNRESOLVED (node spans NCKX1) | probably move to the NCKX2 clade |
| PTN000851795 | GO:0060292 long-term synaptic depression | WRONG_NODE (seed shows increased LTD) | REMOVE_IBD |
| PTN000091013 | GO:0007608 sensory perception of smell | SOUND | none |
| PTN002586309 | GO:0005802 trans-Golgi network | SOUND | none |

A new IBD of GO:0005432 calcium:sodium antiporter activity at the Archaea-Eukaryota node
PTN000090976 is suggested in the term assessments; the schema has no action for adding one.

## What is still needed

data.pantherdb.org was unreachable, so the family's PAINT slice and tree-nodes listing were
not generated. PAINT facts come from QuickGO IBA rows and the committed zebrafish
`slc24a5-phylo.yaml` extract. QuickGO row counts are given separately for IBA rows
(ECO:0000318) and TreeGrafter IEA rows (GO_REF:0000118); for GO:0005262 at PTN000090975 they
are 197 and 2199. On a networked machine run `just fetch-panther-paint PTHR10846`
and `just phylo-family PTHR10846`, fill `paint_snapshot` and `evidence`, and settle the
placement questions listed in the review's `notes`.
