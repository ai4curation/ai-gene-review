"""Report family alignment columns corresponding to a reference protein interval."""
import argparse
import csv
import sys
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('family')
parser.add_argument('accession')
parser.add_argument('start', type=int)
parser.add_argument('end', type=int)
args = parser.parse_args()
release = PantherRelease()
tree = release.tree(args.family)
if tree is None:
    parser.error('family has no tree')
reference = tree.find_leaf('UniProtKB:' + args.accession)
if reference is None:
    parser.error('reference is absent from this tree')
rows = release.alignment(args.family)
sequence = release.sequences(args.family)[tree.nodes[reference].long_id]
if not 1 <= args.start <= args.end <= len(sequence):
    parser.error('reference interval outside sequence')
positions = embed_row(rows[reference], sequence)
if positions is None:
    parser.error('reference alignment and sequence disagree')
wanted = range(args.start, args.end + 1)
columns = [i for i, (pos, certain) in enumerate(positions) if certain and pos in wanted]
if len(columns) != len(wanted):
    parser.error('some reference residues have no unambiguous alignment column')
writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
writer.writerow(('subfamily', 'organism', 'accession', 'leaf', 'aligned_loop'))
for node in sorted(tree.leaves_below(tree.root), key=lambda n: (tree.subfamily_of[n], tree.leaf(n).organism)):
    leaf = tree.leaf(node)
    writer.writerow((tree.subfamily_of[node], leaf.organism, leaf.accession, tree.ptn_of[node],
                     ''.join(rows[node][column] for column in columns)))
