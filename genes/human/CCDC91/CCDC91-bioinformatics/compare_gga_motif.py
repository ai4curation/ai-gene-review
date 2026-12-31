"""Compare the human GGA-binding peptide across the PANTHER 19.0 alignment."""
from ai_gene_review.etl.panther_release import PantherRelease

db = PantherRelease()
family = "PTHR35072"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = db.sequences(family)
leaves = tree.leaves_below(tree.root)
human = next(n for n in leaves if tree.nodes[n].long_id.endswith("|UniProtKB=Q7Z6B0"))
peptide = "DDDDFGGFEAAETFD"
start = alignment[human].index(peptide)
print("| Leaf | Protein | Aligned peptide | First FGGF in full sequence (1-based) |")
print("|---|---|---|---:|")
for node in leaves:
    member = tree.nodes[node].long_id
    fragment = alignment[node][start:start + len(peptide)]
    index = sequences[member].find("FGGF")
    position = str(index + 1) if index >= 0 else "absent"
    print(f"| {member.split('|')[0]} | {member.split('UniProtKB=')[-1]} | {fragment} | {position} |")
