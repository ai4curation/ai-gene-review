"""Print the PANTHER placement of the donor named in the target's GOA export.

Run from the repository environment with the PANTHER 19.0 release sqlite file
as the sole argument. No network access is needed.
"""
import csv
from pathlib import Path
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main(database: Path) -> None:
    folder = Path(__file__).resolve().parents[1]
    with (folder / (folder.name + "-goa.tsv")).open() as source:
        rows = csv.DictReader(source, delimiter="\t")
        donors = sorted({entity for row in rows for entity in
                         row["WITH/FROM"].replace(",", "|").split("|")
                         if entity.startswith("PANTHER:PTN")})
    release = PantherRelease(database)
    print("PANTHER release:", release.manifest()["release"])
    for donor in donors:
        family, node = release.locate_node(donor)
        tree = release.tree(family)
        print(f"{donor} = {tree.nodes[node].long_id} ({tree.subfamily_of[node]})")
        print("Donor lineage:", " > ".join(tree.ptn_of[n] for n in tree.lineage(node)))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
