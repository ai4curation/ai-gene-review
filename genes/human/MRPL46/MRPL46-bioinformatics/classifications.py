"""Compare the PANTHER 19.0 sequence classifications and UniProt cross-references for mL46 tree representatives."""

import argparse
from pathlib import Path
import requests
from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base

ORGANISMS = {
    "human": ["Q9H2W6"],
    "budding_yeast": ["P36528"],
    "arabidopsis": ["Q8L7U3"],
    "t_brucei": ["Q57X87"],
    "e_campestris": ["M4CK32"],
    "canola": ["A0A078HZ62"],
    "bell_pepper": ["A0A2G2ZVY9"],
    "tobacco": ["A0A1S4C0C6"],
    "potato": ["M1D4K2"],
    "tomato": ["A0A3Q7I5Y0"],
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
