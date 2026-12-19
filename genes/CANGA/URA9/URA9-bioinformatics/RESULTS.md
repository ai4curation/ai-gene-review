# TreeGrafter placement for URA9

The two PAINT assertions used here are on different ancestors of the *Eremothecium gossypii* reference leaf adjacent to the graft. In PTHR48109, PTN000234184 carries GO:0009220 and PTN000234186 carries GO:0005743. The release tree gives this path, from ancestor to leaf. [PTHR48109 ancestral assertions](../../../../interpro/panther/PTHR48109/PTHR48109-paint.tsv)

```text
PTN000234184 > PTN000941203 > PTN008486129 > PTN000234186 > PTN000234187 > PTN000941226 > PTN000941227 > PTN000234231 > PTN000234232 > PTN000941228 > PTN000941229 > PTN000234233
EREGS|EnsemblGenome=AGOS_ACL035C|UniProtKB=Q75CE1
```

The recipient Q6SZS5 has its own SF4 assignment in the family membership table. [Q6SZS5 family record](../../../../interpro/panther/PTHR48109/PTHR48109-entries.csv)

## Reproduce the path

Run this from the repository root against the indexed PANTHER 19.0 release. The source archive used for this lookup has a last-modified date of 25 March 2026. [PANTHER 19.0 TreeGrafter release](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR48109")
graft_leaf = tree.an_of["PTN000234233"]
path = tree.path(tree.an_of["PTN000234184"], graft_leaf)
print(" > ".join(tree.ptn_of[node] for node in path))
print(tree.nodes[graft_leaf].long_id)
```
