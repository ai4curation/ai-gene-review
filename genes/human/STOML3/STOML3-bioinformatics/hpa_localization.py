"""Print STOML3 antibody-level ICC/IF location calls from the Human Protein Atlas."""

from urllib.request import urlopen
import xml.etree.ElementTree as ET


def main():
    url = "https://www.proteinatlas.org/ENSG00000133115.xml"
    with urlopen(url, timeout=30) as response:
        entry = ET.parse(response).getroot().find("entry")
    if entry is None or entry.findtext("name") != "STOML3":
        raise ValueError("Expected the human STOML3 entry")

    for antibody in entry.findall("antibody"):
        for assay in antibody.findall("cellExpression[@technology='ICC/IF']/subAssay"):
            print(antibody.get("id"), assay.findtext("verification"))
            for data in assay.findall("data"):
                sites = [loc.text for loc in data.findall("location")]
                print(data.findtext("cellLine"), ", ".join(sites) or "(no call)", sep="\t")
            for image in assay.findall("image[@imageType='selected']"):
                print(image.attrib["description"])


if __name__ == "__main__":
    main()
