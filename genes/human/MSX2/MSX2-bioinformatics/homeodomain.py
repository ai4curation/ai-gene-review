"""Map the human homeodomain to the PANTHER 19.0 MSX alignment."""

import csv
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR24338"
HERE = Path(__file__).resolve().parent
# UniProt P35548 FT DNA_BIND, including the Boston craniosynostosis variant site.
START, END, PROLINE = 142, 201, 148


def alignment_records():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    rows = release.alignment(FAMILY)
    anchor, = [an for family, an in release.locate_accession("P35548") if family == FAMILY]
    embedding = embed_row(rows[anchor], release.sequences(FAMILY)[tree.nodes[anchor].long_id])
    columns = [column_of_position(embedding, pos) for pos in range(START, END + 1)]
    if any(col is None or not embedding[col][1] for col in columns):
        raise ValueError("The anchor positions no longer map unambiguously")
    domain = "".join(rows[anchor][col] for col in columns)
    if domain[PROLINE - START] != "P":
        raise ValueError("Unexpected MSX2 anchor residue")
    for an in sorted(tree.leaves_below(tree.root), key=lambda leaf: tree.ptn_of[leaf]):
        member = tree.leaf(an)
        segment = "".join(rows[an][col] for col in columns)
        covered = sum(aa not in "-X" for aa in segment)
        identical = sum(a == b for a, b in zip(domain, segment))
        yield (tree.ptn_of[an], member.accession, member.organism, tree.subfamily_of[an],
               covered, identical, segment[PROLINE - START], segment)


def uniprot_evidence(accessions):
    for accession in accessions:
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        record = response.json()
        fields = []
        for feature in record.get("features", []):
            if feature["type"] == "DNA binding" and feature.get("description") == "Homeobox":
                loc = feature["location"]
                fields.append(f"{loc['start']['value']}..{loc['end']['value']}")
        xrefs = record.get("uniProtKBCrossReferences", [])
        families = sorted(ref["id"] for ref in xrefs if ref["database"] == "PANTHER")
        pfam = sorted(ref["id"] for ref in xrefs if ref["database"] == "Pfam")
        yield (accession, record["organism"]["scientificName"], ",".join(families),
               ",".join(pfam) or "none", ",".join(fields) or "none", url)


def write_table(name, header, rows):
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)


if __name__ == "__main__":
    write_table("homeodomain.tsv", "node accession organism subfamily covered identical residue_at_P148 aligned_homeodomain",
                alignment_records())
    # Inspect the gapped models and the two ape SF13 copies independently of the alignment.
    write_table("homeodomain-records.tsv", "accession organism PANTHER Pfam FT_DNA_BIND_Homeobox source",
                uniprot_evidence(("E9I0X0", "F7CDE7", "A0A2I3S798", "A0A2I2Y8F6", "Q03372", "Q09604")))
