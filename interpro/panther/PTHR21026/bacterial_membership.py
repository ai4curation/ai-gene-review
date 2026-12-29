"""Compare classification records for the bacterial leaves of the pinned bL32 tree."""
import csv
import sys
from pathlib import Path

import requests

from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


ORGANISM_FILES = {
    "AQUAE": "aquifex", "BACSU": "bacillus_subtilis", "CHLAA": "chloroflexus",
    "CLOBH": "clostridium", "DEIRA": "deinococcus", "FUSNN": "fusobacterium",
    "GEOSL": "geobacter", "STAA8": "staph", "STRCO": "streptomyces",
}


def main():
    root = Path(__file__).resolve().parents[3]
    tree = PantherRelease(root / DEFAULT_DB).tree("PTHR21026")
    eukaryotes = tree.leaves_below(tree.an_of["PTN001464365"])
    bacterial = set(tree.leaves_below(tree.root)).difference(eukaryotes)
    leaves = sorted((tree.leaf(n).accession, n) for n in bacterial)
    with requests.Session() as session:
        response = session.get(
            "https://rest.uniprot.org/uniprotkb/accessions",
            params={"accessions": ",".join(a for a, n in leaves),
                    "format": "json", "fields": "accession,xref_panther"}, timeout=60)
        response.raise_for_status()
        current = {row["primaryAccession"]: sorted(
            record["id"] for record in row.get("uniProtKBCrossReferences", [])
            if record["database"] == "PANTHER" and ":SF" in record["id"])
            for row in response.json()["results"]}
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(["accession", "organism_file", "tree_node_19", "tree_sf_19",
                         "species_file_19", "species_file_20", "UniProt_PANTHER"])
        for acc, node in leaves:
            slug = ORGANISM_FILES[tree.leaf(node).organism]
            assignments = []
            for release in ("19.0", "20.0"):
                url = f"{seq_base(release)}/PTHR{release}_{slug}"
                response = session.get(url, timeout=60)
                response.raise_for_status()
                index = parse_sequence_classification(response.text.splitlines())
                assignments.append(index.get(acc, "no entry"))
            writer.writerow([acc, slug, tree.ptn_of[node], tree.subfamily_of[node],
                             *assignments, "|".join(current[acc]) or "no cross-reference"])


if __name__ == "__main__":
    main()
