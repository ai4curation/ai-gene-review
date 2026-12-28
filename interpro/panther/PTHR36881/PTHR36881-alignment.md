# PTHR36881 N-terminal alignment

PANTHER release 19.0. Call PantherRelease.tree("PTHR36881") and PantherRelease.alignment("PTHR36881") from ai_gene_review.etl.panther_release. Locate the HUMAN Q6E0U4 leaf with tree.leaf(node).accession and take the first 21 nongap columns of its aligned sequence. These equal residues 1–21 of the canonical UniProt precursor. For each leaf below the root, print those same columns and count exact matches to the human sequence, including gaps as mismatches. The alignment represents one sequence per leaf and does not sample the alternative promoters and splice isoforms of each gene.

Species | Accession | Leaf | Aligned signal-peptide window | Identical residues of 21
--- | --- | --- | --- | ---:
BOVIN | A2VE23 | PTN002199122 | MKLKGSLACLLLFLLLGSGEA | 16
CANLF | A0A8I3MPD4 | PTN009160549 | LERQGSLGCGLRGKESGGGRA | 8
FELCA | A0A5F5XZ81 | PTN008445427 | MRLQGSLACLLLALCLGSGGA | 17
GORGO | A0A2I2YYG3 | PTN002863802 | MKFQGSLACLLLALCLGSGEA | 20
HORSE | A0A9L0RIZ9 | PTN009160548 | --------------------- | 0
HUMAN | Q6E0U4 | PTN002532765 | MKFQGPLACLLLALCLGSGEA | 21
MOUSE | Q6P253 | PTN002199133 | MKLQGSLACLLLALCLGGGAA | 17
PANTR | A0A2I3SWA9 | PTN005106888 | MKFQGSLACLLLALCLGSGEA | 20
PIG | A0A5G2R113 | PTN008445426 | MKLQRSLACLLLALCLGGGEA | 17
RAT | B2RYK9 | PTN002443550 | MKPQGSLACLLLALCLGSGVA | 18
