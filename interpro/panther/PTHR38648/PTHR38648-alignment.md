# PTHR38648 family alignment

All nine release-tree leaves retain the four aligned residues of the human FFDY motif and a hydrophobic C-terminal segment.

PANTHER release 19.0, PTHR38648. Select the unique FFDY in ungapped Q96LL3 and the UniProt transmembrane interval 100–120 (one-based, inclusive). Map both intervals back to columns of the PANTHER alignment, then read those columns in each leaf without dropping gaps. The last column records aligned sequence, not an experimental topology measurement.

To reproduce the table from the repository root, run `uv run python interpro/panther/PTHR38648/alignment_windows.py` using the local PANTHER 19.0 release database.

```text
Species | UniProt | PANTHER leaf | FFDY window | Residues aligned to Q96LL3 100–120
HUMAN | Q96LL3 | PTN002533127 | FFDY | PGLFHHILVGLLVVAFFFLLF
PANTR | H2QAW4 | PTN002214468 | FFDY | PGLFHHILVGFLVVAFFFLLF
GORGO | G3R8L6 | PTN002866907 | FFDY | -GLFHHILVGFLVVAFFFLLF
MACMU | F6V8A2 | PTN009162903 | FFDY | PGLFHHILVGFLVVA-FFLLF
MOUSE | E9Q9R3 | PTN002214464 | FFDY | PGLFQNILVGTLVVAFFFLLF
BOVIN | A0A3Q1LU02 | PTN008081419 | FFDY | SRLFHHILVGALLVAFFFLLF
PIG | A0A287BB24 | PTN009162904 | FFDY | SSFFHHILVGALVAAFFFLLF
FELCA | A0A337S499 | PTN008081421 | FFDY | SEFFYHILVGALVVAFLFLLF
CANLF | A0A8I3RPZ6 | PTN009162905 | FFDY | SEFFHHILVGALVVAFLFLLY
```
