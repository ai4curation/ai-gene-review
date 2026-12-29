# Tree membership in PANTHER 19.0

The retained release database was queried with the repository PantherRelease reader. locate_node gives the family and alignment node, tree(family).leaves_below gives the descendant count, and find_leaf resolves each UniProt accession. These are the results for the two nodes in the PAINT slice and the representative proteins.

```text
PTN004565518  PTHR24034  AN812  Mesangiosperma  67 leaves
PTN008602288  PTHR24034  AN802  Viridiplantae  158 leaves
PTHR22702  PTN001099736  62 leaves  46 species
Q9BSG0  PTHR22702  PTN002503426  PTHR22702:SF3
Q9D9N8  PTHR22702  PTN000506061  PTHR22702:SF1
P93026  PTHR24034  PTN000510609  PTHR24034:SF166
O22925  PTHR24034  PTN000510608  PTHR24034:SF199
Q9FYH7  PTHR24034  PTN001102459  PTHR24034:SF181
```

## GO:0017119

[QuickGO term definition](https://www.ebi.ac.uk/QuickGO/term/GO:0017119), checked 2026-12-27.

A multisubunit tethering complex of the CATCHR family (complexes associated with tethering containing helical rods) that has a role in tethering vesicles to the Golgi prior to fusion. Composed of 8 subunits COG1-8.

## Family assignment

The PAINT slice assigns both PTNs to PTHR22702. The local entries table assigns Q9BSG0 to SF1 alongside plant VSR1–4 and pea BP80. PANTHER release 19 assigns human Q9BSG0 to SF3, and locates the two PTNs in PTHR24034. The plant vacuolar sorting receptor cycle module records both classifications. The identifiers above describe the release-tree lookup.
