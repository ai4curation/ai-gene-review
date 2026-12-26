"""Report PANTHER 19.0 residues aligned to the human Hikeshi mutagenesis sites.

Run from the repository root with the PANTHER release installed. Human sites
are those tested in PMID:25760597. Identity is descriptive, not a binding test.
"""
from ai_gene_review.etl.panther_release import PantherRelease, embed_row, parse_long_id


family = "PTHR12925"
positions = [18, 24, 55, 77, 97, 132, 133, 134, 135, 141]
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
leaves = tree.leaves_below(tree.root)
human, = [node for node in leaves if parse_long_id(tree.nodes[node].long_id).accession == "Q53FT3"]
sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("=Q53FT3"))
embedding = embed_row(alignment[human], sequence)
assert embedding is not None
columns = {position: i for i, (position, certain) in enumerate(embedding) if certain}
print("accession", "organism", "node", "subfamily", *(f"human_{p}" for p in positions), sep="\t")
for node in sorted(leaves):
    leaf = parse_long_id(tree.nodes[node].long_id)
    # A dot means the human position has no unambiguous column in this release.
    residues = [alignment[node][columns[p]] if p in columns else "." for p in positions]
    print(leaf.accession, leaf.organism, tree.ptn_of[node], tree.subfamily_of[node], *residues, sep="\t")
