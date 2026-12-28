"""Retrieve the protein, localization and annotation-mapping records for the bL12 review."""

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def emit(*fields):
    print(*fields, sep="\t")


def main():
    from classifications import ORGANISMS

    accessions = list(
        dict.fromkeys(a for members in ORGANISMS.values() for a in members)
    )
    records = {}
    for acc in accessions:
        data = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
        records[acc] = data
        genes = [
            g["geneName"]["value"] for g in data.get("genes", []) if g.get("geneName")
        ]
        emit(
            "UniProt",
            acc,
            data["organism"]["scientificName"],
            "length",
            data["sequence"]["length"],
            *genes,
        )
        cross = data["uniProtKBCrossReferences"]
        domains = sorted(ref["id"] for ref in cross if ref["database"] == "InterPro")
        emit(
            "InterPro architecture",
            acc,
            "length",
            data["sequence"]["length"],
            "domains",
            "|".join(domains) or "none",
        )
        for ref in cross:
            if ref["database"] in ("SGD", "TAIR", "FunFam", "EMBL", "RefSeq"):
                emit("UniProt", acc, ref["database"], ref["id"])
    for rule in ("ARBA00028608", "ARBA00028628"):
        source = records["P52815"]
        cross = {ref["id"] for ref in source["uniProtKBCrossReferences"]}
        taxa = set(source["organism"]["lineage"])
        arba = get(f"https://rest.uniprot.org/arba/{rule}.json").json()
        for condition_set in arba["mainRule"]["conditionSets"]:
            conditions = condition_set["conditions"]
            values = [
                (c["type"], [v["value"] for v in c["conditionValues"]])
                for c in conditions
            ]
            if not any(c["isNegative"] for c in conditions) and all(
                any(v in (taxa if kind == "taxon" else cross) for v in possibilities)
                for kind, possibilities in values
            ):
                emit(
                    rule,
                    "P52815 satisfied conditions",
                    *[kind + "=" + "|".join(v) for kind, v in values],
                )
    antibodies = get("https://www.proteinatlas.org/ENSG00000262814.json").json()
    emit(
        "HPA",
        "MRPL12",
        "main location",
        antibodies.get("Subcellular main location"),
        "reliability (IF)",
        antibodies.get("Reliability (IF)"),
    )
    signatures = ("IPR000206", "IPR008932", "IPR013823", "IPR036235")
    names = {}
    for table in ("interpro2go", "uniprotkb_sl2go"):
        txt = get("https://current.geneontology.org/ontology/external2go/" + table).text
        for line in txt.splitlines():
            if line.startswith(
                tuple("InterPro:" + tag + " " for tag in signatures)
                + ("UniProtKB-SubCell:SL-0170 ",)
            ):
                print(line)
                if line.startswith("InterPro:"):
                    tag, name = line.split(" > ", 1)[0].split(" ", 1)
                    names[tag.split(":")[1]] = name
    for signature in signatures:
        emit("InterPro", signature, "name", names[signature])


if __name__ == "__main__":
    main()
