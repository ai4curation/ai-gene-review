"""Match Q16N80 peptide features to Predel et al., Table 2 (PMC2853887)."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def main(article_xml: Path) -> None:
    record = (Path(__file__).resolve().parents[1] / "PBAN-uniprot.txt").read_text()
    sequence = "".join(record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//")[0].split())
    feature = re.compile(r"^FT   PEPTIDE +(\d+)\.\.(\d+)\n((?:FT {10,}/[^\n]+\n)+)", re.M)
    table, = [t for t in ET.parse(article_xml).iter("table-wrap") if t.findtext("label") == "Table 2"]
    rows = {}
    for row in table.iter("tr"):
        cells = ["".join(cell.itertext()).strip() for cell in row]
        if len(cells) == 3 and cells[1].endswith("a"):
            rows[cells[1][:-1]] = (cells[0], cells[2])
    print("Q16N80 feature\tResidues\tTable 2 peptide\tm/z")
    for start, end, qualifiers in feature.findall(record):
        feature_id, = re.findall(r'/id="([^"]+)"', qualifiers)
        peptide = sequence[int(start) - 1:int(end)]
        name, mass = rows.get(peptide, ("no match", ""))
        print(f"{feature_id}\t{start}-{end}\t{name}\t{mass}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
