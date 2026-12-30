"""Write the locus and protein identity checks for the Friedlin TyrRS structure to stdout."""
import csv
import hashlib
import sys
import xml.etree.ElementTree as ET

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


http = requests.Session()
http.mount("https://", HTTPAdapter(max_retries=Retry(
    total=4, backoff_factor=1, status_forcelist=(429, 500, 502, 503, 504),
)))


def fetch(url, **params):
    response = http.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response


def protein_record(accession):
    response = fetch(
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
        db="protein", id=accession, rettype="gp", retmode="xml",
    )
    record = ET.fromstring(response.content).find(".//GBSeq")
    assert record.findtext("GBSeq_accession-version") == accession
    locus = record.findtext(".//GBQualifier[GBQualifier_name='locus_tag']/GBQualifier_value")
    sequence = record.findtext("GBSeq_sequence").upper()
    return record.findtext("GBSeq_definition"), locus, sequence, response.url


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["source", "record", "observation", "url"])
    gene = fetch("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi",
                 db="gene", id="5650341", retmode="json")
    g = gene.json()["result"]["5650341"]
    writer.writerow(["NCBI Gene", g["uid"], f'{g["name"]} | {g["description"]} | {g["organism"]["scientificname"]}', gene.url])

    seqs = {}
    for acc in ["XP_001687737.1", "CAG9571332.1", "AAZ11768.1"]:
        name, locus, sequence, url = protein_record(acc)
        seqs[acc] = sequence
        digest = hashlib.sha256(sequence.encode()).hexdigest()
        writer.writerow(["NCBI Protein", acc, f"{locus} | {name} | {len(sequence)} aa | sha256 {digest}", url])

    pdb = fetch("https://data.rcsb.org/rest/v1/core/polymer_entity/3P0H/1")
    entity = pdb.json()
    source = entity["rcsb_entity_source_organism"][0]
    gene_name = source["rcsb_gene_name"][0]["value"]
    chains = ",".join(entity["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"])
    sequence = entity["entity_poly"]["pdbx_seq_one_letter_code_can"]
    writer.writerow(["RCSB PDB", "3P0H entity 1",
                     f'{gene_name} | {source["scientific_name"]} | author chains {chains} | {len(sequence)} aa', pdb.url])
    for accession in ["XP_001687737.1", "CAG9571332.1"]:
        reference = seqs[accession]
        offset = sequence.index(reference)
        assert sequence[offset:] == reference
        writer.writerow(["Exact sequence comparison", accession,
                         f"3P0H entity 1 positions {offset + 1}-{len(sequence)} = {len(reference)}/{len(reference)} identical residues", pdb.url])

    archive = fetch("https://rest.uniprot.org/uniparc/search", query="XP_001687737.1",
                    fields="upi,accession,length", format="tsv")
    records = list(csv.DictReader(archive.text.splitlines(), delimiter="\t"))
    assert len(records) == 1
    record = records[0]
    writer.writerow(["UniParc", record["Entry"], record["UniProtKB"], archive.url])
    for version in record["UniProtKB"].split(";"):
        accession = version.strip().split(".")[0]
        entry = fetch(f"https://rest.uniprot.org/uniprotkb/{accession}.json")
        data = entry.json()
        writer.writerow(["UniProtKB", accession,
                         data.get("inactiveReason", {}).get("inactiveReasonType", data["entryType"]), entry.url])


if __name__ == "__main__":
    main()
