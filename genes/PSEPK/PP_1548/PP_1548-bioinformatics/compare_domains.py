"""Compare the recorded Pfam architectures of two KT2440 proteins."""

from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import SwissProt


def describe(locus, record):
    domains = sorted(f"{hit[1]} ({hit[2]})" for hit in record.cross_references if hit[0] == "Pfam")
    return f"{locus}\t{record.accessions[0]}\t{len(record.sequence)}\t{', '.join(domains)}"


if __name__ == "__main__":
    with (Path(__file__).resolve().parents[1] / "PP_1548-uniprot.txt").open() as source:
        target = SwissProt.read(source)
    url = "https://rest.uniprot.org/unisave/Q88QT1?format=txt&versions=112"
    with urlopen(url, timeout=30) as response:
        comparator = SwissProt.read(StringIO(response.read().decode()))
    print("Locus\tAccession\tLength (aa)\tPfam domains")
    print(describe("PP_1548", target))
    print(describe("PP_0407", comparator))
