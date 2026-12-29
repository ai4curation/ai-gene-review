# SFTA2 reference tree and PAINT coverage

Run `uv run python interpro/panther/PTHR38500/PTHR38500-bioinformatics/tree_evidence.py` from the repository root with the PANTHER 19.0 release database and the 2026-08-28 PAINT node GAF. The join uses persistent node identifiers.

```text
PANTHER 19.0 PTHR38500
Tree nodes: 17
Leaves: 9
Species: 9
PAINT node annotations: 0
Node | Species | Accession
PTN002213539 | internal | -
PTN002213545 | internal | -
PTN002213549 | internal | -
PTN002866661 | internal | -
PTN002213550 | internal | -
PTN005121453 | internal | -
PTN002213541 | internal | -
PTN008446645 | internal | -
PTN002533104 | HUMAN | Q6UW10
PTN002213552 | PANTR | H2R343
PTN002866662 | GORGO | G3RF83
PTN008446644 | MACMU | G7MRG8
PTN002866664 | MOUSE | E9PXB6
PTN002213542 | BOVIN | A0JNN2
PTN005121454 | PIG | A0A4X1VKA9
PTN005121455 | FELCA | A0A2I2UDP7
PTN008446646 | CANLF | A0A8I3NAR4
```

The InterPro entry counts matches across its member proteomes. The PANTHER tree counts only sampled reference genomes. The PAINT fetcher omits the family slice for a zero-row result, and the phylo-family recipe consequently emits no tree-nodes file.
