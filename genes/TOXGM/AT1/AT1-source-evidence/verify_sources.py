# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML>=6"]
# ///
"""Verify the AT1 evidence files against the upstream UniProt resources."""

import hashlib
from pathlib import Path
from urllib.request import urlopen

import yaml


HERE = Path(__file__).resolve().parent
FEATURES = (
    "https://rest.uniprot.org/uniprotkb/stream?query=accession%3AA0A125YUW9"
    "&format=tsv&fields=accession,length,protein_existence,xref_interpro,ft_transmem"
)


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
    verify_uniprot()
    print("Verified the archived UniSave sections and the UniProt feature export.")
