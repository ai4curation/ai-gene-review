"""Compare UniProt membrane features and orthology in the PANTHER 19.0 release."""
import csv
import hashlib
from collections import defaultdict
from functools import reduce
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR21590"
HERE = Path(__file__).resolve().parent


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    rows = []
    spans = []
    for accession, start, end in (("Q9HCM3", 998, 1018), ("Q9HCM3", 1299, 1319), ("Q6ZVL6", 1180, 1200)):
        leaf = tree.find_leaf("UniProtKB:" + accession)
        mapping = embed_row(alignment[leaf], sequences[tree.nodes[leaf].long_id])
        cols = [column_of_position(mapping, i) for i in range(start, end + 1)]
        if None in cols or cols != list(range(cols[0], cols[-1] + 1)):
            raise ValueError(f"Could not map the complete {accession} {start}-{end} feature")
        spans.append(cols)
        rows.append(("UniProt feature", accession, f"{start}-{end} | release alignment columns {cols[0]+1}-{cols[-1]+1}"))
    if spans[1] != spans[2]:
        raise ValueError("The annotated C-terminal helices no longer align")

    group_leaves = defaultdict(list)
    counts = defaultdict(list)
    for leaf in leaves:
        member = tree.leaf(leaf)
        sf = tree.subfamily_of[leaf]
        group_leaves[sf].append(leaf)
        first, shared = ["".join(alignment[leaf][i] for i in cols) for cols in spans[:2]]
        hydro = sum(aa in "ACFILMVWY" for aa in shared)
        counts[sf].append(hydro)
        rows.append(("release member", member.accession, f"{member.organism} | {sf} | {tree.ptn_of[leaf]} | first window {first} | shared window {shared} | hydrophobic {hydro}/21"))
    rows.append(("root", tree.ptn_of[tree.root], f"{tree.nodes[tree.root].taxon} | {len(leaves)} sequences | {len(group_leaves)} subfamilies"))
    for sf, members in sorted(group_leaves.items()):
        node = reduce(tree.mrca, members)
        rows.append(("subfamily", sf, f"{len(members)} assigned sequences | MRCA {tree.ptn_of[node]} | {tree.nodes[node].taxon} | {len(tree.leaves_below(node))} descendants | shared window hydrophobic residues {min(counts[sf])}-{max(counts[sf])}/21"))
    for a,b in (("Q9HCM3", "Q68FD9"), ("Q9HCM3", "Q6ZVL6")):
        node = tree.mrca(tree.find_leaf("UniProtKB:" + a), tree.find_leaf("UniProtKB:" + b))
        rows.append(("pair MRCA", a + "/" + b, f"{tree.ptn_of[node]} | {tree.nodes[node].event} | {tree.nodes[node].taxon or 'taxon unspecified'} | {len(tree.leaves_below(node))} descendants"))
    gaf_path = Path(".cache/panther/paint-19.0-2026-08-28/IBD.gaf")
    gaf = gaf_path.read_bytes()
    ids = set(tree.ptn_of.values())
    gains = sum(1 for line in gaf.decode().splitlines() if not line.startswith("!")
                and len(fields := line.split("\t")) > 6 and fields[1] in ids and fields[6] == "IBD")
    rows.append(("PAINT 19.0", FAMILY, f"{len(ids)} PTN identifiers | {gains} IBD records | IBD.gaf SHA256 {hashlib.sha256(gaf).hexdigest()}"))

    # Inspect the current sequence record for the release member with the weakest aligned window.
    accession = "A0A7M7T0R6"
    response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=30)
    response.raise_for_status()
    entry = response.json()
    leaf = tree.find_leaf("UniProtKB:" + accession)
    sequence = sequences[tree.nodes[leaf].long_id]
    if sequence != entry["sequence"]["value"]:
        raise ValueError(f"{accession} differs from the sequence in the PANTHER release")
    mapping = embed_row(alignment[leaf], sequence)
    for feature in entry["features"]:
        if feature["type"] == "Transmembrane":
            location = feature["location"]
            start, end = (location[key]["value"] for key in ("start", "end"))
            columns = [column_of_position(mapping, pos) for pos in (start, end)]
            if None in columns:
                raise ValueError(f"The endpoints of {accession} {start}-{end} are absent from the alignment")
            rows.append(("UniProt feature", accession, f"sequence version {entry['entryAudit']['sequenceVersion']} | transmembrane {start}-{end} | {sequence[start-1:end]} | {entry['proteinExistence']} | release sequence identical | alignment endpoint columns {columns[0]+1}-{columns[1]+1}"))
    with (HERE / "family.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "identifier", "result"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
