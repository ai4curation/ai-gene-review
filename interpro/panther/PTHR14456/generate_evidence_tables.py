"""Regenerate the two IPPK evidence tables from the repository root."""
import csv
from collections import defaultdict
from pathlib import Path

import requests
from Bio import SwissProt

from ai_gene_review.etl.panther_release import PANTHER_RELEASE, PantherRelease, column_of_position, embed_row

FAMILY = "PTHR14456"
GENE_DIR = Path("genes/human/IPPK")
FAMILY_DIR = Path("interpro/panther") / FAMILY


def motif_rows():
    if PANTHER_RELEASE != "19.0":
        raise ValueError("This table uses the PANTHER 19.0 alignment")
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    leaves = [node for node in tree.nodes if tree.is_leaf(node)]
    human = next(node for node in leaves if tree.leaf(node).accession == "Q9H8X2")
    with (GENE_DIR / "IPPK-uniprot.txt").open() as source:
        sequence = SwissProt.read(source).sequence
    embedded = embed_row(alignment[human], sequence)
    positions = range(136, 141)
    columns = [column_of_position(embedded, pos) for pos in positions]
    if any(embedded[col] != (pos, True) for col, pos in zip(columns, positions)):
        raise ValueError("Human residues 136–140 do not align to the reference sequence")
    groups = defaultdict(list)
    for node in leaves:
        leaf = tree.leaf(node)
        motif = "".join(alignment[node][col] for col in columns)
        groups[tree.subfamily_of[node]].append((leaf.accession, leaf.organism, motif, tree.ptn_of[node]))
    yield ("subfamily", "leaves", "EXKPK", "gap_at_consensus_position", "different_complete_motif",
           "representative", "organism", "representative_motif", "leaf")
    for subfamily, records in sorted(groups.items()):
        conserved = gaps = 0
        for _, _, motif, _ in records:
            fixed = motif[0] + motif[2:]
            conserved += fixed == "EKPK"
            gaps += "-" in fixed
        sample = next((record for record in records if record[0] == "Q9H8X2"), records[0])
        yield (subfamily, len(records), conserved, gaps, len(records) - conserved - gaps, *sample)


def reactome_record(identifier):
    url = f"https://reactome.org/ContentService/data/query/{identifier}"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.json()


def catalyst_rows(query=reactome_record):
    yield ("reaction", "catalyst_activity_db_id", "physical_entity", "molecular_function")
    for event_id in ("R-HSA-1855176", "R-HSA-1855179"):
        event = query(event_id)
        for entry in sorted(event["catalystActivity"], key=lambda x: x["dbId"]):
            catalyst = query(entry["dbId"])
            yield (event_id, catalyst["dbId"], catalyst["physicalEntity"]["displayName"],
                   catalyst["activity"]["displayName"])


def write_table(path, rows):
    records = list(rows)
    with path.open("w", newline="") as output:
        csv.writer(output, delimiter="\t", lineterminator="\n").writerows(records)


if __name__ == "__main__":
    write_table(FAMILY_DIR / f"{FAMILY}-motif-comparison.tsv", motif_rows())
    write_table(GENE_DIR / "IPPK-reactome-catalysts.tsv", catalyst_rows())
