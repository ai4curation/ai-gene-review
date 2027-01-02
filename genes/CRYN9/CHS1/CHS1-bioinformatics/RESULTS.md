# H99 Chs1 sequence and PANTHER placement

The H99 Chs1 record (O13356, CNAG_03099) encodes 1,236 residues. The QRRRW motif spans residues 793–797 and precedes the predicted membrane helix at 824–844. The six predicted membrane spans and the conserved catalytic motif support the assignment of a membrane chitin polymerase. Coordinates refer to the H99 translation AFR96323.1. UniProt flags the older AAB71697.1 gene model. [H99 sequence and features](../CHS1-uniprot.txt)

PANTHER places H99 Chs1 and *Ustilago maydis* Chs7 (Q4P333) in SF41. H99 Chs3 (J9VXM5), the supporting entity on the ISS rows, is in SF16. The reference leaf in the H99 TreeGrafter rows is Q5KDB2 (CNG04660) from JEC21. In PANTHER 19.0 its path is:

```text
PTN001115588 > PTN000530897 > PTN008584451 > PTN000530933 > PTN007717766 > PTN001115673 > PTN001115674
```

The JEC21 leaf and the U. maydis Q4P333 leaf (PTN002340816) share parent PTN001115673. The family root carries the chitin synthase activity and biosynthesis annotations. Neither positive septum node (PTN001115636 or PTN001115700) is on the JEC21 path. The deposited tree and annotation snapshot need not reproduce the historical propagation, so septal localization is assessed using the imaging of the SF41 homolog. [Family membership](../../../../interpro/panther/PTHR22914/PTHR22914-entries.csv) · [PAINT annotations](../../../../interpro/panther/PTHR22914/PTHR22914-paint.tsv) · [Weber et al.](https://pubmed.ncbi.nlm.nih.gov/16314447/)

The path and closest group of reference leaves can be checked in an indexed PANTHER 19.0 release.

```python
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR22914")
leaf = tree.an_of["PTN001115674"]
path = tree.path(tree.root, leaf)
print(" > ".join(tree.ptn_of[node] for node in path))
for sibling in tree.nodes[path[-2]].children:
    print(tree.ptn_of[sibling], tree.nodes[sibling].long_id)
```
