# PTHR36469 alignment and reviewed members

The 16 bony-vertebrate leaves belong to SF1. Both teleosts and the frog retain aligned hydrophobic sequence in each human transmembrane window.

The human row in the PANTHER 19.0 family MSA is a trimmed sequence. Its 93 non-gap residues match canonical Q96GE9 positions 19–92, 97–114 and 116. Select tree.leaves_below(tree.root) and PantherRelease.alignment("PTHR36469"). For each row, project the UniProt transmembrane intervals 52–69 and 82–104 through that coordinate map. A dot denotes a position missing from the human alignment row. A dash is a gap in the compared sequence. These windows assess conservation and coverage, not measured topology.

The bovine row ends within the second window. The macaque row is divergent in its distal segment. The alignment alone cannot distinguish an incomplete gene model or isoform from evolutionary divergence.

```text
Species | UniProt accession | Human 52–69 | Human 82–104
HUMAN | Q96GE9 | VLSGLGLMGAGGYVYWVA | WTITQMVIGLS....IATWGIVV
PANTR | K6Z811 | VLSGLGLMGAGGYVYWVA | WTITQMVIGLS....IATWGIVV
GORGO | G3RSW3 | VLSGLGLMGAGGYVYWVA | WTITQMVIGLS....IATWGIVV
MACMU | A0A5F8A1K3 | VLSGLGLMGAGGYVYWEA | WTITKMVIGIS....EHCWRWSG
MOUSE | Q9CQ00 | VLSGSTLFGAGTYVYLVA | GTVLQMVIGIS....IACWGVVV
RAT | D4AEL3 | VLSGSTLLGAGTYVYFVA | GTVVQMVTGIS....IACWGVIV
BOVIN | Q3SYS5 | VLSGSGLIGAGGYVYWMA | GTIAQMIFGIS....--------
PIG | F1SMP1 | VLSGSGLIGAGGYVYWVA | GTIAQMVFGIN....IACWGVII
HORSE | A0A9L0S0Z9 | VLSGSGLIGAGGYVYWVA | GTITQMVIGIS....IACWGVII
FELCA | A0A2I2UX00 | VLSGSGLIGAGGYVYWVA | GTITQMVIGIS....IACWGVII
CANLF | A0A8I3PXD2 | VLSGSGLVGAGGYVYWVA | GTITQMVIGIS....IACWGVII
MONDO | F7B9Z4 | LLSGVGLLGAGGYVYWMA | GTIFQMVVGIS....IACWGMVI
ORNAN | A0A6I8PGH7 | LICGTGLLGVGGYVYLMA | GHIAQMVFGIE....LVTQAVPL
XENLA | A0A1L8GJY3 | ILGGTGLIGSGAYVYSIA | GTVAQISFAMA....LLAWGVTI
ORYLA | A0A3B3HHX1 | IISGGGLCLSGAYVFNAA | GTVAQITFALC....LASWGIVI
DANRE | A0A8M9Q9A8 | LLSGGGLIAAGIYVFAQV | SAVLQMMFATG....LSAWGIVL
```

Reviewed membership. The InterPro reviewed-protein endpoint returned no rows for PTHR36469. The entries CSV is derived from the reviewed UniProtKB query for this PANTHER cross-reference, with the SF1 names taken from the member records. The query returned Q96GE9 (human) and Q9CQ00 (mouse). [UniProtKB member query](https://rest.uniprot.org/uniprotkb/search?query=reviewed%3Atrue%20AND%20xref%3Apanther-PTHR36469)
