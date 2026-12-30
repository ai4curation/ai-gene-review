# PANTHER 19.0 FAM177 alignment

The structure study maps helix 1 to residues 118–147 of human isoform 1 (PMID:39331042). In PantherRelease.alignment("PTHR31206"), find the sequence GEKIASVLGISTPKYQYAIDEYYRMKKEEE in the aligned human Q8N128 leaf AN42. For each listed leaf, print the same 30 alignment columns and count exact matches to the human sequence, including gaps as mismatches. Coordinates refer to the human precursor only.

Accession | Organism | Leaf | Subfamily | Aligned segment | Matches
---|---|---|---|---|---
Q8N128 | HUMAN | PTN002525651 | PTHR31206:SF5 | GEKIASVLGISTPKYQYAIDEYYRMKKEEE | 30/30
Q8BR63 | MOUSE | PTN000773461 | PTHR31206:SF5 | GEKIASVLGISTPKYQYAIDEYYRMKKEEE | 30/30
A6QLZ5 | BOVIN | PTN001260924 | PTHR31206:SF5 | GEKIASVLGISTPKYQYAIDEYYRMKKEEE | 30/30
A7MBV3 | DANRE | PTN001260936 | PTHR31206:SF5 | GEKMASLLGITTPKYQYAIDEYYRMKKEED | 26/30
A0A8M2BFI5 | DANRE | PTN009115374 | PTHR31206:SF10 | GERMASLFGITSAKYQYAIDEYSRSKREKE | 19/30
A6PVY3 | HUMAN | PTN002525650 | PTHR31206:SF9 | GGRFAVFFGLTQPKYQYVLNEFYRIQNKKS | 11/30
Q9W3S3 | DROME | PTN001260942 | PTHR31206:SF1 | GGGLAHLLGITSSKYASELENYHRAKEHGD | 10/30
A0A9J7MMC6 | BRAFL | PTN009115375 | PTHR31206:SF1 | GEKLAWFFGITSPKYQYAIDEYERMQRQDK | 18/30

Group the 52 leaves from PantherRelease.tree("PTHR31206") by subfamily_of and compute the most recent common ancestor of each group. SF5 contains the SF10 branch within its common-ancestor subtree. The SF1 assignments span the root.

PTHR31206:SF1 | 15 assigned leaves | PTN001260901 | 52 leaves below the common ancestor
PTHR31206:SF5 | 21 assigned leaves | PTN002829638 | 23 leaves below the common ancestor
PTHR31206:SF9 | 14 assigned leaves | PTN008629142 | 14 leaves below the common ancestor
PTHR31206:SF10 | 2 assigned leaves | PTN001260932 | 2 leaves below the common ancestor
