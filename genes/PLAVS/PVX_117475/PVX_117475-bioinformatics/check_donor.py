"""Join the Sal-1 GOA donor to the PANTHER 19.0 tree and the 3D7 mitochondrial ranking."""

import argparse
import csv
import gzip
from pathlib import Path

import openpyxl

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_db", type=Path)
    parser.add_argument("annotations_gz", type=Path)
    parser.add_argument("table_s1", type=Path)
    args = parser.parse_args()

    goa = Path(__file__).resolve().parents[1] / "PVX_117475-goa.tsv"
    with goa.open() as src:
        rows = list(csv.DictReader(src, delimiter="\t"))
    (target,) = {r["GENE PRODUCT ID"] for r in rows}
    (donor,) = {token.removeprefix("PANTHER:") for row in rows
                for token in row["WITH/FROM"].split("|") if token.startswith("PANTHER:")}
    release = PantherRelease(args.release_db)
    if release.manifest()["release"] != "19.0":
        parser.error("Use the PANTHER 19.0 release database")
    family, an = release.locate_node(donor)
    tree = release.tree(family)
    long_id = tree.nodes[an].long_id
    identifiers = dict(x.split("=", 1) for x in long_id.split("|")[1:])
    locus = identifiers["EnsemblGenome"]
    lineage = []
    node = an
    while node:
        lineage.append(tree.ptn_of[node])
        node = tree.nodes[node].parent
    with gzip.open(args.annotations_gz, "rt") as src:
        (annotation,) = [line.split() for line in src if line.rstrip().endswith(donor)
                         and line.split()[-1] == donor]
    if annotation[0] != f"{family}:{an}":
        raise ValueError("Release and export disagree on the donor node")

    workbook = openpyxl.load_workbook(args.table_s1, read_only=True, data_only=True)
    sheet = next(s for s in workbook if s.title.strip() == "Sorted mito proteome")
    values = iter(sheet.values)
    headers = next(values)
    (entry,) = (dict(zip(headers, row)) for row in values if row[0] == locus)
    workbook.close()

    print("# Sal-1 TreeGrafter donor and mitochondrial prediction\n")
    print(f"{donor} is {locus} ({identifiers['UniProtKB']}) in {tree.subfamily_of[an]}.")
    print(f"{target} leaf in {family}: {tree.find_leaf('UniProtKB:' + target) or 'absent'}.")
    print("Donor-to-root path: " + " > ".join(lineage))
    print("\nTreeGrafter export: " + " ".join(annotation))
    print("\n## van Esveld et al., Table S1\n")
    print(f"{locus} has rank {entry['Rank']} and classification "
          f"“{entry['Predicted proteome cFDR25%']}” in the “Predicted proteome cFDR25%” column.")


if __name__ == "__main__":
    main()
