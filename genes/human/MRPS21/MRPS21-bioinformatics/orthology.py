"""Compare the pinned bS21m tree, Ensembl ape loci and UniProt subfamily assignments."""
import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR21109"
HUMAN_GENE = "ENSG00000266472"
APES = {"PANTR": "pan_troglodytes", "GORGO": "gorilla_gorilla"}


def ensembl(path, **params):
    response = requests.get("https://rest.ensembl.org" + path, params=params,
                            headers={"Accept": "application/json", "Content-Type": "application/json"}, timeout=45)
    response.raise_for_status()
    return response.json()


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    seq = {key.split("UniProtKB=")[-1]: val for key, val in release.sequences(FAMILY).items()}
    leaves = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
    human = leaves["P82921"]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    print("Ensembl data release", ", ".join(map(str, ensembl("/info/data")["releases"])))
    orthologs = {}
    for species in APES.values():
        records = ensembl("/homology/id/human/" + HUMAN_GENE, target_species=species,
                          type="orthologues", format="condensed", sequence="none")
        for record in records["data"][0]["homologies"]:
            orthologs[record["id"]] = record["type"]
            writer.writerow(["Ensembl Compara", HUMAN_GENE, species, record["type"], record["id"]])

    sf10_chimp = tree.leaf(leaves["A0A2I3TU65"]).gene_id.split(".")[0]
    sf10_pair = ensembl("/homology/id/pan_troglodytes/" + sf10_chimp, target_species="gorilla_gorilla",
                        type="orthologues", format="condensed", sequence="none")
    for homolog in sf10_pair["data"][0]["homologies"]:
        writer.writerow(["Ensembl Compara", sf10_chimp, "gorilla_gorilla", homolog["type"], homolog["id"]])

    response = requests.get("https://rest.uniprot.org/uniprotkb/search", params={
        "query": f"(xref:panther-{FAMILY}) AND ((organism_id:9598) OR (organism_id:9595) OR (organism_id:9606))",
        "fields": "accession,xref_panther", "format": "tsv", "size": 500}, timeout=45)
    response.raise_for_status()
    records = list(csv.DictReader(response.text.splitlines(), delimiter="\t"))
    if len(records) != int(response.headers["X-Total-Results"]):
        raise ValueError("Incomplete UniProt family search")
    live = {r["Entry"]: next(sf for sf in r["PANTHER"].split(";") if sf.startswith(FAMILY + ":SF")) for r in records}
    print("UniProt release", response.headers["X-UniProt-Release"])
    writer.writerow(["pinned accession", "organism", "PANTHER 19.0 subfamily", "current UniProt subfamily",
                     "residues", "Ensembl gene", "assembly and locus", "orthology to human", "MRCA with human in PANTHER 19.0"])
    for accession, node in sorted(leaves.items()):
        leaf = tree.leaf(node)
        if leaf.organism not in APES and accession != "P82921":
            continue
        gene = HUMAN_GENE if node == human else leaf.gene_id.split(".")[0]
        locus = ensembl("/lookup/id/" + gene)
        coords = f"{locus['assembly_name']} {locus['seq_region_name']}:{locus['start']}-{locus['end']}"
        mrca = tree.mrca(human, node)
        relation = "reference" if node == human else orthologs.get(gene, "absent from human orthologue list")
        writer.writerow([accession, leaf.organism, tree.subfamily_of[node], live[accession], len(seq[accession]),
                         gene, coords, relation, f"{tree.ptn_of[mrca]} {tree.nodes[mrca].event}"])
    for accession in ("P82920", "P58059", "B2RYT0"):
        node = leaves[accession]
        mrca = tree.mrca(human, node)
        print(f"PANTHER 19.0: {accession} ({tree.leaf(node).organism}) is in {tree.subfamily_of[node]}; "
              f"MRCA with P82921 is {tree.ptn_of[mrca]} ({tree.nodes[mrca].event}).")


if __name__ == "__main__":
    main()
