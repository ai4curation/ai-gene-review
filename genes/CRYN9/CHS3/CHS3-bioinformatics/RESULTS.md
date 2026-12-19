# H99 Chs3 sequence and reference tree

The 1,421-residue H99 Chs3 protein contains the QRRRW motif at residues 1029–1033. Both H99 J9VXM5 and the yeast ISS donor P29465 belong to PTHR22914:SF16. The JEC21 reference leaf CNH02270 (Q5KCU4) follows this path in PANTHER 19.0.

```text
PTN001115588 > PTN000530897 > PTN008584451 > PTN000530933 > PTN001115657 > PTN001115658 > PTN001115676 > PTN001115677
```

The root carries the chitin synthase activity and chitin biosynthesis assertions. Both positive septum nodes, PTN001115636 and PTN001115700, lie outside this path. The current snapshot therefore accounts for the biosynthesis assertion but does not recover the origin of the septum assertion on the H99 TreeGrafter row. [Family assignments](../../../../interpro/panther/PTHR22914/PTHR22914-entries.csv) · [PAINT node annotations](../../../../interpro/panther/PTHR22914/PTHR22914-paint.tsv)

Run from the repository root with the indexed release.

```sh
uv run python genes/CRYN9/CHS3/CHS3-bioinformatics/check_placement.py /path/to/PANTHER19.0.sqlite
```
