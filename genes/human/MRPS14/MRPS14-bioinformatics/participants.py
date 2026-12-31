"""Verify the Reactome GOA events containing MRPS14 in the human mitochondrial 28S."""

import csv
import sys
from functools import lru_cache

import requests

SUBUNIT = "R-HSA-5368239"
PROTEIN = "R-HSA-5368192"

EVENTS = {
    "R-HSA-5419261": "R-HSA-5389843",
    "R-HSA-5419264": "R-HSA-9941868",
    "R-HSA-5419271": "R-HSA-5419280",
    "R-HSA-5419273": "R-HSA-5419282",
    "R-HSA-5419277": "R-HSA-5419275",
    "R-HSA-5419281": "R-HSA-5419262",
    "R-HSA-9937394": "R-HSA-9937391",
    "R-HSA-9937412": "R-HSA-9937399",
    "R-HSA-9937415": "R-HSA-9937406",
    "R-HSA-9937719": "R-HSA-9937716",
    "R-HSA-9937724": "R-HSA-9937711",
}


@lru_cache(maxsize=None)
def entity(stable_id):
    response = requests.get("https://reactome.org/ContentService/data/query/" + stable_id, timeout=30)
    response.raise_for_status()
    return response.json()


def child_ids(parent):
    for key in ("input", "output", "hasComponent", "hasMember", "hasCandidate"):
        for member in parent.get(key, []):
            yield member if isinstance(member, int) else member["dbId"]


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    subunit, protein = entity(SUBUNIT), entity(PROTEIN)
    reference = protein["referenceEntity"]
    assert protein["dbId"] in child_ids(subunit)
    assert reference["identifier"] == "O60783"
    for event, complex_id in EVENTS.items():
        path = [event, complex_id, "R-HSA-5368277", SUBUNIT, PROTEIN]
        assert path[0] == event and path[-2] == SUBUNIT
        for a, b in zip(path, path[1:]):
            if entity(b)["dbId"] not in child_ids(entity(a)):
                raise ValueError(f"Missing participant {a} > {b}")
        writer.writerow(
            [
                "Reactome",
                event,
                SUBUNIT + " " + subunit["displayName"],
                PROTEIN + " " + protein["displayName"],
                reference["identifier"] + " " + reference["displayName"],
                " > ".join(path),
            ]
        )


if __name__ == "__main__":
    main()
