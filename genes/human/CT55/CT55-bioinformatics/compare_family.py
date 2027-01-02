"""Compare the CT55 InterPro membership and PAINT slice with PANTHER 19.0."""
import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    family = "PTHR45418"
    directory = Path("interpro/panther") / family
    release = PantherRelease()
    tree = release.tree(family)
    groups = defaultdict(list)
    for leaf in tree.leaves_below(tree.root):
        groups[tree.subfamily_of[leaf]].append(leaf)
    print(f"{family} contains {sum(map(len, groups.values()))} leaves.")
    for group, leaves in sorted(groups.items()):
        paths = [set(tree.lineage(leaf)) for leaf in leaves]
        ancestor = max(set.intersection(*paths), key=lambda n: len(tree.lineage(n)))
        print(f"{group}: {len(leaves)} leaves; common ancestor {tree.ptn_of[ancestor]} "
              f"contains {len(tree.leaves_below(ancestor))} leaves.")
    db = Path(".cache/panther_release/PANTHER19.0.sqlite").resolve()
    with sqlite3.connect(f"file:{db}?mode=ro", uri=True) as conn:
        with (directory / f"{family}-entries.csv").open() as stream:
            for member in csv.DictReader(stream):
                accession = member["id"]
                matches = conn.execute("SELECT family, an FROM leaf WHERE accession=? ORDER BY family, an",
                                       (accession,)).fetchall()
                locations = ", ".join(f"{name}/{node}" for name, node in matches)
                print(f"{member['gene']} {accession}: {locations or 'absent'}")
        with (directory / f"{family}-paint.tsv").open() as stream:
            for node in sorted({r["node"] for r in csv.DictReader(stream, delimiter="\t")}):
                matches = conn.execute("SELECT family, an FROM node WHERE ptn=? ORDER BY family, an",
                                       (node,)).fetchall()
                for name, branch in matches:
                    print(f"{node} is in {name}/{branch}.")


if __name__ == "__main__":
    main()
