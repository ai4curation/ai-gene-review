# MEGF8 family membership in PANTHER 19 and current UniProt

From the repository root, run `python interpro/panther/PTHR46093/bioinformatics/classification.py > interpro/panther/PTHR46093/bioinformatics/classification.tsv`. The script reads the pinned PANTHER 19 release, resolves every distinct node of the PAINT slice, and retrieves current UniProt and Pfam assignments for descendants of the flowering-plant node, the release SF16 leaves, and the human and mouse proteins.

Human Q7Z7M0 and mouse P60882 both map to PTHR46093:SF16 in current UniProt. In the pinned trees, human MEGF8 maps to PTHR23244:SF456 and mouse Megf8 to PTHR24033:SF231. Zebrafish F1QBZ9 maps to PTHR46093:SF16 in both sources. The three proteins share EGF-like, CUB, PSI and kelch-related domain signatures. The different release placements separate orthologs with documented shared developmental functions.

The supplied PAINT slice links nine ancestral nodes to current family members. In the pinned PTHR46093 tree, PTN000582475 contains 76 flowering-plant proteins. The PAINT TreeGrafter table and the release-20 public service both assign the two human IBA origin nodes to PTHR23244.

Run `python interpro/panther/PTHR46093/bioinformatics/clades.py > interpro/panther/PTHR46093/bioinformatics/clades.tsv` after generating the classification table. Among 59 SF3 accessions below the flowering-plant gain, 48 carry PF00887 and three have no Pfam cross-reference. All nine SF2 accessions lack PF00887, although they have other Pfam assignments. These nine constitute the entire PTN001906651 clade.

The InterPro member endpoint returned 20 of its reported 25 reviewed proteins before its pagination cursor expired. Run `python interpro/panther/PTHR46093/bioinformatics/roster.py > interpro/panther/PTHR46093/bioinformatics/roster.tsv` for the independent complete Swiss-Prot roster. It contains 25 accessions, including exactly one human protein, Q7Z7M0.


Run `python interpro/panther/PTHR46093/bioinformatics/release_nodes.py PATH/TO/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz` from the repository root to reproduce `release_nodes.tsv`. The script compares the source mapping to responses labeled release 20 from PANTHER for four relevant families. A lookup covers only those returned trees. The IBD GAF is keyed by PTN and contains no family column.

Run `python interpro/panther/PTHR46093/bioinformatics/placements.py` to reproduce `placements.tsv` from release 19. The common yeast ancestor contains exactly the two experimental seeds. The candidate Euteleostomi node contains eight release-19 sequences. The updated topology is required when considering a replacement for the vertebrate laterality gain.
