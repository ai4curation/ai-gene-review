"""Compare the human TTLL5-binding deletion and terminal motifs across PTHR31022."""

from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR31022")
    alignment = release.alignment("PTHR31022")
    leaves = tree.leaves_below(tree.root)
    human = next(leaf for leaf in leaves if "Q6IQ19" in tree.nodes[leaf].long_id)
    sequence_file = Path(__file__).resolve().parents[1] / "CCSAP-uniprot.txt"
    sequence = str(SeqIO.read(sequence_file, "swiss").seq)
    reference = alignment[human].upper()
    ungapped = reference.replace("-", "")
    columns = [index for index, residue in enumerate(reference) if residue != "-"]
    def site_columns(start, end):
        segment = sequence[start - 1:end]
        assert ungapped.count(segment) == 1, (start, end)
        first = ungapped.index(segment)
        return columns[first:first + len(segment)]

    n_columns = site_columns(9, 15)
    interface_columns = site_columns(178, 204)
    c_columns = site_columns(260, 266)
    print("| Subfamily | Leaf | N motif (9–15) | 178–204 identical / aligned | C motif (260–266) |")
    print("|---|---|---|---|---|")
    for leaf in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.nodes[n].long_id)):
        aligned = alignment[leaf].upper()
        segment = [aligned[i] for i in interface_columns]
        identical = sum(a == b for a, b in zip(sequence[177:204], segment))
        aligned_count = len(segment) - segment.count("-")
        n_motif = "".join(aligned[i] for i in n_columns)
        c_motif = "".join(aligned[i] for i in c_columns)
        display_id = tree.nodes[leaf].long_id.replace("|", "/")
        print(f"| {tree.subfamily_of[leaf]} | {display_id} | {n_motif} | {identical}/{aligned_count} | {c_motif} |")


if __name__ == "__main__":
    main()
