"""Map four experimentally characterized human ACOT13 residues onto PANTHER 19.0."""
from collections import Counter
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR21660")
    alignment = release.alignment("PTHR21660")
    leaves = tree.leaves_below(tree.root)
    human = next(n for n in leaves if tree.nodes[n].long_id.endswith("=Q9NPJ3"))
    sequence = str(SeqIO.read(Path(__file__).resolve().parents[1] / "ACOT13-uniprot.txt", "swiss").seq)
    aligned = alignment[human].upper()
    columns = [i for i, residue in enumerate(aligned) if residue.isalpha()]
    anchor = "".join(aligned[i] for i in columns)
    offset = sequence.index(anchor)
    sites = [(50, "N"), (57, "G"), (65, "D"), (83, "S")]
    mapped = [columns[position - 1 - offset] for position, residue in sites]
    assert "".join(aligned[i] for i in mapped) == "NGDS"
    print("Human N50 G57 D65 S83, one-based alignment columns:", *(i+1 for i in mapped))
    signatures = {n: "".join(alignment[n][i].upper() for i in mapped) for n in leaves}
    vertebrates = tree.leaves_below(tree.an_of["PTN002728935"])
    print("PTN002728935", len(vertebrates), "NGDS", sum(signatures[n] == "NGDS" for n in vertebrates))
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        counts = Counter(signatures[n] for n in leaves if tree.subfamily_of[n] == sf)
        print(sf, sum(counts.values()), " ".join(f"{key}={v}" for key, v in sorted(counts.items())))
    for n in sorted(leaves, key=lambda n: tree.nodes[n].long_id):
        name = tree.nodes[n].long_id
        if name.rsplit("=", 1)[-1] in {"Q9NPJ3", "Q9CQR4", "P87304", "Q9I644", "P95914", "P34419"} or "DANRE" in name:
            print(name, tree.subfamily_of[n], signatures[n])


if __name__ == "__main__":
    main()
