# PTHR16254 in PANTHER 19.0

The PANTHER 19.0 tree for PTHR16254 has 162 terminal leaves, 68 species codes and 7 subfamily assignments under PTN000417333.

The tree and organism codes come from `Tree_MSF/PTHR16254.tree`. Persistent node identifiers and the subfamily assigned to each leaf come from `PAINT_Annotations/PAINT_Annotatations_TOTAL.txt` in the same archive. The local release manifest records the archive's last modification as Wed, 25 Mar 2026 23:22:01 GMT. [TreeGrafter release archive](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

PTHR16254:SF14 has 86 assigned leaves in 65 species. Their common ancestor PTN000417333 contains 162 leaves.

PTHR16254:SF18 has 3 assigned leaves in 2 species. Their common ancestor PTN008564345 contains 3 leaves.

PTHR16254:SF19 has 4 assigned leaves in 3 species. Their common ancestor PTN004493135 contains 4 leaves.

PTHR16254:SF20 has 42 assigned leaves in 32 species. Their common ancestor PTN004493045 contains 42 leaves.

PTHR16254:SF27 has 3 assigned leaves in 3 species. Their common ancestor PTN008564335 contains 3 leaves.

PTHR16254:SF29 has 15 assigned leaves in 11 species. Their common ancestor PTN008564347 contains 15 leaves.

PTHR16254:SF30 has 9 assigned leaves in 3 species. Their common ancestor PTN009030887 contains 9 leaves.

## Representative leaves

```text
PTN002497315 | PTHR16254:SF14 | HUMAN|HGNC=20329|UniProtKB=Q6UWJ1
PTN000417349 | PTHR16254:SF14 | MOUSE|MGI=MGI=2444946|UniProtKB=Q8BH01
PTN001443199 | PTHR16254:SF14 | ARATH|TAIR=locus=2050382|UniProtKB=Q9ZUN3
PTN000417376 | PTHR16254:SF20 | ARATH|TAIR=locus=2165326|UniProtKB=Q8VYR9
PTN001443198 | PTHR16254:SF29 | ARATH|TAIR=locus=2181910|UniProtKB=B5X0N6
```

## Reproducing the counts

Run the following from the repository root after `just fetch-panther-release` for release 19.0. The last two columns identify the smallest subtree containing all assigned leaves and count every leaf in that subtree.

```python
from collections import defaultdict
from functools import reduce
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

release = PantherRelease(DEFAULT_DB)
assert release.manifest()["release"] == "19.0"
tree = release.tree("PTHR16254")
leaves = tree.leaves_below(tree.root)
groups = defaultdict(list)
for leaf in leaves:
    groups[tree.subfamily_of[leaf]].append(leaf)
print(len(leaves), len({tree.leaf(leaf).organism for leaf in leaves}), len(groups))
for subfamily, members in sorted(groups.items()):
    ancestor = reduce(tree.mrca, members)
    species = {tree.leaf(leaf).organism for leaf in members}
    print(subfamily, len(members), len(species), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)))
```
