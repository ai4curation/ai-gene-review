# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML>=6"]
# ///
"""Verify the AT1 evidence files against the upstream PMC and UniProt resources."""

import hashlib
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

import yaml


HERE = Path(__file__).resolve().parent
PMC = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11557232.1/PMC11557232.1"
FEATURES = (
    "https://rest.uniprot.org/uniprotkb/stream?query=accession%3AA0A125YUW9"
    "&format=tsv&fields=accession,length,protein_existence,xref_interpro,ft_transmem"
)
RESULTS = {
    "ER": (16265, 16393),
    "fatty-acid-labelling": (22692, 23104),
    "fatty-acid-synthesis": (23106, 23202),
}


def verify_publication():
    with urlopen(PMC + ".json", timeout=40) as response:
        raw = response.read()
    assert raw == (HERE / "PMC11557232.1.json").read_bytes()
    metadata = json.loads(raw)
    assert (metadata["pmid"], metadata["version"]) == (39532149, 1)
    url = urlsplit(metadata["text_url"])
    etag = parse_qs(url.query)["md5"][0]
    for name, (first, last) in RESULTS.items():
        request = Request(PMC + ".txt", headers={
            "Range": f"bytes={first}-{last}",
            "If-Match": f'"{etag}"',
        })
        with urlopen(request, timeout=40) as response:
            assert response.status == 206
            interval = response.headers["Content-Range"].split("/")[0]
            assert interval == f"bytes {first}-{last}"
            assert response.read() == (HERE / f"PMC11557232.1-{name}.txt").read_bytes()


def verify_uniprot():
    record_path = HERE.parent / "AT1-record-evidence.yaml"
    record = yaml.safe_load(record_path.read_text())["unisave_records"][0]
    with urlopen(record["url"], timeout=40) as response:
        raw = response.read()
    assert hashlib.sha256(raw).hexdigest() == record["source_sha256"]
    lines = raw.decode().splitlines(keepends=True)
    excerpt = "".join(
        "".join(lines[first - 1:last]) for first, last in record["source_line_ranges"]
    )
    assert excerpt == record["record_text"]
    with urlopen(FEATURES, timeout=40) as response:
        assert response.read() == (HERE / "A0A125YUW9-features.tsv").read_bytes()


if __name__ == "__main__":
    verify_publication()
    verify_uniprot()
    print("Verified the PMC metadata and three Results responses, UniSave sections, and UniProt features.")
