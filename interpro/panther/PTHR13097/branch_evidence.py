"""Print selected PTHR13097 leaf assignments and aligned span from PANTHER 19.0."""
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR13097")
    alignment = release.alignment("PTHR13097")
    print("# PANTHER 19.0. Regenerate from the repository root with")
    print("# uv run python interpro/panther/PTHR13097/branch_evidence.py")
    print("# aligned_residues counts non-gap residues in the family alignment.")
    print("leaves:")
    for node, record in tree.nodes.items():
        if record.children:
            continue
        leaf = tree.leaf(node)
        division = tree.nodes[tree.lineage(node)[1]].taxon
        subfamily = tree.subfamily_of[node]
        if (division == "Archaea" or subfamily.endswith(":SF10")
                or leaf.organism in {"HUMAN", "ARATH", "PLAF7", "YEAST", "SCHPO"}):
            span = sum(residue.isalpha() for residue in alignment[node])
            print(f"- {{leaf: {tree.ptn_of[node]}, accession: {leaf.accession}, "
                  f"organism: {leaf.organism}, division: {division}, "
                  f"subfamily: '{subfamily}', aligned_residues: {span}}}")


if __name__ == "__main__":
    main()
