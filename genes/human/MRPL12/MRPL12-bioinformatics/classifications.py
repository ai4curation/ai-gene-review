"""Compare the PANTHER 19.0 sequence classifications and UniProt cross-references for bL12 tree representatives."""

import argparse
from pathlib import Path
import requests
from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base

ORGANISMS = {
    "Amborella": ["U5DEG8", "U5DGM9", "U5CZ17", "W1PBT0"],
    "arabidopsis": [
        "O81061",
        "O04527",
        "Q9M7T1",
        "P36211",
        "Q9SZF8",
        "P36212",
        "P36210",
    ],
    "leishmania": ["Q4QFX0"],
    "t_brucei": ["Q57X71"],
    "human": ["P52815"],
    "budding_yeast": ["P53163"],
    "e_coli": ["P0A7K2"],
    "e_campestris": ["M4E2S5"],
    "canola": ["A0A078GYC8", "A0A078IEH1", "A0A078G0I6", "A0A078I5M1", "A0A078JLP3"],
    "bell_pepper": ["A0A1U8GY39"],
    "millet": ["K3XME8"],
    "spinach": ["P02398"],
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
