"""Map human MCPH1 sites onto the PANTHER 19.0 profile and identify experimental proteins."""
import csv
from collections import Counter
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR14625"
ANCHOR = "Q8NEM0"
SITES = {27: "T", 75: "W"}
EXPERIMENTAL_PROTEINS = ("Q8NEM0", "Q7TT79", "E1JH39", "Q4Q8S5", "Q38G07")


def alignment_rows():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    seqs = release.sequences(FAMILY)
    all_leaves = set(tree.leaves_below(tree.root))
    human = next(n for n in all_leaves if tree.leaf(n).accession == ANCHOR)
    embedded = embed_row(msa[human], seqs[tree.nodes[human].long_id])
    columns = {}
    for pos, aa in SITES.items():
        col = column_of_position(embedded, pos)
        if col is None or msa[human][col] != aa:
            raise ValueError(f"Human {aa}{pos} is absent from the release profile")
        columns[pos] = col
        yield "profile column (1-based)", f"{aa}{pos}", str(col + 1)
    bilateria = set(tree.leaves_below(tree.an_of["PTN000379069"]))
    unikonts = set(tree.leaves_below(tree.an_of["PTN001427817"]))
    bikonts = set(tree.leaves_below(tree.an_of["PTN007640643"]))
    groups = {"Bilateria": bilateria, "other Unikonts": unikonts - bilateria, "Bikonts": bikonts}
    for group, members in groups.items():
        values = [f"{len(members)} leaves"]
        for pos, col in columns.items():
            counts = Counter(msa[n][col] for n in members)
            values.append(f"{SITES[pos]}{pos}=" + ",".join(f"{aa}:{counts[aa]}" for aa in sorted(counts)))
        yield "profile residues", group, " | ".join(values)
    for n in sorted(all_leaves, key=lambda n: tree.leaf(n).accession):
        leaf = tree.leaf(n)
        group = next(name for name, members in groups.items() if n in members)
        values = [leaf.organism, group, tree.ptn_of[n], tree.subfamily_of[n]]
        values += [f"{pos}:{msa[n][col]}" for pos, col in columns.items()]
        yield "PANTHER leaf", leaf.accession, " | ".join(values)


def protein_rows():
    for acc in EXPERIMENTAL_PROTEINS:
        response = requests.get(f"https://rest.uniprot.org/uniprotkb/{acc}.json", timeout=60)
        response.raise_for_status()
        record = response.json()
        xrefs = record["uniProtKBCrossReferences"]
        families = [r["id"] for r in xrefs if r["database"] == "PANTHER" and ":SF" in r["id"]]
        names = []
        for gene in record.get("genes", []):
            if "geneName" in gene:
                names.append(gene["geneName"]["value"])
            for field in ("synonyms", "orderedLocusNames", "orfNames"):
                names.extend(g["value"] for g in gene.get(field, []))
        yield "UniProtKB", acc, " | ".join([record["organism"]["scientificName"], ", ".join(names), ", ".join(families)])


if __name__ == "__main__":
    rows = list(alignment_rows()) + list(protein_rows())
    with Path(__file__).with_name("family.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "identifier", "observation"))
        writer.writerows(rows)
