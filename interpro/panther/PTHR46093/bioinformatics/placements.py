"""Look up the two PAINT gains and candidate descendant gains in the pinned release."""
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree("PTHR23244")
print("PAINT gain", "candidate gain", "release family", "candidate event", "taxon", "gain leaves",
      "candidate leaves", "candidate UniProt accessions", sep="\t")
for origin, candidate in [("PTN004621304", "PTN004621182"), ("PTN007744381", "PTN002577119")]:
    parent = tree.an_of[origin]
    child = tree.an_of[candidate]
    subtree = set(tree.leaves_below(child))
    leaves = set(tree.leaves_below(parent))
    if not subtree < leaves:
        raise ValueError(f"{candidate} does not delimit a smaller clade below {origin}")
    accessions = sorted(tree.nodes[n].long_id.split("|")[-1] for n in subtree)
    node = tree.nodes[child]
    print(origin, candidate, tree.family, node.event, node.taxon or "unassigned",
          len(leaves), len(subtree), "|".join(accessions), sep="\t")
