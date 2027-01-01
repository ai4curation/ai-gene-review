# Identifying the tick factors

On 2027-01-01 UniProt returned one *Ixodes scapularis* product for each of the families PTHR10804, PTHR44029 and PTHR13182. Reproduce the table from the repository root with PANTHER release 19 installed.

```sh
uv run python modules/ixodes_pa2g4_release-source-analysis/compare.py |
  diff -u modules/ixodes_pa2g4_release-source-analysis/comparisons.tsv -
```

The UniProt search supplies the tick accessions, record names, InterPro signatures and sequences. For each tick sequence, the script aligns the entire sequence against the indicated PANTHER 19 reference sequence using BLOSUM62 and affine gap costs of 10 for opening and 0.5 for extension. The table gives the number of identical pairs, total residue pairs and both sequence lengths. This keeps the shorter tick DNAJC21 product and the longer yeast Arx1 visible in the comparison.

QuickGO WITH/FROM records provide the stable tree placements where available. No such node was returned for LOC8041990, so its assignment relies on the PA2G4 signatures and alignment to human PA2G4. The placement for LOC8041807 is an internal chordate node and cannot locate the tick within the species tree. LOC8042917 maps to an older tick reference leaf. Its comparison with both yeast Rei1 and Reh1 recovers the same speciation node followed by a yeast-lineage duplication. The functional comparator is Rei1, the protein assayed together with Jjj1.
