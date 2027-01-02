"""Compare the GB1a binding epitope and epithelial sorting sites in PANTHER 19.0."""
from pathlib import Path

from Bio import SeqIO
from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main():
    release = PantherRelease()
    tree = release.tree("PTHR32422")
    alignment = release.alignment("PTHR32422")
    leaves = tree.leaves_below(tree.root)
    human = next(leaf for leaf in leaves if "UniProtKB=Q9UKB5" in tree.nodes[leaf].long_id)
    record = Path(__file__).resolve().parents[1] / "AJAP1-uniprot.txt"
    sequence = str(SeqIO.read(record, "swiss").seq)
    mapping = embed_row(alignment[human], sequence)
    sites = (*range(177, 194), 303, 304, 350, 368, 380, 396, 397)
    columns = [mapping.index((position, True)) for position in sites]
    helix = [mapping.index((pos, True)) for pos in range(283, 304)]
    print("Release leaf | GB1a-binding segment 177–193 | sorting-site alignment L303/K304/Y350/Y368/Y380/L396/I397 | segment aligned to TM 283–303")
    for leaf in sorted(leaves, key=lambda n: tree.nodes[n].long_id):
        residues = "".join(alignment[leaf][col] for col in columns)
        membrane = "".join(alignment[leaf][col] for col in helix)
        print(f"{tree.nodes[leaf].long_id} | {residues[:17]} | {residues[17:]} | {membrane}")


if __name__ == "__main__":
    main()
