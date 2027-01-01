# Tick eIF6 release factor assignments

Run from the repository root with the PANTHER 19 release available to the project.

```sh
uv run python modules/ixodes_eif6_release-source-analysis/check_participants.py |
  diff -u modules/ixodes_eif6_release-source-analysis/participants.tsv -
```

The table records the UniProt and QuickGO results retrieved on 2027-01-01. The script queries taxon 6945 for all UniProt entries in the three PANTHER families. For Sbds and eIF6 it compares the sequence of each family's single tick reference leaf with the corresponding N-terminal segment of the current tick entry. The 163-residue eIF6 reference provides no comparison for the last 82 residues of the current sequence.

For the three PTHR42908 GTPases the script reads the PANTHER WITH/FROM node from each tick entry's exact GO:0003924 row in QuickGO. This recovers the placement, including the internal node assigned to LOC8051506. The experimental evidence for eIF6 release comes from the two papers in the module. The tree comparison reports the common ancestor with the experimental comparator and whether the tick placement descends from PTN000562912. The `duplications_toward_comparator` column lists duplication nodes from the common ancestor (inclusive) to the comparator leaf. A dash means that this path contains no duplication. Duplications confined to the tick branch fall outside that list. The human EFL1 evidence file cited in the module retains the ancestral PAINT row for cytosolic ribosome assembly. A repeat with newer service data may reveal a changed placement or protein record.
