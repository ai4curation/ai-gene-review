"""Extract MRPL18 immunofluorescence results, LIFEdb assay scope,."""

from xml.etree import ElementTree
import requests
import yaml


def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def main():
    root = ElementTree.fromstring(
        fetch("https://www.proteinatlas.org/ENSG00000112110.xml").content
    )
    expression = root.find(".//entry/cellExpression")
    print(
        "HPA MRPL18",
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
    methods = yaml.safe_load(
        fetch(
            "https://raw.githubusercontent.com/geneontology/go-site/master/metadata/gorefs.yaml"
        ).text
    )
    life = next(item for item in methods if item["id"] == "GO_REF:0000054")
    print(life["id"], life["title"], sep="\t")
    print(life["id"], " ".join(life["description"].split()), sep="\t")


if __name__ == "__main__":
    main()
