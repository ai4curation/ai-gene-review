# FMR1NB membrane-spanning segments

The PANTHER 19.0 tree contains 13 SF1 leaves, one per species, below PTN002204560. The entries CSV identifies reviewed human and mouse members.

Use PantherRelease.tree and PantherRelease.alignment for PTHR37360. Map the 248 nongap residues of the Q8N0W7 alignment row to the 255-residue canonical sequence with difflib.SequenceMatcher(None, canonical, ungapped, autojunk=False). All 248 map in identical blocks. Select the mapped columns for Swiss-Prot transmembrane segments 69–89 and 184–204. For each leaf, count A, V, I, L, M, F, W, Y or C among nongap residues in each segment. These are counts of hydrophobic residues within homologous spans. They do not measure topology or compartment.

Species | Accession | Leaf | Hydrophobic / paired (69–89) | Hydrophobic / paired (184–204)
--- | --- | --- | --- | ---
HUMAN | Q8N0W7 | PTN002532890 | 16/18 | 16/21
PANTR | H2QZ73 | PTN002204575 | 16/18 | 16/21
GORGO | G3R748 | PTN002864853 | 16/18 | 16/21
MACMU | A0A1D5R2G6 | PTN002864854 | 16/18 | 15/21
MOUSE | Q80ZA7 | PTN002204572 | 14/18 | 16/21
RAT | A0A0G2K2Z5 | PTN002444408 | 17/18 | 16/21
BOVIN | F1N5M5 | PTN002204566 | 16/18 | 15/21
HORSE | A0A9L0SBC7 | PTN008075508 | 16/18 | 15/21
FELCA | A0A5F5Y6G9 | PTN008445864 | 16/18 | 15/21
CANLF | A0A8I3PJK9 | PTN002204570 | 17/18 | 15/21
MONDO | K7E188 | PTN002204576 | 12/18 | 16/21
ORNAN | K7EHN3 | PTN002204577 | 12/18 | 14/21
CHICK | A0A1L1RKE8 | PTN002864855 | 12/18 | 15/21
