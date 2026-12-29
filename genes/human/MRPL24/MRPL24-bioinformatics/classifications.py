"""Compare the PANTHER 19.0 sequence classifications and UniProt cross-references for uL24 tree representatives."""

import argparse
from pathlib import Path
import requests
from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base

ORGANISMS = {
    "human": ["Q96A35"],
    "budding_yeast": ["P36534"],
    "arabidopsis": ["Q9LT09", "P92959"],
    "e_coli": ["P60624"],
    "green_algae": ["A0A2K3DJU3", "A8J9D9"],
    "spinach": ["P27683"],
    "synechocystis": ["P73309"],
    "canola": ["A0A078FZ63", "A0A078GUK1", "A0A078I1X5", "A0A078HYS7", "A0A078IVM9"],
    "bell_pepper": ["A0A1U8EMT5"],
    "potato": ["M1BP07"],
    "tobacco": ["A0A1S3Y0G2", "A0A1S3Y3M3", "A0A1S4ARQ0"],
    "e_campestris": ["M4EJQ1", "A0A397XJC9"],
    "yellow_monkey_flower": ["A0A022R0X7", "A0A022R448"],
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
            refs = sorted(
                {
                    x["id"]
                    for x in resp.json().get("uniProtKBCrossReferences", [])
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
                sep="\t",
                flush=True,
            )


if __name__ == "__main__":
    main()
