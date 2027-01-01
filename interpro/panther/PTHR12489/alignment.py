"""Map annotated human LHFPL5 helix intervals and Tyr127 onto PANTHER 19.0."""

import csv
import re
from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR12489"
DIRECTORY = Path(__file__).resolve().parent
RECORD = DIRECTORY.parents[2] / "genes/human/LHFPL5/LHFPL5-uniprot.txt"


def write_table(filename, header, rows):
    with (DIRECTORY / filename).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    (anchor,) = [n for n in tree.leaves_below(tree.root) if tree.leaf(n).accession == "Q8TAF8"]
    protein = release.sequences(FAMILY)[tree.nodes[anchor].long_id]
    record = RECORD.read_text()
    uniprot = "".join(record.split("\nSQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
    if protein != uniprot or protein[126] != "Y":
        raise ValueError("The pinned anchor differs from UniProt Q8TAF8")
    intervals = re.findall(r"^FT   TRANSMEM\s+(\d+)\.\.(\d+)$", record, re.MULTILINE)
    embedding = embed_row(alignment[anchor], protein)

    def project(position):
        col = column_of_position(embedding, position)
        if col is None or not embedding[col][1]:
            raise ValueError(f"Ambiguous human position {position}")
        return col

    helices = [[project(pos) for pos in range(int(start), int(end) + 1)] for start, end in intervals]
    site = project(127)
    members = []
    groups = defaultdict(list)
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        sf = tree.subfamily_of[node]
        row = alignment[node]
        helices_aligned = ["".join(row[col] for col in cols) for cols in helices]
        counts = [sum(aa.isalpha() for aa in helix) for helix in helices_aligned]
        residue = row[site].upper()
        groups[sf].append((node, counts, residue))
        members.append((leaf.accession, leaf.organism, sf, tree.ptn_of[node], *counts,
                        residue, *helices_aligned))
    labels = [f"TM{i}" for i in range(1, len(helices) + 1)]
    write_table("members.tsv", ["accession", "species", "subfamily", "leaf", *[x + "_aligned" for x in labels],
                                "Y127", *labels], sorted(members))
    summary = []
    for sf, members_in_sf in sorted(groups.items()):
        nodes, coverages, residues = zip(*members_in_sf)
        ancestor = reduce(tree.mrca, nodes)
        frequencies = ",".join(f"{aa}:{count}" for aa, count in sorted(Counter(residues).items()))
        summary.append((sf, len(nodes), tree.ptn_of[ancestor], len(tree.leaves_below(ancestor)),
                        sum(all(count >= 15 for count in counts) for counts in coverages),
                        min(map(sum, coverages)), max(map(sum, coverages)), frequencies))
    write_table("subfamilies.tsv", ["subfamily", "members", "least_common_ancestor", "all_leaves_at_ancestor",
                                    "at_least_15_per_helix", "minimum_aligned", "maximum_aligned", "Y127_column"], summary)


if __name__ == "__main__":
    main()
