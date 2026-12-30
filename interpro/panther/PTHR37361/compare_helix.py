"""Compare the segment aligned to human FNDC9 residues 113–133 in PANTHER 19.0."""
from pathlib import Path

from Bio import SwissProt
from Bio.SeqUtils.ProtParam import ProteinAnalysis

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR37361")
    alignment = release.alignment("PTHR37361")
    human = alignment[tree.an_of["PTN002532891"]].upper()
    path = Path("genes/human/FNDC9/FNDC9-uniprot.txt")
    with path.open() as handle:
        canonical = SwissProt.read(handle).sequence
    helix = canonical[112:133]
    ungapped = human.replace("-", "")
    assert ungapped.count(helix) == 1
    start = ungapped.index(helix)
    columns = [i for i, residue in enumerate(human) if residue != "-"]
    selected = columns[start:start + len(helix)]
    print("# Conservation of the predicted human membrane helix")
    print()
    print("PANTHER 19.0 alignment columns anchored by the unique sequence of human FNDC9 residues 113–133 in UniProt Q8TBE3. Each window includes intervening insertions. Mean Kyte–Doolittle hydropathy excludes gaps. This is a comparison of aligned sequence and does not establish membrane insertion or orientation.")
    print()
    print("Reproduce from the repository root with `uv run python interpro/panther/PTHR37361/compare_helix.py`.")
    print()
    print("Species | Accession | Node | Subfamily | Aligned window | Mean hydropathy")
    print("--- | --- | --- | --- | --- | ---:")
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        window = alignment[node].upper()[selected[0]:selected[-1] + 1]
        score = ProteinAnalysis(window.replace("-", "")).gravy()
        print(leaf.organism, leaf.accession, tree.ptn_of[node],
              tree.subfamily_of[node], window, f"{score:.2f}", sep=" | ")


if __name__ == "__main__":
    main()
