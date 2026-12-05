# MKNK1 manual review notes

## Manual curation

Deep research was not available during this review. I reviewed the cached UniProt entry, seeded GOA rows, local PMID caches, the PAINT tree summary in `MKNK1-phylo.yaml`, and the Reactome event cache for the SPRY2 reaction.

MKNK1 is a MAPK signal-integrating serine/threonine kinase downstream of ERK and p38. PMID:9155018 identifies MNK1 as a MAP kinase-activated protein kinase activated through ERK and p38 pathways, PMID:17130135 shows the human Thr-209 and Thr-214 activation-loop sites are both needed for activity in HER2-overexpressing cells, and UniProt records serine- and threonine-protein kinase Rhea reactions supported by PMID:11463832 and PMID:9155018.

The curated FUNCTION text describes phosphorylation of EIF4E and links MKNK1 to environmental-stress and cytokine responses. Reactome additionally asserts phosphorylation of SPRY2 on Ser112 and Ser121 by phosphorylated MNK1; this supports a true protein-serine/threonine kinase role but is a secondary substrate-level branch rather than a separate core process.

The PTHR24349 PAINT rows for `GO:0004683`, `GO:0005516`, and `GO:0009931` are broad family-root placements in a heterogeneous CAMK superfamily. The calcium-dependent kinase rows are seeded by distant CAMK/CDPK paralogs rather than by MKNK/MAPKAPK5 members, and the root calmodulin-binding placement does not establish a calcium/calmodulin-specific function for the MAPK-activated kinase branch.
