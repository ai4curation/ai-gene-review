"""Extract the PANTHER 19.0 leaf sets and the UniProt records used to interpret them.

Run from the repository root with the project environment and the pinned PANTHER release installed.
"""

import csv
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR43740"
FOLDER = Path(__file__).parent
REPRESENTATIVES = (
    "Q15031",
    "P11325",
    "P07813",
    "Q9XEA0",
    "O66680",
    "W1NZB5",
    "W1NTD7",
    "Q88DN1",
)


def write_tree():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    sequences = release.sequences(FAMILY)
    alignment = release.alignment(FAMILY)
    with (FOLDER / "members.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(
            (
                "accession",
                "organism",
                "node",
                "subfamily",
                "PAINT_clade",
                "length",
                "aligned_residues",
            )
        )
        for an in sorted(
            tree.leaves_below(tree.root), key=lambda n: tree.leaf(n).accession
        ):
            leaf = tree.leaf(an)
            path = {tree.ptn_of[v] for v in tree.lineage(an)}
            ancestor = next(
                (v for v in ("PTN000236475", "PTN000236416") if v in path),
                tree.ptn_of[tree.root],
            )
            writer.writerow(
                (
                    leaf.accession,
                    leaf.organism,
                    tree.ptn_of[an],
                    tree.subfamily_of[an],
                    ancestor,
                    len(sequences[tree.nodes[an].long_id]),
                    sum(i.isalpha() for i in alignment[an]),
                )
            )


def write_records():
    session = requests.Session()
    session.mount(
        "https://",
        HTTPAdapter(
            max_retries=Retry(
                total=3, backoff_factor=1, status_forcelist=(429, 502, 503, 504)
            )
        ),
    )
    with (FOLDER / "member-records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "field", "value", "source"))
        for acc in REPRESENTATIVES:
            url = f"https://rest.uniprot.org/uniprotkb/{acc}.json"
            reply = session.get(url, timeout=30)
            reply.raise_for_status()
            record = reply.json()
            for x in record["uniProtKBCrossReferences"]:
                if x["database"] == "PANTHER" and x["id"].startswith(FAMILY + ":"):
                    writer.writerow((acc, "PANTHER", x["id"], url))
            name = record["proteinDescription"]["recommendedName"]["fullName"]["value"]
            writer.writerow((acc, "protein", name, url))
            for gene in record.get("genes", []):
                for x in gene.get("orderedLocusNames", []):
                    writer.writerow((acc, "locus", x["value"], url))
            for comment in record["comments"]:
                if comment["commentType"] == "SUBCELLULAR LOCATION":
                    for entry in comment.get("subcellularLocations", []):
                        location = entry["location"]
                        evidence = ", ".join(
                            e.get("source", "")
                            + ":"
                            + e.get("id", "")
                            + " "
                            + e["evidenceCode"]
                            for e in location.get("evidences", [])
                        )
                        writer.writerow(
                            (acc, "location", location["value"] + " | " + evidence, url)
                        )


if __name__ == "__main__":
    write_tree()
    write_records()
