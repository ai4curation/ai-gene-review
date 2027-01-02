"""Compare the human MESP2 bHLH domain with all leaves in the PANTHER 19.0 MSA."""

import csv
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR20937"
REFERENCE = "Q0VG99"
FOLDER = Path(__file__).parent


def write_table(name, header, rows):
    with (FOLDER / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    (anchor,) = [node for node in leaves if tree.leaf(node).accession == REFERENCE]
    protein = sequences[tree.nodes[anchor].long_id]
    mapping = embed_row(alignment[anchor], protein)
    columns = {}
    for position in range(81, 136):
        column = column_of_position(mapping, position)
        if column is None or not mapping[column][1]:
            raise ValueError(f"Ambiguous alignment of MESP2 {position}")
        columns[position] = column
    if protein[124] != "L":
        raise ValueError("Reference sequence disagrees with the UniProt L125 feature")

    members = []
    subfamilies = defaultdict(list)
    for node in leaves:
        leaf = tree.leaf(node)
        sf = tree.subfamily_of[node]
        aligned = "".join(alignment[node][col] for col in columns.values())
        residue = alignment[node][columns[125]].upper()
        present = sum(aa.isalpha() for aa in aligned)
        subfamilies[sf].append((node, present, residue))
        members.append((leaf.accession, leaf.organism, sf, tree.ptn_of[node], present, residue, aligned))
    write_table("members.tsv", ("accession", "species", "subfamily", "leaf", "aligned_of_55", "MESP2_L125", "aligned_domain"), sorted(members))

    summaries = []
    for sf, values in sorted(subfamilies.items()):
        nodes, counts, residues = zip(*values)
        ancestor = reduce(tree.mrca, nodes)
        frequencies = ",".join(f"{aa}:{count}" for aa, count in sorted(Counter(residues).items()))
        summaries.append((sf, len(nodes), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)), min(counts), max(counts), frequencies))
    write_table("subfamilies.tsv", ("subfamily", "members", "least_common_ancestor", "all_leaves_at_ancestor", "min_aligned", "max_aligned", "L125_column"), summaries)


if __name__ == "__main__":
    main()
