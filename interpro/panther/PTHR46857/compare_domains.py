"""Compare coverage of the human ECT2L domains in the PANTHER 19 family alignment."""
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main():
    release = PantherRelease()
    tree = release.tree("PTHR46857")
    alignment = release.alignment("PTHR46857")
    leaves = tree.leaves_below(tree.root)
    human = next(an for an in leaves if tree.nodes[an].long_id.endswith("UniProtKB=Q008S8"))
    sibling = next(an for an in leaves if tree.nodes[an].long_id.endswith("UniProtKB=Q8IX29"))
    record = Path("genes/human/ECT2L/ECT2L-uniprot.txt").read_text()
    sequence = "".join(record.split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0].split())
    mapping = embed_row(alignment[human], sequence)
    if mapping is None:
        raise ValueError("The aligned human ECT2L sequence differs from the UniProt record.")
    print("Root", tree.ptn_of[tree.root], "width", len(mapping))
    print("Leaf counts", dict(Counter(tree.subfamily_of[an] for an in leaves)))
    def subfamilies(node):
        return {tree.subfamily_of[leaf] for leaf in tree.leaves_below(node)}

    for node, info in tree.nodes.items():
        if info.parent and len(subfamilies(node)) == 1 and len(subfamilies(info.parent)) > 1:
            print("Exclusive branch", tree.ptn_of[node], subfamilies(node).pop(),
                  len(tree.leaves_below(node)))
    for name, start, end in [("F-box", 75, 121), ("DH", 566, 754)]:
        cols = [i for i, (pos, certain) in enumerate(mapping) if start <= pos <= end and certain]
        print(name, "mapped residues", len(cols), "human FBXO16 occupied",
              sum(alignment[sibling][i] != "-" for i in cols))
        for sf in sorted(set(tree.subfamily_of[an] for an in leaves)):
            counts = [sum(alignment[an][i] != "-" for i in cols)
                      for an in leaves if tree.subfamily_of[an] == sf]
            print(sf, "occupied range", min(counts), max(counts))
        if name == "DH":
            for an in leaves:
                count = sum(alignment[an][i] != "-" for i in cols)
                if tree.subfamily_of[an].endswith(":SF2") and count > 30:
                    print("SF2 member with DH coverage", tree.nodes[an].long_id, count)


if __name__ == "__main__":
    main()
