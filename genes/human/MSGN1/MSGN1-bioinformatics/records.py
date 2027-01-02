"""Fetch the gene-specific binding profile, mouse occupancy data and transfer mappings."""

import csv
import gzip
from pathlib import Path

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


def profile():
    url = "https://jaspar.elixir.no/api/v1/matrix/MA1524.1/"
    record = get(url).json()
    yield "JASPAR", " | ".join((
        record["matrix_id"], record["name"], record["species"][0]["name"],
        record["uniprot_ids"][0], record["type"], "PMID:" + record["source"],
    )), url


def chromatin():
    url = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE55263&targ=self&form=text&view=full"
    fields = {}
    for line in get(url).text.splitlines():
        if line.startswith("!Series_"):
            key, value = line.split(" = ", 1)
            fields[key.removeprefix("!Series_")] = value
    for key in ("title", "overall_design", "sample_organism", "pubmed_id"):
        yield "GSE55263", key + " | " + fields[key], url
    peak_url = fields["supplementary_file"].replace("ftp://", "https://")
    peaks = gzip.decompress(get(peak_url).content).decode().splitlines()
    for peak in peaks:
        chrom, start, end, name, score = peak.split("\t")
        if not (chrom.startswith("chr") and int(start) < int(end) and name and float(score) >= 0):
            raise ValueError(f"Unexpected peak format: {peak}")
    yield "GSE55263", f"FLAG-Msgn1 versus input | {len(peaks)} peak intervals", peak_url


def transfer():
    url = ("https://rest.ensembl.org/homology/id/human/ENSG00000151379?"
           "target_species=mus_musculus;type=orthologues;format=condensed;content-type=application/json")
    for result in get(url).json()["data"]:
        for homolog in result["homologies"]:
            yield "Compara", " | ".join((
                result["id"], homolog["type"], homolog["id"],
                homolog["protein_id"], homolog["species"],
            )), url
    base = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/"
    url = base + "GO:0001228/paths/GO:0045944?relations=is_a,part_of"
    for path in get(url).json()["results"]:
        for edge in path:
            yield "QuickGO", " | ".join((edge["child"], edge["relationship"], edge["parent"])), url
    url = base + "GO:0048342/ancestors?relations=is_a,part_of"
    ancestors = get(url).json()["results"][0]["ancestors"]
    yield "QuickGO", "GO:0048342 | is_a/part_of ancestors | " + ", ".join(sorted(ancestors)), url


if __name__ == "__main__":
    with Path(__file__).with_name("records.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "url"))
        writer.writerows((*profile(), *chromatin(), *transfer()))
