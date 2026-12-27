# MEGF8 family membership in PANTHER 19 and current UniProt

From the repository root, run `python interpro/panther/PTHR46093/bioinformatics/classification.py > interpro/panther/PTHR46093/bioinformatics/classification.tsv`. The script reads the pinned PANTHER 19 release, resolves every distinct node of the PAINT slice, and retrieves current UniProt and Pfam assignments for descendants of the flowering-plant node, the release SF16 leaves, and the human and mouse proteins.

Human Q7Z7M0 and mouse P60882 both map to PTHR46093:SF16 in current UniProt. In the pinned trees, human MEGF8 maps to PTHR23244:SF456 and mouse Megf8 to PTHR24033:SF231. Zebrafish F1QBZ9 maps to PTHR46093:SF16 in both sources. The three proteins share EGF-like, CUB, PSI and kelch-related domain signatures. The different release placements separate orthologs with documented shared developmental functions.

Of the nine distinct nodes in the supplied PAINT slice, only PTN000582475 is in the PTHR46093 release tree. It contains 76 flowering-plant proteins and carries the acyl-CoA binding, cytosol and lipid transport gains. The two human IBA rows instead resolve to nodes in PTHR23244. The table identifies the native tree for each assertion so the plant placements can be assessed independently of the mammalian signaling results.

Run `python interpro/panther/PTHR46093/bioinformatics/clades.py > interpro/panther/PTHR46093/bioinformatics/clades.tsv` after generating the classification table. Among 59 SF3 accessions below the flowering-plant gain, 48 carry PF00887 and three have no Pfam cross-reference. All nine SF2 accessions lack PF00887, although they have other Pfam assignments. These nine constitute the entire PTN001906651 clade.

The InterPro member endpoint returned 20 of its reported 25 reviewed proteins before its pagination cursor expired. Run `python interpro/panther/PTHR46093/bioinformatics/roster.py > interpro/panther/PTHR46093/bioinformatics/roster.tsv` for the independent complete Swiss-Prot roster. It contains 25 accessions, including exactly one human protein, Q7Z7M0.
