# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Print the dated PA4005 graft lines used to compare GOA and PAINT provenance."""
import gzip
from urllib.request import urlopen


NODE = "PTN002325957"
RELEASES = (("19.0", "2026-01-05"), ("19.0", "2026-06-02"), ("20.0", "2026-12-15"))


def main():
    for version, date in RELEASES:
        url = (f"https://data.pantherdb.org/ftp/downloads/paint/{version}/{date}/"
               "PAINT_TreeGrafter_Annotations_TOTAL.txt.gz")
        with urlopen(url, timeout=90) as response, gzip.GzipFile(fileobj=response) as lines:
            matches = [line.decode().rstrip("\r\n") for line in lines
                       if line.rstrip(b"\r\n").rsplit(b"\t", 1)[-1] == NODE.encode()]
        if len(matches) != 1:
            raise ValueError(f"Expected one row for {NODE} in {url}, found {len(matches)}")
        print(f"PAINT {version} {date}\t{matches[0]}")


if __name__ == "__main__":
    main()
