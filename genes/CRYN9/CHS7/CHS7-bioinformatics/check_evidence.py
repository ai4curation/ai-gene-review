"""Print the reference tree path and Chs7 sequence coordinates used in RESULTS.md."""

import argparse
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="Indexed PANTHER 19.0 SQLite release")
    args = parser.parse_args()

    tree = PantherRelease(args.database).tree("PTHR22914")
    leaf = tree.an_of["PTN001115710"]
    print(tree.nodes[leaf].long_id)
    print(" > ".join(tree.ptn_of[node] for node in tree.path(tree.root, leaf)))

    record = (Path(__file__).resolve().parents[1] / "CHS7-uniprot.txt").read_text()
    sequence_lines = record.split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0]
    sequence = "".join(sequence_lines.split())
    motif = "QRRRW"
    start = sequence.index(motif) + 1
    print(f"{len(sequence)} residues; {motif} {start}–{start + len(motif) - 1}")


if __name__ == "__main__":
    main()
