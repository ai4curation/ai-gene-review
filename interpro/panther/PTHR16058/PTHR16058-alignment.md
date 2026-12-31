# DZANK1 sequence comparison

PANTHER 19.0 tree and multiple alignment, family PTHR16058. All 26 leaves descend from PTN002699411 and are assigned to SF4. The 18 leaves below the bony-vertebrate node PTN002699412 carry the branch label yes. The other eight leaves include the tunicate Ciona and the choanoflagellate Monosiga.

To reproduce, open PantherRelease.tree and PantherRelease.alignment for PTHR16058. Read the canonical Q9NVP4 sequence from the UniProt flat file. Take residues 428–440 inclusive and locate this unique peptide in the ungapped human alignment row. Print the corresponding 13 columns for each leaf in tree.leaves_below(tree.root), including gaps in the compared row. The central TQT at human positions 433–435 is the light-chain contact motif discussed in PMID:42721274. In the final column count identical residues and total paired nongap columns across the entire human and comparison rows. The denominator excludes columns with a gap in either sequence.

Species | Accession | Subfamily | Leaf | Below PTN002699412 | Human 428–440 columns | Identity / paired residues
--- | --- | --- | --- | --- | --- | ---
HUMAN | Q9NVP4 | PTHR16058:SF4 | PTN002496942 | yes | KRDIGTQTVGLFY | 745/745
PANTR | A0A2I3SGM9 | PTHR16058:SF4 | PTN000412039 | yes | KRDIGTQTVGLFY | 737/745
GORGO | G3SJA9 | PTHR16058:SF4 | PTN002699414 | yes | KRDIGTQTVGLFY | 737/745
MACMU | F6XL27 | PTHR16058:SF4 | PTN000412040 | yes | KRDIGTQTVGLFY | 716/745
MOUSE | Q8C008 | PTHR16058:SF4 | PTN000412041 | yes | KKDTGTQTSGLFY | 580/744
RAT | D4A039 | PTHR16058:SF4 | PTN001441010 | yes | KKDMGTQTSGLFY | 568/724
BOVIN | A0A3S5ZPC2 | PTHR16058:SF4 | PTN007656548 | yes | KRDVGTQTTGLFY | 535/688
PIG | F1SBH5 | PTHR16058:SF4 | PTN001441015 | yes | KKDTGTQTTGLFY | 533/661
HORSE | A0A3Q2KNK1 | PTHR16058:SF4 | PTN001441016 | yes | KKDVGTQTTGLFY | 605/728
FELCA | M3X3N1 | PTHR16058:SF4 | PTN001815931 | yes | RKDVGTQTTGLFY | 607/724
CANLF | A0A8I3NPA2 | PTHR16058:SF4 | PTN000412044 | yes | WKNVSTQTTGLFY | 575/713
MONDO | A0A5F8GSA7 | PTHR16058:SF4 | PTN000652113 | yes | KKDKGTQTIGLFY | 414/737
ORNAN | F6XG53 | PTHR16058:SF4 | PTN000412045 | yes | RKDKSTQTIGLFY | 386/609
CHICK | A0A8V0Z6X4 | PTHR16058:SF4 | PTN001192819 | yes | TEDKGTQTVGLFY | 393/726
XENLA | A0A1L8G732 | PTHR16058:SF4 | PTN009029230 | yes | KEDKGTQTVGLFY | 420/742
XENTR | F6SDX8 | PTHR16058:SF4 | PTN008562809 | yes | REDKGTQTVGLFY | 428/740
DANRE | Q1LXR6 | PTHR16058:SF4 | PTN000412048 | yes | CADAQTQTVGLFF | 361/711
LEPOC | W5NFB6 | PTHR16058:SF4 | PTN002699419 | yes | RVDRQTQTVGLFY | 375/736
CIOIN | H2XQV8 | PTHR16058:SF4 | PTN001042726 | no | VREVQTQTVGLFY | 257/715
BRAFL | A0A9J7N4D5 | PTHR16058:SF4 | PTN009029231 | no | SSTVATQTVGLFY | 330/725
STRPU | A0A7M7PT78 | PTHR16058:SF4 | PTN008562810 | no | KVSVSTMTAGIFY | 296/725
CAEBR | B6IF33 | PTHR16058:SF4 | PTN002313001 | no | KVTSILVKRSATA | 68/467
HELRO | T1FYX4 | PTHR16058:SF4 | PTN002699424 | no | TTEAATQTVGLFY | 196/516
NEMVE | A7SN94 | PTHR16058:SF4 | PTN001042733 | no | KEDKATSTVGLFY | 209/477
TRIAD | B3S0V3 | PTHR16058:SF4 | PTN001042736 | no | TRSIHTQTQGLFY | 215/510
MONBE | A9V4B7 | PTHR16058:SF4 | PTN002382279 | no | ALAGSTASSSFVF | 109/708
