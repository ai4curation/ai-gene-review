# H99 Chs3 sequence and reference tree

The 1,421-residue H99 Chs3 protein contains the QRRRW motif at residues 1029–1033. Both H99 J9VXM5 and the yeast ISS donor P29465 belong to PTHR22914:SF16. The JEC21 reference leaf CNH02270 (Q5KCU4) follows this path in PANTHER 19.0.

```text
PTN001115588 > PTN000530897 > PTN008584451 > PTN000530933 > PTN001115657 > PTN001115658 > PTN001115676 > PTN001115677
```

The root carries the chitin synthase activity and chitin biosynthesis assertions. On the PANTHER 19.0 path above, PTN001115657 carries a fungal plasma membrane IBD (GO:0005886, 2026-06-01). This supports refining the cell periphery assignment. The two positive septum IBDs (GO:0030428) lie off the path at PTN001115636 (2026-02-18) and PTN001115700 (2026-06-01). PTN001115700 also carries a plasma membrane IBD dated 2026-06-01. [Family assignments](../../../../interpro/panther/PTHR22914/PTHR22914-entries.csv) · [PAINT node annotations](../../../../interpro/panther/PTHR22914/PTHR22914-paint.tsv)

All four IBDs predate the H99 TreeGrafter annotations of 2026-07-27. For PTN001115677, TreeGrafter reports cell septum and cell periphery. Its rows omit plasma membrane. The ancestry of this leaf in the release used by that TreeGrafter run cannot be recovered from the deposited records. The 19.0 reconstruction therefore leaves both the source of the septum assignment and the omission of plasma membrane unexplained. [H99 GOA rows](../CHS3-goa.tsv)

Run from the repository root with the indexed release.

```sh
uv run python genes/CRYN9/CHS3/CHS3-bioinformatics/check_placement.py /path/to/PANTHER19.0.sqlite
```
