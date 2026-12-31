"""Map the Asp tested in human MAN2A2 to the MAN2B2-anchored GH38 alignment."""
import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

HERE = Path(__file__).resolve().parent
FAMILY = "PTHR11607"


def measure():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    sites = {"P49641": 289, "Q9Y2E5": 151}
    report = []
    columns = set()
    for leaf, row in alignment.items():
        protein = tree.leaf(leaf)
        if protein.accession not in sites:
            continue
        sequence = sequences[tree.nodes[leaf].long_id]
        pos = sites[protein.accession]
        if protein.accession == "P49641":
            record = (HERE.parent / "MAN2A2-uniprot.txt").read_text()
            uniprot = "".join(record.split("\nSQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
            if uniprot != sequence:
                raise ValueError("Release sequence differs from the human sequence used for variant numbering")
        col = column_of_position(embed_row(row, sequence), pos)
        if col is None or sequence[pos-1] != "D" or row[col] != "D":
            raise ValueError(f"Cannot map {protein.accession} Asp{pos}")
        columns.add(col)
        report.append((protein.accession, f"Asp{pos} | one-based family alignment column {col + 1}"))
    if len(report) != 2 or len(columns) != 1:
        raise ValueError("The two reference sites do not align")
    col, = columns
    sf57 = tree.leaves_below(tree.an_of["PTN002613947"])
    if any(tree.subfamily_of[leaf] != "PTHR11607:SF57" for leaf in sf57):
        raise ValueError("SF57 clade membership has changed")
    counts = Counter(alignment[leaf][col] for leaf in sf57)
    report.append(("PTHR11607:SF57", f"PTN002613947 | {len(sf57)} leaves | column {col + 1} | " +
                   ", ".join(f"{key}={value}" for key, value in sorted(counts.items()))))
    return report


if __name__ == "__main__":
    rows = sorted(measure())
    with (HERE / "site.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("record", "alignment_result"))
        writer.writerows(rows)
