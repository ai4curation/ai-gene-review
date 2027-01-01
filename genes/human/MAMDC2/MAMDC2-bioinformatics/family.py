"""Compare the release 19 PAINT tree with the UniProt PANTHER cross-references.

Run from the repository root after loading PANTHER 19 with just phylo-family.
Redirect stdout to family.tsv. The ZFIN join is through the gene in Danio rerio.
"""
from collections import Counter
from functools import reduce
import csv
import sys

import requests
from ai_gene_review.etl.panther_release import PantherRelease


FAMILY = "PTHR23282"
ACCESSIONS = ["Q7Z304", "Q6UXC1", "Q5VYJ5", "Q8NFP4", "Q7Z553",
              "Q0PMG2", "P60755", "P85171", "P60756"]


def main():
    tree = PantherRelease().tree(FAMILY)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["record", "identifier", "observation"])
    for accession in ACCESSIONS:
        leaf = tree.find_leaf("UniProtKB:" + accession)
        response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=40)
        response.raise_for_status()
        data = response.json()
        symbol = data["genes"][0]["geneName"]["value"]
        subfamilies = [row["id"] for row in data["uniProtKBCrossReferences"]
                       if row["database"] == "PANTHER" and ":SF" in row["id"]]
        writer.writerow(["member", accession, f"{symbol} | {tree.nodes[leaf].long_id} | "
                         f"PANTHER 19 tree {tree.subfamily_of[leaf]} {tree.ptn_of[leaf]} | "
                         f"UniProt {', '.join(subfamilies)} (entry version {data['entryAudit']['entryVersion']})"])
        domains = Counter(f.get("description", "").strip() for f in data.get("features", [])
                          if f["type"] in {"Domain", "Repeat", "Transmembrane", "Lipidation", "Signal"})
        writer.writerow(["features", accession, " | ".join(f"{name or 'signal peptide'} ({n})"
                                                            for name, n in sorted(domains.items()))])

    source = "https://www.alliancegenome.org/api/gene/ZFIN:ZDB-GENE-030616-360"
    response = requests.get(source, timeout=40)
    response.raise_for_status()
    gene = response.json()["gene"]
    assert gene["taxon"]["name"] == "Danio rerio"
    symbol = gene["geneSymbol"]["displayText"]
    fish, = [leaf for leaf in tree.leaves_below(tree.root)
             if tree.nodes[leaf].long_id.startswith(f"DANRE|Gene={symbol}|")]
    writer.writerow(["seed_gene", gene["primaryExternalId"], f"{symbol} | {tree.nodes[fish].long_id} | "
                     f"{tree.subfamily_of[fish]} {tree.ptn_of[fish]} | {source}"])

    def clade(label, node):
        counts = Counter(tree.subfamily_of[x] for x in tree.leaves_below(node))
        writer.writerow(["clade", label, f"{tree.ptn_of[node]} | " +
                         " | ".join(f"{sf}={n}" for sf, n in sorted(counts.items()))])

    donors = [tree.find_leaf("UniProtKB:" + a) for a in ACCESSIONS[-4:]] + [fish]
    clade("five neural seed genes", reduce(tree.mrca, donors))
    neural = tree.an_of["PTN001910632"]
    clade("neural gain", neural)
    for sf in ["SF123", "SF129", "SF137"]:
        group = [x for x in tree.leaves_below(neural) if tree.subfamily_of[x] == f"{FAMILY}:{sf}"]
        clade(sf + " common ancestor", reduce(tree.mrca, group))
    golgi = tree.an_of["PTN002760748"]
    clade("Golgi gain", golgi)
    for branch in tree.nodes[golgi].children:
        clade(tree.nodes[branch].taxon, branch)


if __name__ == "__main__":
    main()
