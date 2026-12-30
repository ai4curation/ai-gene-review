"""Compare the RH precursor and deposited RH ENR chains with the local ME49 record."""
import json
from pathlib import Path
from urllib.request import urlopen


def sequence(record):
    lines = record.split("CRC64;\n", 1)[1].split("//", 1)[0].split()
    return "".join(lines)


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return response.read().decode()


def main():
    folder = Path(__file__).resolve().parent.parent
    me49 = sequence((folder / "ENR-uniprot.txt").read_text())
    rh = sequence(fetch("https://rest.uniprot.org/uniprotkb/Q6UCJ9.txt"))
    print(f"RH Q6UCJ9 and ME49 A0A125YZR0: {len(rh)} and {len(me49)} residues, identical: {me49 == rh}.")
    for entry in ("2o2s", "2o50"):
        entities = json.loads(fetch("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/" + entry))[entry]
        for entity in entities:
            if entity["molecule_type"] != "polypeptide(L)":
                continue
            chain = entity["sequence"]
            if me49.count(chain) != 1:
                raise ValueError(f"{entry}: no unique exact match")
            first = me49.index(chain) + 1
            source = entity["source"][0]
            print(f"{entry.upper()} chains {','.join(entity['in_chains'])}: {len(chain)} residues match "
                  f"ME49 {first}–{first + len(chain) - 1} exactly. "
                  f"Source: {source['organism_scientific_name']}. Host: {source['expression_host_scientific_name']}.")


if __name__ == "__main__":
    main()
