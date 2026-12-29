"""Extract current UniProt PANTHER assignments and the human MGAT2 site annotations."""

import csv
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ACCESSIONS = (
    "Q10469",
    "Q9FT88",
    "Q961U0",
    "E7FDN9",
    "A7RNZ8",
    "A4IG58",
    "Q566K5",
    "Q6NTL2",
    "A0A067DDF7",
    "A0A1U8AC64",
    "B7QA35",
    "B7QI47",
)
POSITIONS = {261, 374, 346, 347}


def main():
    session = requests.Session()
    session.mount(
        "https://",
        HTTPAdapter(
            max_retries=Retry(
                total=3, backoff_factor=1, status_forcelist=(429, 502, 503, 504)
            )
        ),
    )
    with Path(__file__).with_name("source-records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "field", "value", "source"))
        for accession in ACCESSIONS:
            url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
            response = session.get(url, timeout=25)
            response.raise_for_status()
            record = response.json()
            if record.get("entryType") == "Inactive":
                reason = record["inactiveReason"]
                writer.writerow(
                    (
                        accession,
                        "entry status",
                        reason["inactiveReasonType"]
                        + " | "
                        + reason.get("deletedReason", ""),
                        url,
                    )
                )
                continue
            for xref in record["uniProtKBCrossReferences"]:
                if xref["database"] == "PANTHER" and ":SF" in xref["id"]:
                    label = next(
                        p["value"]
                        for p in xref["properties"]
                        if p["key"] == "EntryName"
                    )
                    writer.writerow(
                        (accession, "PANTHER", xref["id"] + " | " + label, url)
                    )
            if accession != "Q10469":
                continue
            for feat in record["features"]:
                pos = feat["location"]["start"]["value"]
                if (
                    feat["type"] not in {"Binding site", "Mutagenesis"}
                    or pos not in POSITIONS
                ):
                    continue
                residue = record["sequence"]["value"][pos - 1]
                change = feat.get("alternativeSequence", {}).get(
                    "alternativeSequences", []
                )
                description = feat.get("ligand", {}).get("name") or feat.get(
                    "description", ""
                )
                evidence = ", ".join(
                    e["source"] + ":" + e["id"]
                    for e in feat.get("evidences", [])
                    if "source" in e
                )
                writer.writerow(
                    (
                        accession,
                        feat["type"],
                        f"{residue}{pos}{'/'.join(change)} | {description} | {evidence}",
                        url,
                    )
                )


if __name__ == "__main__":
    main()
