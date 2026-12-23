"""Extract the transporter rows and check the locus tags printed in the Results."""
import csv
import hashlib
import sys
from io import StringIO
from urllib.request import urlopen

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6509195.1/mBio.02577-18-st001.csv"
SHA256 = "b4718373fdcd6637de7a25eee4a17aedd47c1ad1a07262b1502e2cb0c4d2a0e5"
LOCI = {"PP_3394", "PP_3395", "PP_3593", "PP_3594", "PP_3595", "PP_3597"}


def main():
    with urlopen(URL, timeout=30) as stream:
        data = stream.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("The published table differs from the reviewed version.")
    rows = csv.reader(StringIO(data.decode()))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(next(rows))
    found = set()
    for row in rows:
        if row[0] in LOCI:
            writer.writerow(row)
            found.add(row[0])
    for locus in sorted(LOCI - found):
        print(f"{locus} has no entry in Table S1.", file=sys.stderr)


if __name__ == "__main__":
    main()
