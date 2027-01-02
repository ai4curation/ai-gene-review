"""Extract the GO crosswalk lines cited in the human Mesp family reviews."""

from pathlib import Path

import requests

SOURCES = {
    "interpro2go": {"InterPro:IPR011598", "InterPro:IPR036638", "InterPro:IPR040259"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0191"},
}


def main():
    rows = ["source\tmapping\turl"]
    for table, identifiers in SOURCES.items():
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        found = set()
        for line in response.text.splitlines():
            identifier = line.partition(" ")[0]
            if identifier in identifiers:
                rows.append(f"{table}\t{line}\t{url}")
                found.add(identifier)
        if found != identifiers:
            raise ValueError(f"Missing {table} mappings for {identifiers - found}")
    Path(__file__).with_name("mappings.tsv").write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
