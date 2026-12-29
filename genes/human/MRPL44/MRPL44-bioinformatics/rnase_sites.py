"""Map the catalytic and metal-binding positions of E. coli RNase III to mitochondrial mL44."""

import csv
import sys

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


FAMILY = "PTHR11207"
ANCHOR = "P0A7Y0"
TARGETS = (ANCHOR, "Q9H9J2", "P36516")


def main():
    response = requests.get(f"https://rest.uniprot.org/uniprotkb/{ANCHOR}.json", timeout=60)
    response.raise_for_status()
    anchor = response.json()
    release = PantherRelease()
    tree = release.tree(FAMILY)
    rows = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    nodes = {acc: tree.find_leaf("UniProtKB:" + acc) for acc in TARGETS}
    maps = {acc: embed_row(rows[n], sequences[tree.nodes[n].long_id]) for acc, n in nodes.items()}
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("anchor", "UniProt_feature", "ligand", "anchor_site", "anchor_ECO", "PANTHER19_column",
                     "member", "member_subfamily", "aligned_residue", "residue_mapping"))
    for feature in anchor["features"]:
        kind = feature["type"]
        ligand = feature.get("ligand", {}).get("name", "")
        if kind != "Active site" and (kind != "Binding site" or ligand != "Mg(2+)"):
            continue
        location = feature["location"]
        pos = location["start"]["value"]
        if location["end"]["value"] != pos:
            raise ValueError("Expected a single-residue site")
        anchor_aa = anchor["sequence"]["value"][pos - 1]
        col = column_of_position(maps[ANCHOR], pos)
        if col is None or not maps[ANCHOR][col][1] or rows[nodes[ANCHOR]][col] != anchor_aa:
            raise ValueError(f"Anchor site {anchor_aa}{pos} does not map uniquely")
        eco = "|".join(sorted({e["evidenceCode"] for e in feature.get("evidences", [])}))
        for acc in TARGETS:
            n = nodes[acc]
            entry = maps[acc][col]
            aa = rows[n][col]
            if entry is None or not aa.isalpha():
                site, status = "gap", "unmapped"
            else:
                site = f"{aa}{entry[0]}"
                status = "unique" if entry[1] else "ambiguous"
            writer.writerow((ANCHOR, kind, ligand or ".", f"{anchor_aa}{pos}", eco, col + 1,
                             acc, tree.subfamily_of[n], site, status))


if __name__ == "__main__":
    main()
