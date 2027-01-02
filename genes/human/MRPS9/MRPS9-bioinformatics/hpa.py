"""Save the Human Protein Atlas ICC/IF captions used for MRPS9 localization."""
from pathlib import Path
from urllib.request import urlopen
import xml.etree.ElementTree as ET

URL = "https://www.proteinatlas.org/ENSG00000135972.xml"


def save_captions(xml):
    entry = ET.fromstring(xml).find("entry")
    lines = [URL, entry.findtext("cellExpression/summary")]
    for antibody in entry.findall("antibody"):
        for assay in antibody.findall("cellExpression/subAssay"):
            lines.append(f"{antibody.get('id')} ({assay.get('subtype')})")
            for image in assay.findall("image"):
                caption = image.get("description")
                if caption:
                    lines.append(caption)
    Path(__file__).with_name("hpa.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    with urlopen(URL, timeout=30) as response:
        save_captions(response.read())
