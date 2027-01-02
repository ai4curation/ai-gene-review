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
    # Anchor the first retained human residue with the unique 40-residue flank.
    prefix = ungapped[:40]
    assert canonical.count(prefix) == 1
    first = canonical.index(prefix)
    assert first == 16 and canonical[first:25] == ungapped[:25 - first]
    human_columns = [i for i, residue in enumerate(human) if residue != "-"]
    signal_columns = human_columns[:25 - first]
    print("# FNDC7 terminal fibronectin type III repeat")
    print()
    print("Run `uv run python interpro/panther/PTHR47135/compare_repeat.py` from the repository root with the PANTHER 19.0 release cache.")
    print("The comparison uses the 85 aligned positions of human Q5VTL7 residues 631–715. A gap or unknown residue contributes to neither coverage nor identity. Identity counts exact matches to the human sequence at covered positions.")
    print()
    print("The human release sequence starts at canonical residue 17. Only residues 17–25 of the predicted signal peptide are represented. Coverage of these nine columns cannot establish a secretion signal. A tandem array can align different repeat copies in the same columns, so low identity to the human terminal repeat alone cannot establish divergence of the corresponding repeat.")
    print()
    print("Organism | Accession | Subfamily | Covered positions | Identical residues | Covered signal positions (17–25)")
    print("--- | --- | --- | ---: | ---: | ---:")
    for node in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.leaf(n).organism, tree.leaf(n).accession)):
        leaf = tree.leaf(node)
        residues = [alignment[node][i] for i in columns]
        covered = sum(aa not in "-X?" for aa in residues)
        identical = sum(aa == ref for aa, ref in zip(residues, repeat))
        signal_covered = sum(alignment[node][i] not in "-X?" for i in signal_columns)
        print(f"{leaf.organism} | {leaf.accession} | {tree.subfamily_of[node]} | {covered} | {identical} | {signal_covered}")


if __name__ == "__main__":
    main()
