# MKNK2 manual review notes

## Manual curation

Deep research was not available during this review. I reviewed the cached UniProt entry, seeded GOA rows, local PMID caches, and the PAINT tree summary in `MKNK2-phylo.yaml`.

MKNK2 is the paralogous MAPK signal-integrating serine/threonine kinase that phosphorylates EIF4E and other RNA-associated substrates. PMID:11463832 reports that active MNK1 and MNK2 reduce cap-dependent translation and links the effect to MNK kinase activity and EIF4E Ser-209 phosphorylation; UniProt records serine- and threonine-protein kinase catalytic reactions from that work.

Two legacy PINC TAS rows cite PMID:8415712, a paper titled "Identification of additional members of human G-protein-coupled receptor kinase multigene family." The paper identifies the MKNK2 synonym GPRK7 in an early sequence-family context; the `GO:0006468` protein-phosphorylation claim is true from PMID:11463832, but the `GO:0007166` cell-surface receptor signaling row is removed as an unsupported transfer.

PMID:21149447 and PMID:18299328 support contextual interferon-gamma/hematopoiesis and arsenic-response roles for Mnk kinases. They show Mnk1/2 knockdown or knockout effects in those settings, but these are stimulus- and tissue-context consequences of EIF4E pathway regulation rather than distinct core activities.

The PTHR24349 PAINT rows for `GO:0004683`, `GO:0005516`, and `GO:0009931` are broad family-root placements in a heterogeneous CAMK superfamily. The calcium-dependent kinase rows are seeded by distant CAMK/CDPK paralogs rather than by MKNK/MAPKAPK5 members, and the root calmodulin-binding placement does not establish a calcium/calmodulin-specific function for the MAPK-activated kinase branch.
