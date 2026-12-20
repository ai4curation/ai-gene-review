"""Print the four transporter rows of Thompson et al. (2019), Table S1."""
import csv
import hashlib
from io import StringIO
from urllib.request import urlopen

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6509195.1/mBio.02577-18-st001.csv"
SHA256 = "b4718373fdcd6637de7a25eee4a17aedd47c1ad1a07262b1502e2cb0c4d2a0e5"
LOCI = {"PP_3593", "PP_3594", "PP_3595", "PP_3597"}


def main():
    with urlopen(URL, timeout=30) as stream:
        data = stream.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("The published table differs from the reviewed version.")
    for row in csv.DictReader(StringIO(data.decode())):
        if row["gene"] in LOCI:
            print(row["gene"], *(row[k] for k in ("D-Lysine", "L-Lysine", "5-AVA", "Glucose")), sep=" | ")


if __name__ == "__main__":
    main()
