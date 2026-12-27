"""Compare aligned residues of the last human FN3 repeat across PANTHER 19.0."""
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR47135"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = tree.leaves_below(tree.root)
    human_node = next(node for node in leaves if tree.leaf(node).accession == "Q5VTL7")
    human = alignment[human_node]
    record = Path("genes/human/FNDC7/FNDC7-uniprot.txt").read_text()
    canonical = "".join(record.split("\nSQ   ", 1)[1].split("\n", 1)[1].split("//")[0].split())
    repeat = canonical[630:715]
    ungapped = human.replace("-", "")
    assert len(canonical) == 733 and ungapped.count(repeat) == 1
    start = ungapped.index(repeat)
    columns = [i for i, aa in enumerate(human) if aa != "-"][start:start + len(repeat)]
    print("# FNDC7 terminal fibronectin type III repeat")
    print()
    print("Run `uv run python interpro/panther/PTHR47135/compare_repeat.py` from the repository root with the PANTHER 19.0 release cache.")
    print("The comparison uses the 85 aligned positions of human Q5VTL7 residues 631–715. A gap or unknown residue contributes to neither coverage nor identity. Identity counts exact matches to the human sequence at covered positions.")
    print()
    print("Organism | Accession | Subfamily | Covered positions | Identical residues")
    print("--- | --- | --- | ---: | ---:")
    for node in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.leaf(n).organism, tree.leaf(n).accession)):
        leaf = tree.leaf(node)
        residues = [alignment[node][i] for i in columns]
        covered = sum(aa not in "-X?" for aa in residues)
        identical = sum(aa == ref for aa, ref in zip(residues, repeat))
        print(f"{leaf.organism} | {leaf.accession} | {tree.subfamily_of[node]} | {covered} | {identical}")


if __name__ == "__main__":
    main()
