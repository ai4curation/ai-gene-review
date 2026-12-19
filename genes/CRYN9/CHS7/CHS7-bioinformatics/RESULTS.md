# Chs7 tree placement and sequence

The H99 protein J9VMX7 and the A. nidulans ChsB seed Q00757 belong to PTHR22914:SF11. The GOA reference leaf is the JEC21 sequence Q5KGL0 (CNE03240). The PANTHER 19.0 path from root to leaf is:

```text
PTN001115588 > PTN000753047 > PTN009055633 > PTN001115700 > PTN002740707 > PTN001115702 > PTN001115709 > PTN001115710
```

The family root carries chitin synthase activity and chitin biosynthesis. The graft passes through the positive cell septum node PTN001115700. One experimental seed at that node is Q00757, whose protein product Fukuda et al. imaged at forming septa. [PAINT rows](../../../../interpro/panther/PTHR22914/PTHR22914-paint.tsv) · [Fukuda et al.](https://pubmed.ncbi.nlm.nih.gov/19411617/)

In the 931-residue J9VMX7 translation, QRRRW occupies residues 530–534, upstream of the first predicted transmembrane span at residues 573–593. This sequence observation supports identification of a chitin synthase catalytic domain. [H99 UniProt record](../CHS7-uniprot.txt)

The following checks reproduce the reference path and motif coordinates using an indexed PANTHER 19.0 release and the deposited sequence.

```python
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR22914")
leaf = tree.an_of["PTN001115710"]
print(tree.nodes[leaf].long_id)
print(" > ".join(tree.ptn_of[n] for n in tree.path(tree.root, leaf)))
record = Path("genes/CRYN9/CHS7/CHS7-uniprot.txt").read_text()
sequence = "".join(record.split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0].split())
print(len(sequence), sequence.index("QRRRW") + 1)
```
