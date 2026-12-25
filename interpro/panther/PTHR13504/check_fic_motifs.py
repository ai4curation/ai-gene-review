"""Tabulate residues aligned to the human FICD Fic-motif and inhibitory-helix positions in PANTHER 19.0.

Run from the repository root with the local PANTHER 19.0 release database:

    uv run python interpro/panther/PTHR13504/check_fic_motifs.py

The script maps human FICD (UniProtKB:Q9BVA6) residues to columns of the PTHR13504
family alignment and prints, per subfamily and per root branch, the residues every
leaf carries in those columns. It draws no conclusions.
"""

from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR13504"
REFERENCE = "UniProtKB:Q9BVA6"
# Human FICD numbering. 230 and 234-235 are the (S/T)xxxE(G/N) inhibitory motif;
# 363-374 is the Fic motif HPFx(D/E)GN(G/K)R(xx)R.
INHIBITORY = (230, 234, 235)
FIC_MOTIF = (363, 364, 365, 367, 368, 369, 370, 371, 374)


def main() -> None:
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    tree = release.tree(FAMILY)
    if tree is None:
        raise ValueError(f"{FAMILY} is missing from the PANTHER release")
    human = tree.find_leaf(REFERENCE)
    if human is None:
        raise ValueError("The human reference leaf is missing from the tree")
    alignment = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    embedding = alignment.embedding(human)
    if embedding is None:
        raise ValueError("The human reference sequence could not be aligned")

    wanted = INHIBITORY + FIC_MOTIF
    columns = {
        position: column
        for column, (position, aligned) in enumerate(embedding)
        if aligned and position in wanted
    }
    missing = sorted(set(wanted) - set(columns))
    if missing:
        raise ValueError(f"Reference positions missing from the alignment: {missing}")
    human_row = alignment.rows[human]
    print("Human residues:", {p: human_row[columns[p]].upper() for p in wanted})
    print("One-based columns:", {p: columns[p] + 1 for p in wanted})

    def motif(leaf: str, positions: tuple[int, ...]) -> str:
        row = alignment.rows[leaf]
        return "".join(row[columns[p]].upper() for p in positions)

    print("\nleaf\taccession\torganism\tsubfamily\troot_branch\tinhibitory_230_234_235\tfic_363-365_367-371_374")
    by_sf_inh: dict[str, Counter] = defaultdict(Counter)
    by_sf_fic: dict[str, Counter] = defaultdict(Counter)
    by_sf_glu: dict[str, Counter] = defaultdict(Counter)
    by_sf_his: dict[str, Counter] = defaultdict(Counter)
    for branch in tree.nodes[tree.root].children:
        for leaf in tree.leaves_below(branch):
            info = tree.leaf(leaf)
            subfamily = tree.subfamily_of.get(leaf, "")
            inh, fic = motif(leaf, INHIBITORY), motif(leaf, FIC_MOTIF)
            by_sf_inh[subfamily][inh] += 1
            by_sf_fic[subfamily][fic] += 1
            by_sf_glu[subfamily][inh[1]] += 1
            by_sf_his[subfamily][fic[0]] += 1
            print(
                f"{tree.ptn_of[leaf]}\t{info.accession}\t{info.organism}\t{subfamily}\t"
                f"{tree.ptn_of[branch]}\t{inh}\t{fic}"
            )
    print("\nPer subfamily: residue aligned to human Glu234")
    for subfamily, counts in sorted(by_sf_glu.items()):
        print(subfamily, dict(sorted(counts.items())), "of", counts.total())
    print("\nPer subfamily: residue aligned to human His363")
    for subfamily, counts in sorted(by_sf_his.items()):
        print(subfamily, dict(sorted(counts.items())), "of", counts.total())
    print("\nPer subfamily: Fic-motif strings")
    for subfamily, counts in sorted(by_sf_fic.items()):
        print(subfamily, dict(counts.most_common()))
    print("\nPer subfamily: inhibitory-motif strings")
    for subfamily, counts in sorted(by_sf_inh.items()):
        print(subfamily, dict(counts.most_common()))


if __name__ == "__main__":
    main()
