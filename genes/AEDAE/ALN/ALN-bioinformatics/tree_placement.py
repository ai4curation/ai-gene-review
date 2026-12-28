"""Report the ancestry of the TreeGrafter reference leaf in the PANTHER 19.0 tree."""
import sys
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(sys.argv[1]))
tree = release.tree("PTHR43668")
leaf = tree.an_of["PTN000182381"]
print("PTHR43668 PTN000182381", tree.nodes[leaf].long_id)
print("Root to leaf:", " > ".join(tree.ptn_of[n] for n in tree.lineage(leaf)))
for ancestor in ("PTN000909483", "PTN002462789", "PTN000182407"):
    print(ancestor, "on reference lineage:", tree.is_ancestor(tree.an_of[ancestor], leaf))
