"""Extract gene-specific experimental records associated with PMID:28473536."""
import csv
import io
from pathlib import Path

import requests


def main():
    study = "PRJEB9797"
    ena = "https://www.ebi.ac.uk/ena/portal/api/search"
    parameters = {
        "result": "read_experiment",
        "query": f'study_accession="{study}" AND sample_alias="MESP2*"',
        "fields": "experiment_accession,run_accession,study_accession,sample_alias,sample_title",
        "format": "tsv",
        "limit": 1000,
    }
    request = requests.get(ena, params=parameters, timeout=60)
    request.raise_for_status()
    experiments = list(csv.DictReader(io.StringIO(request.text), delimiter="\t"))
    if not experiments:
        raise ValueError("No MESP2 samples found in the source study")
    records = []
    for exp in sorted(experiments, key=lambda e: e["experiment_accession"]):
        acc = exp["experiment_accession"]
        records.append([
            "ENA", study, acc, exp["run_accession"], exp["sample_alias"], exp["sample_title"],
            f"https://www.ebi.ac.uk/ena/browser/view/{acc}",
        ])

    url = "https://jaspar.elixir.no/api/v1/matrix/UN0131.1/"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    profile = response.json()
    records.append([
        "JASPAR", profile["source"], profile["matrix_id"], ",".join(profile["uniprot_ids"]),
        profile["name"], " | ".join([profile["species"][0]["name"], profile["type"], profile["collection"]]), url,
    ])
    with Path(__file__).with_name("binding-records.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(["source","study_or_pmid","record","run_or_protein","sample_or_gene","description","url"])
        writer.writerows(records)


if __name__ == "__main__":
    main()
