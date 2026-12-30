# Chs2 reference-tree placement

H99 Chs2 (J9VQ06) belongs to PTHR22914:SF44. The TreeGrafter annotation names the JEC21 reference leaf PTN001115697. Its sibling P30599 is the Ustilago maydis Chs2 examined by Weber et al. The H99 Chs3 paralog J9VXM5, the donor of the two ISS rows, belongs to SF16. [Family membership](../../../../interpro/panther/PTHR22914/PTHR22914-entries.csv) · [Weber et al.](https://doi.org/10.1105/tpc.105.037341)

PANTHER 19.0 gives these two paths from the family root to the reference leaves.

```text
PTN001115588 > PTN000753047 > PTN009055633 > PTN009055634 > PTN001115696 > PTN001115697
CRYNJ|EnsemblGenome=CNG02520|UniProtKB=Q5KDW9
PTN001115588 > PTN000753047 > PTN009055633 > PTN009055634 > PTN001115696 > PTN002340795
USTMA|EnsemblGenome=UMAG_04290|UniProtKB=P30599
```

The root has positive ancestral annotations for chitin synthase activity and chitin biosynthesis. The septum assertions at PTN001115636 and PTN001115700 occur on other branches. The independent basis for inferring septal localization is the microscopy of the SF44 member. [PAINT snapshot](../../../../interpro/panther/PTHR22914/PTHR22914-paint.tsv)

The following reproduces the paths using the indexed PANTHER 19.0 release, whose source archive is dated March 25, 2026. [TreeGrafter release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

```python
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR22914")
for leaf in ("PTN001115697", "PTN002340795"):
    node = tree.an_of[leaf]
    print(" > ".join(tree.ptn_of[n] for n in tree.path(tree.root, node)))
    print(tree.nodes[node].long_id)
```

In the 942-residue H99 J9VQ06 sequence, positions 581–585 read QRRRW. The first predicted transmembrane segment begins at residue 590. Conservation of this chitin synthase motif supports the catalytic assignment by homology. Turnover by H99 Chs2 remains unmeasured in the cited studies. [J9VQ06 sequence and topology](../CHS2-uniprot.txt)
