"""Compare the aligned sites tested in human PGAP4 across PANTHER 19 leaves."""
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    release = PantherRelease()
    family = "PTHR31410"
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    human = next(node for node in tree.nodes.values() if node.long_id.endswith("=Q9BRR3"))
    positions = (211, 213, 363)
    embedding = embed_row(alignment[human.an], sequences[human.long_id])
    assert embedding is not None
    columns = [column_of_position(embedding, site) for site in positions]
    assert all(column is not None for column in columns)
    assert "".join(alignment[human.an][col] for col in columns) == "EDD"
    print("Subfamily | residues aligned to human E211, D213, D363 | leaves")
    counts = Counter()
    for node in tree.nodes.values():
        if node.long_id:
            residues = "".join(alignment[node.an][col] for col in columns)
            counts[tree.subfamily_of[node.an], residues] += 1
    for (subfamily, residues), count in sorted(counts.items()):
        print(f"{subfamily} | {residues} | {count}")


if __name__ == "__main__":
    main()
