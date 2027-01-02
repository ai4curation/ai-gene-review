"""Map the worm C-terminal CC3 fragment onto the PANTHER 19.0 family alignment."""
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

release = PantherRelease()
tree = release.tree("PTHR18911")
alignment = release.alignment("PTHR18911")
leaves = tree.leaves_below(tree.root)
worm = next(leaf for leaf in leaves if "Q8I0Z1" in tree.nodes[leaf].long_id)
# PANTHER alignments omit residues not represented in the family model.
# Map to the unaligned release sequence before selecting the terminal 193 aa.
sequence = release.sequences("PTHR18911")[tree.nodes[worm].long_id]
assert len(sequence) == 743
model = alignment[worm]
embedding = embed_row(model, sequence)
assert embedding is not None
columns = [i for i, (position, certain) in enumerate(embedding) if position >= 551 and certain]
print(f"Worm CC3: residues 551-743, {len(columns)} unambiguously aligned positions.")
for leaf in leaves:
    name = tree.nodes[leaf].long_id
    member = alignment[leaf]
    occupied = [i for i in columns if member[i] != "-"]
    identical = sum(member[i] == model[i] for i in occupied)
    print(name, tree.subfamily_of[leaf], len(occupied), identical, sep="\t")
