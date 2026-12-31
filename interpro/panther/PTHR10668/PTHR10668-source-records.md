# PANTHER 19 reference tree for PTHR10668

Counts below the root in Tree_MSF/PTHR10668.tree from the [PANTHER 19 TreeGrafter release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz). The broader InterPro inventory and the reference tree sample different sets of proteins.

PTN002472813 | LUCA | 99 reference leaves | 73 organism codes

PTHR10668:SF103 = 85 | PTHR10668:SF104 = 9 | PTHR10668:SF105 = 5

PTN002472820 | HUMAN|HGNC=23517|UniProtKB=Q8N2H3 | PTHR10668:SF103

PTN000072229 | MOUSE|MGI=MGI=1921830|UniProtKB=Q3U4I7 | PTHR10668:SF103

The release 19 reference tree has no W8X092 or W8X9R6 leaf. Their SF103 assignments are present in the InterPro member inventory.

```python
from collections import Counter
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

tree = PantherRelease(DEFAULT_DB).tree("PTHR10668")
leaves = tree.leaves_below(tree.root)
print(tree.ptn_of[tree.root], len(leaves), len({tree.leaf(n).organism for n in leaves}))
print(Counter(tree.subfamily_of[n] for n in leaves))
for n in leaves:
    if any(acc in tree.nodes[n].long_id for acc in ("Q8N2H3", "Q3U4I7", "W8X092", "W8X9R6")):
        print(tree.ptn_of[n], tree.nodes[n].long_id, tree.subfamily_of[n])
```

The repository PAINT 19.0 (2026-08-28) fetch resolved 193 candidate nodes and returned no node-level annotations for this family.
