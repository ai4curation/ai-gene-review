# PTHR13554 reference-tree records

Source: PANTHER 19.0 reference tree, retrieved with the repository PantherRelease reader. Tree_MSF/PTHR13554.tree and the node and subfamily assignments are from https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz. Counts are terminal leaves and distinct organism codes below each node.

PTHR13554:SF10 | 84 reference leaves | 72 species

Root: PTN000339132 | Eukaryota

To reproduce the tree counts with the repository PANTHER release database:

```python
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

tree = PantherRelease(DEFAULT_DB).tree("PTHR13554")
for node in [tree.root, *tree.nodes[tree.root].children]:
    leaves = tree.leaves_below(node)
    print(tree.ptn_of[node], tree.nodes[node].taxon, len(leaves),
          len({tree.leaf(leaf).organism for leaf in leaves}),
          sorted({tree.subfamily_of[leaf] for leaf in leaves}))
```

PTN000339133 | Unikonts | 37 leaves

PTN008347959 | SAR/HA_supergroup | 47 leaves

PTN002491791 | HUMAN|HGNC=9563|UniProtKB=Q16401 | PTHR13554:SF10

PTN000339148 | MOUSE|MGI=MGI=1914248|UniProtKB=Q8BJY1 | PTHR13554:SF10

PTN000339163 | DROME|FlyBase=FBgn0030457|UniProtKB=Q9VYG1 | PTHR13554:SF10

PTN001005301 | SCHPO|PomBase=SPCC18.17c|UniProtKB=O74867 | PTHR13554:SF10

PTN001005309 | ARATH|TAIR=locus=2083666|UniProtKB=F4IXH9 | PTHR13554:SF10

The tree has no Saccharomyces cerevisiae HSM3/P38348 leaf. Budding yeast is a functional comparator in the publications.

PAINT 19.0 (2026-08-28), repository fetch-panther-paint PTHR13554: 164 node(s), no node-level annotations.
