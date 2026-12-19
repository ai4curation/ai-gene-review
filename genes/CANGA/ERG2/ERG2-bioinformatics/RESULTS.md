# ERG2 reference graft

The Q6FKL1 GOA snapshot supplies PTN000788444 on the ER and ergosterol biosynthesis rows. I looked up that node in PANTHER 19.0 family PTHR10868, followed its parents to the root, and compared the resulting path with the family PAINT TSV.

PTN000788444 is a Saccharomycetaceae speciation node with two reference leaves, yeast Erg2 (P32352) and Eremothecium gossypii Q755Q1. Its children are PTN000788445 (SGD S000004815) and PTN000788446 (AGOS_AFL181C). Q6FKL1 is the grafted query and has no separate reference-tree leaf in this release.

The root-to-graft path is PTN001328958 → PTN001280216 → PTN001280217 → PTN001280219 → PTN000788442 → PTN000788443 → PTN001280220 → PTN001280221 → PTN000788444. The family PAINT table assigns the ER to PTN001328958 and ergosterol biosynthesis and C-8 sterol isomerase activity to the Dikarya node PTN001280219. The animal receptor-function node PTN001593709 is outside this path. The target activity row itself is an Ensembl ortholog transfer.

To reproduce with the repository PANTHER release reader, load `PantherRelease(database_path).tree("PTHR10868")`, resolve `tree.an_of["PTN000788444"]`, and inspect `tree.lineage(an)` and `tree.nodes[an].children`. The IBD assertions are in `interpro/panther/PTHR10868/PTHR10868-paint.tsv`.
