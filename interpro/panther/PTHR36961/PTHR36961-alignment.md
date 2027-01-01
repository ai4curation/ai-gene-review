# Vertebrate DLEU7 sequences

PANTHER 19.0 contains 16 leaves below PTN002863959, all assigned to SF1. The InterPro entries CSV lists only the two reviewed Swiss-Prot members.

To reproduce the identity counts, load the tree and alignment for PTHR36961 with PantherRelease. Use Q6UYE1 as the alignment anchor and the canonical sequence from DLEU7-uniprot.txt for numbering. Map the 208 nongap residues of the human alignment row to the 221-residue sequence with Python difflib.SequenceMatcher(None, canonical, ungapped_anchor, autojunk=False). All 208 residues map in identical blocks. For each tree leaf, count identical residues and all paired nongap residues in the mapped columns for canonical positions 1–153 and 154–221. The second range is replaced in isoform 2. The counts describe sequence conservation and do not map a receptor-binding site.

Species | Accession | Leaf | Subfamily | Identity / paired residues 1–153 | Identity / paired residues 154–221
--- | --- | --- | --- | --- | ---
HUMAN | Q6UYE1 | PTN002532786 | PTHR36961:SF1 | 140/140 | 68/68
PANTR | A0A2I3TIS9 | PTN002200271 | PTHR36961:SF1 | 140/140 | 68/68
GORGO | A0A2I2YFF6 | PTN002863961 | PTHR36961:SF1 | 138/140 | 68/68
MACMU | F7DXD8 | PTN002200272 | PTHR36961:SF1 | 132/140 | 66/68
MOUSE | Q8CHZ8 | PTN002200267 | PTHR36961:SF1 | 113/134 | 65/68
RAT | D3ZVY5 | PTN002200266 | PTHR36961:SF1 | 114/134 | 9/61
BOVIN | A0A3Q1LTN4 | PTN008072120 | PTHR36961:SF1 | 68/128 | 60/68
PIG | F1RK27 | PTN002200262 | PTHR36961:SF1 | 110/140 | 60/67
HORSE | A0A9L0SZH2 | PTN002200263 | PTHR36961:SF1 | 117/138 | 66/68
MONDO | A0A5F8GIH3 | PTN002200273 | PTHR36961:SF1 | 64/121 | 49/67
CHICK | A0A8V0X7D9 | PTN009160692 | PTHR36961:SF1 | 36/71 | 43/67
XENLA | A3KND9 | PTN009160695 | PTHR36961:SF1 | 40/135 | 31/67
XENLA | A0A1L8HAH5 | PTN009160696 | PTHR36961:SF1 | 37/136 | 32/68
XENTR | Q66KA0 | PTN008671612 | PTHR36961:SF1 | 40/139 | 33/67
DANRE | E9QBK2 | PTN002200256 | PTHR36961:SF1 | 25/99 | 22/68
LEPOC | W5MSG5 | PTN002863963 | PTHR36961:SF1 | 39/117 | 27/68
