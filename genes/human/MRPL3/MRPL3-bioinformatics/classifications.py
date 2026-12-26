"""Compare the PANTHER 19.0 sequence classifications and UniProt cross-references for uL3 tree representatives."""

import argparse
from pathlib import Path
import requests
from ai_gene_review.etl.panther_families import parse_sequence_classification, seq_base

ORGANISMS = {'human': ['P09001'],
 'budding_yeast': ['P31334'],
 'arabidopsis': ['Q9LRN8'],
 'e_coli': ['P60438'],
 'green_algae': ['A0A2K3E681', 'A8JE35'],
 'spinach': ['P82191'],
 'chimpanzee': ['A0A2I3RJH0', 'H2QND8'],
 'gorilla': ['A0A2I2YV34', 'G3SD27'],
 'canola': ['A0A078IC15'],
 'e_campestris': ['M4DXK8'],
 'thalassiosira': ['A0T0X2', 'B8C6P6'],
 'nematostella': ['A8DVQ6', 'A7SQV4'],
 't_brucei': ['Q580R4']}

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
