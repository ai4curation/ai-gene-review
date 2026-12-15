"""Check the AT1 publication excerpts and UniSave evidence against their public sources."""

import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

import yaml


GENE = Path(__file__).resolve().parent
ROOT = GENE.parents[2]
PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
PMID = "39532149"
PMCID = "11557232"


def fetch(url):
    with urlopen(url, timeout=40) as response:
        return response.read()


def verify_publication():
    cache = (ROOT / "publications" / f"PMID_{PMID}.md").read_text()
    metadata = yaml.safe_load(cache.split("---", 2)[1])
    summary = json.loads(fetch(f"{PUBMED}/esummary.fcgi?db=pubmed&id={PMID}&retmode=json"))
    pub = summary["result"][PMID]
    identifiers = {entry["idtype"]: entry["value"] for entry in pub["articleids"]}
    assert metadata["pmid"] == PMID and metadata["title"] == pub["title"]
    assert metadata["doi"] == identifiers["doi"] and metadata["pmcid"] == identifiers["pmc"]

    article = ElementTree.fromstring(fetch(f"{PUBMED}/efetch.fcgi?db=pmc&id={PMCID}&retmode=xml"))
    assert article.findtext(".//article-meta/article-id[@pub-id-type='pmid']") == PMID
    normalized = " ".join(cache.split())
    for section, paragraph, sentence in (("s2-1", 2, 7), ("s2-4", 1, 8)):
        node = article.find(f".//sec[@id='{section}']/p[{paragraph}]")
        assert node is not None, section
        text = " ".join("".join(node.itertext()).split())
        excerpt = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)[sentence - 1]
        assert excerpt in normalized, f"{section}, paragraph {paragraph}, sentence {sentence}"


def verify_unisave():
    evidence = yaml.safe_load((GENE / "AT1-record-evidence.yaml").read_text())
    record = evidence["unisave_records"][0]
    raw = fetch(record["url"])
    assert hashlib.sha256(raw).hexdigest() == record["source_sha256"]
    lines = raw.decode().splitlines(keepends=True)
    excerpt = "".join(
        "".join(lines[first - 1:last]) for first, last in record["source_line_ranges"]
    )
    assert excerpt == record["record_text"]


if __name__ == "__main__":
    verify_publication()
    verify_unisave()
    print("Verified PubMed identifiers and title, both PMC Results excerpts, and the UniSave digest and lines.")
