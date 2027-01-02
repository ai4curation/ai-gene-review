"""Rebuild the compact BRAF IntAct evidence table on standard output."""
import csv
import hashlib
import io
from pathlib import Path
import sys
import urllib.request

URL = ("https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/"
       "search/query/id:P15056?format=tab27&firstResult=0&maxResults=2000")


def extract(data, goa):
    """Match exact PMID and single partner against either MITAB orientation."""
    keys = {(r["REFERENCE"], r["WITH/FROM"]) for r in csv.DictReader(goa, delimiter="\t")
            if r["GO EVIDENCE CODE"] == "IPI"}
    rows = list(csv.reader(io.StringIO(data.decode()), delimiter="\t", quoting=csv.QUOTE_NONE))
    if len(rows) >= 2000:
        raise ValueError("Result cap reached. Paginate before using this release.")
    for row in rows:
        if row[0].startswith("#"):
            continue
        left, right = (field.split(":")[-1] for field in row[:2])
        if "P15056" not in (left, right):
            continue
        partner = right if left == "P15056" else left
        for ref in row[8].split("|"):
            if not ref.startswith("pubmed:"):
                continue
            pmid = "PMID:" + ref.split(":")[1]
            if (pmid, "UniProtKB:" + partner) in keys:
                yield pmid, partner, row[13], row[6], row[11], row[35]


if __name__ == "__main__":
    with urllib.request.urlopen(URL, timeout=60) as response:
        data = response.read()
    print(hashlib.sha256(data).hexdigest(), file=sys.stderr)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["reference", "partner", "interaction", "method", "type", "negative"])
    with (Path(__file__).resolve().parents[1] / "BRAF-goa.tsv").open() as source:
        writer.writerows(sorted(extract(data, source)))
