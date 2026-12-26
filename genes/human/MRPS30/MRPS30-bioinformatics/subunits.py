"""Check the position of the MRPS30 entity in Reactome's human mitoribosome."""
import requests


def record(stable_id):
    response = requests.get("https://reactome.org/ContentService/data/query/" + stable_id, timeout=45)
    response.raise_for_status()
    return response.json()


def members(entity):
    return [child if isinstance(child, int) else child["dbId"] for child in entity["hasComponent"]]


def main():
    protein = record("R-HSA-5368258")
    accession = protein["referenceEntity"]["identifier"]
    assert accession == "Q9NP92"
    whole = record("R-HSA-5368277")
    for stable_id in ("R-HSA-5368239", "R-HSA-5368233"):
        subunit = record(stable_id)
        component_ids = members(subunit)
        print("Reactome", stable_id, subunit["displayName"], f"components {len(component_ids)}",
              protein["stId"], accession, f"contains MRPS30 {protein['dbId'] in component_ids}", sep="\t")
        print("Reactome", whole["stId"], whole["displayName"], stable_id,
              f"contains subunit {subunit['dbId'] in members(whole)}", sep="\t")


if __name__ == "__main__":
    main()
