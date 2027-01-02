# Position corresponding to yeast Rsa4 E114

Yeast Rsa4 E114 aligns to E87 in the tick LOC8023533 product and E85 in human NLE1. All optimal alignments agreed at this position with both gap-opening penalties. This preserves the acidic side chain implicated in binding yeast Rea1. Binding by the tick protein remains a prediction.

## Inputs and method

The first two lines of `proteins.tsv` record the UniProtKB release and exact query. The table contains the inspected sequences, species, accessions and sequence versions. The tick query includes PTHR19848 and IPR012972 so it also retrieves the two WDR12-family records. Only LOC8023533 shares the NLE1-family assignment of the yeast and human comparators.

From this directory, run the following with Biopython 1.85 (available in the repository environment).

```sh
python map_residue.py proteins.tsv P25382 114 A0ACM8EDL5 Q9NVX2 > mapped_sites.tsv
python map_residue.py proteins.tsv Q9NVX2 85 A0ACM8EDL5 P25382
python map_residue.py proteins.tsv B7PY76 1 B7PY76
```

The script aligns complete protein sequences using the BLOSUM62 substitution matrix, a gap-extension penalty of 1 and gap-opening penalties of 10 and 12. It reports every distinct query position aligned to the selected reference residue across all optimal alignments. Coordinates are one-based. The second command recovered tick E87 and yeast E114 from human E85. The third mapped the first residue of a different protein, tick WDR12, to itself under both penalties.
