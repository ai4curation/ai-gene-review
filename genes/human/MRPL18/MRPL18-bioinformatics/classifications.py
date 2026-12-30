"""Compare the PANTHER 19.0 sequence classifications and UniProt cross-references for uL18 tree representatives."""

import argparse
from pathlib import Path
import requests
from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base

ORGANISMS = {
    "human": ["Q9H0U6"],
    "e_coli": ["P0C018"],
    "arabidopsis": [
        "Q9SX68",
        "F4HXR7",
        "Q8LDK5",
        "Q9LJA1",
        "F4HUG8",
        "O22846",
        "Q9LJX6",
        "Q9LXH3",
    ],
    "soybean": ["A0A0R0HPU6"],
    "canola": ["A0A078GEX5", "A0A078GW47", "A0A078G6D6"],
    "millet": ["K4AGU7"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path)
    directory = parser.parse_args().cache_dir
    for species, accessions in ORGANISMS.items():
        name = "PTHR19.0_" + species
        dest = directory / name if directory else None
        if dest and dest.exists():
            text = dest.read_text()
        else:
            url = seq_base("19.0") + "/" + name
            resp = requests.get(url, timeout=90)
            resp.raise_for_status()
            text = resp.text
            if dest:
                dest.write_text(text)
        table = parse_sequence_classification(text.splitlines())
        for acc in accessions:
            resp = requests.get(
                f"https://rest.uniprot.org/uniprotkb/{acc}.json", timeout=35
            )
            resp.raise_for_status()
            record = resp.json()
            gene_names = [
                item["value"]
                for gene in record.get("genes", [])
                for key in ("geneName", "orderedLocusNames", "orfNames")
                for item in (
                    [gene[key]]
                    if key == "geneName" and key in gene
                    else gene.get(key, [])
                )
            ]
            refs = sorted(
                {
                    x["id"]
                    for x in record.get("uniProtKBCrossReferences", [])
                    if x["database"] == "PANTHER"
                }
            )
            print(
                name,
                acc,
                "PANTHER classification",
                table.get(acc, "absent"),
                "UniProt PANTHER",
                "|".join(refs) or "absent",
                "UniProt gene/locus",
                "|".join(gene_names) or "unspecified",
                sep="\t",
                flush=True,
            )


if __name__ == "__main__":
    main()
