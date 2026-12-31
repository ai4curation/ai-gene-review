"""Retrieve the GO mappings, mouse ortholog identifiers and matched IntAct observations."""
import csv
import io
import sys
import requests

session = requests.Session()
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
def get(url):
    result = session.get(url, timeout=40)
    result.raise_for_status()
    return result

for source, filename, key in (
    ("EC2GO", "ec2go", "EC:3.4.17.17 "),
    ("UniProtSL2GO", "uniprotkb_sl2go", "UniProtKB-SubCell:SL-0090 "),
):
    lines = get(f"https://current.geneontology.org/ontology/external2go/{filename}").text.splitlines()
    hits = [line for line in lines if line.startswith(key)]
    if not hits:
        raise ValueError(f"Missing {key} in {filename}")
    for hit in sorted(hits):
        out.writerow([source, hit])
record = get("https://rest.uniprot.org/uniprotkb/Q810A5.json").json()
for ref in record["uniProtKBCrossReferences"]:
    if ref["database"] in ("MGI", "Ensembl"):
        fields = [v["value"] for v in ref.get("properties", [])]
        out.writerow(["UniProtKB", record["primaryAccession"], ref["database"], ref["id"], *fields])
url = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id:Q68EN5%20AND%20id:Q8NAP8?format=tab27"
matches = []
for row in csv.reader(io.StringIO(get(url).text), delimiter="\t"):
    if set(row[:2]) == {"uniprotkb:Q68EN5", "uniprotkb:Q8NAP8"} and "pubmed:32296183" in row[8].split("|"):
        matches.append(["IntAct", row[0], row[1], row[6], "PMID:32296183", row[13]])
if not matches:
    raise ValueError("No matched MATCAP1 and ZBTB8B observations")
out.writerows(sorted(matches))
