"""Build interpro/panther/PTHR33395/PTHR33395-entries.csv from the PANTHER 19.0 tree.

PTHR33395 has no Swiss-Prot members, so InterPro's reviewed-member list is empty and
`just fetch-panther-paint` has no entries to read. This lists the leaves of the family's
reference tree instead, from the local release cache (`just fetch-panther-release`),
with name, organism, gene, length and AlphaFold DB presence from the UniProt REST API.

Usage:
    uv run python projects/TRANSPOSON_DERIVED_ANNOTATIONS/scripts/build_pthr33395_entries.py \
        -o interpro/panther/PTHR33395/PTHR33395-entries.csv
"""

from __future__ import annotations

import argparse
import csv
import io
import sqlite3
import urllib.parse
import urllib.request
from pathlib import Path

FAMILY = "PTHR33395"
DEFAULT_DB = Path(".cache/panther_release/PANTHER19.0.sqlite")
SUBFAMILY_NAMES = {  # official names, as in interpro/panther/panther.obo
    "PTHR33395:SF21": "PERICARDIN",
    "PTHR33395:SF22": "REVERSE TRANSCRIPTASE DOMAIN-CONTAINING PROTEIN",
}
FIELDS = "accession,protein_name,organism_id,organism_name,gene_primary,length,xref_alphafolddb"


def uniprot_info(accessions: list[str]) -> dict[str, dict]:
    info: dict[str, dict] = {}
    for i in range(0, len(accessions), 100):
        query = " OR ".join(f"accession:{a}" for a in accessions[i:i + 100])
        url = ("https://rest.uniprot.org/uniprotkb/search?format=tsv&size=500&fields="
               + FIELDS + "&query=" + urllib.parse.quote(query))
        with urllib.request.urlopen(url) as resp:
            text = resp.read().decode()
        for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
            info[row["Entry"]] = row
    return info


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--db", type=Path, default=DEFAULT_DB)
    args = ap.parse_args(argv)

    con = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    an_sub = dict(con.execute("select an, subfamily from node where family=?", (FAMILY,)))
    leaves = con.execute("select accession, an from leaf where family=?", (FAMILY,)).fetchall()
    info = uniprot_info([a for a, _ in leaves])
    print(f"{len(leaves)} tree leaves; {len(info)} resolved in UniProt")

    with args.output.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "name", "entry_type", "source_tax_id", "source_tax_name",
                    "full_tax_name", "gene", "length", "subfamily", "subfamily_name",
                    "in_alphafold"])
        for acc, an in sorted(leaves):
            r = info.get(acc, {})
            org = r.get("Organism", "")
            sub = an_sub.get(an, "")
            w.writerow([acc, r.get("Protein names", ""), "protein", r.get("Organism (ID)", ""),
                        org.split(" (")[0], org, r.get("Gene Names (primary)", ""),
                        r.get("Length", ""), sub, SUBFAMILY_NAMES.get(sub, ""),
                        bool(r.get("AlphaFoldDB", ""))])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
