"""List IntAct experiments matching human KANSL1's imported binding rows.

Run from the gene's bioinformatics directory: python intact.py > intact.tsv
An archived PSI-MI TAB 2.7 response may be supplied with --mitab.
"""
import argparse
import csv
import io
import re
import sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ENDPOINT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier:Q7Z3B3"
FOCAL = "uniprotkb:Q7Z3B3"
DEFAULT_GOA = Path(__file__).resolve().parent.parent / "KANSL1-goa.tsv"


def intact_rows(filename):
    if filename:
        with filename.open() as stream:
            yield from csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        return
    first = 0
    while True:
        url = ENDPOINT + "?" + urlencode({"firstResult": first, "maxResults": 250, "format": "tab27"})
        request = Request(url, headers={"User-Agent": "ai-gene-review KANSL1 IntAct audit"})
        with urlopen(request, timeout=60) as response:
            page = list(csv.reader(io.TextIOWrapper(response, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
        yield from page
        if len(page) < 250:
            return
        first += len(page)


def query_pairs(goa):
    with goa.open() as stream:
        return {
            (row["WITH/FROM"].split(":", 1)[1], row["REFERENCE"].split(":", 1)[1])
            for row in csv.DictReader(stream, delimiter="\t")
            if row["GENE PRODUCT ID"] == "Q7Z3B3" and row["GO TERM"] == "GO:0005515"
            and row["TAXON ID"] == "9606" and row["GO EVIDENCE CODE"] == "IPI"
            and row["WITH/FROM"].startswith("UniProtKB:") and row["REFERENCE"].startswith("PMID:")
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--goa", type=Path, default=DEFAULT_GOA)
    parser.add_argument("--mitab", type=Path)
    args = parser.parse_args()
    pairs = query_pairs(args.goa)
    matches = {}
    for fields in intact_rows(args.mitab):
        if len(fields) < 15 or not all("taxid:9606(" in field for field in fields[9:11]):
            continue
        left, right = fields[:2]
        if FOCAL not in (left, right):
            continue
        partner = right if left == FOCAL else left
        if not partner.startswith("uniprotkb:"):
            continue
        partner = partner.split(":", 1)[1]
        for ref in fields[8].split("|"):
            key = (partner, ref.removeprefix("pubmed:"))
            if not ref.startswith("pubmed:") or key not in pairs:
                continue
            method = re.fullmatch(r'psi-mi:"(MI:\d+)"\((.+)\)', fields[6])
            interaction = next(x.split(":", 1)[1] for x in fields[13].split("|") if x.startswith("intact:"))
            label = f"{interaction} {method[1]} {method[2]}" if method else f"{interaction} {fields[6]}"
            matches.setdefault(key, set()).add(label)
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["focal", "partner", "reference", "experiments"])
    for (partner, pmid), values in sorted(matches.items(), key=lambda item: (int(item[0][1]), item[0][0])):
        out.writerow(["UniProtKB:Q7Z3B3", "UniProtKB:" + partner, "PMID:" + pmid, " | ".join(sorted(values))])


if __name__ == "__main__":
    main()
