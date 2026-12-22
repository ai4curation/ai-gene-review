# PANTHER Family Review: PTHR10846

## Family Overview

| Property | Value |
|----------|-------|
| **Family ID** | PTHR10846 |
| **Family Name** | SODIUM/POTASSIUM/CALCIUM EXCHANGER |
| **Structured review** | [PTHR10846-review.yaml](PTHR10846-review.yaml) |
| **Status** | DRAFT (2026-12-22) |

The family holds the animal K+-dependent Na+/Ca2+ exchangers (NCKX1-5, SLC24A1-5) and a
prokaryotic subfamily, SF8 (YrbG), whose archaeal members NCX_Mj (MJ0091) and MaX1 are
K+-independent Na+/Ca2+ exchangers. The bacterial members (YrbG, CaxA) have no measured
transport, and CaxA may be H+-coupled. SF8 is not flagged as diverged: it keeps the Ca2+/Na+
antiport read here as ancestral, and K+ coupling is read as a gain in the NCKX lineage. SF61
(NCKX5) is flagged, for its trans-Golgi location, which PAINT already records with an IRD of
plasma membrane at the NCKX5 node.

## PAINT rows reviewed

The verdicts are read against the family's PAINT slice (`PTHR10846-paint.tsv`) and tree-nodes
listing (`PTHR10846-tree-nodes.yaml`), both from PANTHER 19.0.

| Node | Term | Verdict | Proposed PAINT change |
|------|------|---------|-----------------------|
| PTN000090975 (root, LUCA) | GO:0005262 calcium channel activity | WRONG_NODE (term wrong for every member) | REMOVE_IBD |
| PTN000090975 | GO:0008273 calcium, potassium:sodium antiporter activity | TOO_DEEP (reaches K+-independent SF8; all 12 seeds below PTN000851899) | MOVE_IBD to PTN000851899 |
| PTN000090975 | GO:0070588 calcium ion transmembrane transport | SOUND | none |
| PTN000090975 | GO:0006874 intracellular calcium ion homeostasis | UNRESOLVED (seeds below PTN000851899; no PAINT loss; prokaryotic role unmeasured) | none yet |
| PTN000090975 | GO:0005886 plasma membrane | SOUND (seeds on both root branches; SF61 already stopped by IRD) | none |
| PTN002586309 (Euteleostomi, NCKX5) | NOT GO:0005886 plasma membrane (IRD) | LOSS_SUPPORTED | none |
| PTN000851844 (lancelet leaf, SF73) | NOT GO:0005886 plasma membrane (IRD) | UNRESOLVED (no data on SF73) | none |
| PTN000851795 (Chordata) | GO:0060291 long-term synaptic potentiation | TOO_DEEP (node spans NCKX1 and NCKX2) | MOVE_IBD to PTN002586362 |
| PTN000851795 | GO:0060292 long-term synaptic depression | WRONG_NODE (seed shows increased LTD) | REMOVE_IBD |
| PTN000091013 (Tetrapoda) | GO:0007608 sensory perception of smell | SOUND | none |
| PTN002586309 | GO:0005802 trans-Golgi network | SOUND | none |

A new IBD of GO:0005432 calcium:sodium antiporter activity at the Archaea-Eukaryota node
PTN000090976 is suggested in the term assessments; the schema has no action for adding one.

## What the tree and PAINT slice show

- The eight plasma membrane seeds sit on both branches below the root, with E. coli YrbG the
  seed on the Eubacteria branch, so the root placement is bracketed. PAINT stops the row at
  PTN002586309 (21 of the 24 SF61 leaves) and at one lancelet leaf, PTN000851844.
- PTN000851899, a duplication after Unikonts and before Eumetazoa covering 162 of 206 leaves,
  is the common ancestor of every GO:0008273 seed and lies six steps below the root, on its
  Archaea-Eukaryota branch.
- PTN000851795 is a Chordata node of 49 leaves in 22 species (SF41, SF36 and SF72). The NCKX2
  clade below it is PTN002586362 (Euteleostomi, 24 leaves), read from the lineage in the mouse
  Slc24a2 tree extract.

## What is still open

- GO:0006874 at the root: whether the prokaryotic exchangers set cytosolic Ca2+ in vivo.
- The lancelet IRD at PTN000851844, and the 3 SF61 leaves outside PTN002586309 that still
  inherit plasma membrane.
- The listing gives leaf counts and taxa, not leaf lists, so that SF8 lies outside
  PTN000851899 and that PTN002586362 holds exactly the SF41 leaves are read from node scope
  and leaf counts. The family validator could not check the MOVE_IBD targets against the
  PANTHER tree from this environment.
