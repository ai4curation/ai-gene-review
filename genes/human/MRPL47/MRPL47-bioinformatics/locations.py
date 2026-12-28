"""Retrieve Human Protein Atlas immunofluorescence for MRPL47."""

from xml.etree import ElementTree
import requests


def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def main():
    root = ElementTree.fromstring(
        fetch("https://www.proteinatlas.org/ENSG00000136522.xml").content
    )
    expression = root.find(".//entry/cellExpression")
    print(
        "HPA MRPL47",
        expression.findtext("verification"),
        expression.findtext("summary"),
        sep="\t",
    )
    for antibody in root.findall(".//antibody"):
        for assay in antibody.findall("cellExpression/subAssay"):
            image = assay.find("image")
            if image is not None and image.get("description"):
                print(
                    antibody.get("id"),
                    assay.get("subtype"),
                    image.get("description"),
                    sep="\t",
                )
            for data in assay.findall("data"):
                locations = [x.text for x in data.findall("location")]
                print(
                    antibody.get("id"),
                    data.findtext("cellLine"),
                    ", ".join(locations) or "(no location reported)",
                    sep="\t",
                )


if __name__ == "__main__":
    main()
