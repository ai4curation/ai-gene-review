"""Map the four human zinc ligands onto PANTHER family alignment columns."""
import hashlib
from collections import Counter
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR12857"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "Q9NWV4")
    record = SeqIO.read(Path(__file__).resolve().parents[1] / "CZIB-uniprot.txt", "swiss")
    assert str(record.seq) == alignment.sequence(human)
    positions = [int(f.location.start) + 1 for f in record.features
                 if f.type == "BINDING" and f.qualifiers.get("ligand") == "Zn(2+)"]
    assert positions == [33, 36, 67, 70]
    embedding = alignment.embedding(human)
    columns = [embedding.index((position, True)) for position in positions]
    signatures = {node: "".join(alignment.rows[node][c] for c in columns) for node in leaves}
    assert signatures[human] == "CCCC"
    counts = Counter(signatures.values())
    print(f"PANTHER {release.manifest()['release']} {family}. Of {len(leaves)} reference leaves, "
          f"{counts['CCCC']} have cysteine in all four columns aligned to human C33, C36, C67 and C70.")
    print("Organism and accession | PANTHER leaf | subfamily | aligned residues")
    for node in sorted(leaves, key=lambda node: tree.nodes[node].long_id):
        print(tree.nodes[node].long_id, tree.ptn_of[node], tree.subfamily_of[node], signatures[node], sep=" | ")
    comparator = next(node for node in leaves if tree.leaf(node).accession == "Q8IDI8")
    # Q8IDI8 was retired. UPI000008553D preserves the exact PANTHER sequence.
    archived_sha256 = "4c725538e75b2d0ab7180de1afc02923b88d5faa7cae2575b421ced00dc74ee6"
    assert hashlib.sha256(alignment.sequence(comparator).encode()).hexdigest() == archived_sha256
    comparison = alignment.embedding(comparator)
    site = comparison[columns[1]]
    assert site is not None and site[1] and alignment.sequence(comparator)[site[0] - 1] == "T"
    print(f"Human C36 aligns to Q8IDI8 T{site[0]} in the reference alignment.")


if __name__ == "__main__":
    main()
