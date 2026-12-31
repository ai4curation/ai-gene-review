"""Compare membrane architecture across the two root branches of PTHR21355.

From the repository root with the PANTHER 19 release cache available, run
python genes/human/LMBRD2/LMBRD2-bioinformatics/family.py > /tmp/family.tsv
and compare that output with the adjacent family.tsv. UniProt features can change
between releases; each matched protein carries its record version.
"""

import csv
import sys

import requests
from Bio.SeqUtils.ProtParamData import kd

from ai_gene_review.etl.panther_release import PantherRelease


FAMILY = "PTHR21355"


def hydrophobic_windows(sequence):
    """Count non-overlapping 19-residue windows with mean KD score >= 1.6.

    Starting after residue 30 avoids counting an N-terminal targeting peptide
    alone. Windows are a sequence cross-check, not assignments of TM helices.
    """
    width = 19
    start = 30
    hits = []
    while start + width <= len(sequence):
        window = sequence[start : start + width]
        if all(aa in kd for aa in window) and sum(kd[aa] for aa in window) >= width * 1.6:
            hits.append(f"{start + 1}-{start + width}")
            start += width
        else:
            start += 1
    return hits


def uniprot_records(accessions):
    records = {}
    releases = set()
    for offset in range(0, len(accessions), 50):
        response = requests.get(
            "https://rest.uniprot.org/uniprotkb/accessions",
            params={
                "accessions": ",".join(accessions[offset : offset + 50]),
                "format": "json",
                "fields": "accession,ft_transmem,version",
            },
            timeout=60,
        )
        response.raise_for_status()
        releases.add(response.headers["X-UniProt-Release"])
        for record in response.json()["results"]:
            records[record["primaryAccession"]] = record
    if len(releases) != 1:
        raise ValueError(f"UniProt release changed during extraction: {releases}")
    return releases.pop(), records


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    version, records = uniprot_records([tree.leaf(node).accession for node in leaves])
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["kind", "id", "evidence"])
    for branch in tree.nodes[tree.root].children:
        members = tree.leaves_below(branch)
        feature_counts = []
        window_counts = []
        for node in members:
            leaf = tree.leaf(node)
            windows = hydrophobic_windows(sequences[tree.nodes[node].long_id])
            window_counts.append(len(windows))
            record = records.get(leaf.accession)
            if record:
                spans = []
                for feature in record.get("features", []):
                    if feature["type"] == "Transmembrane":
                        loc = feature["location"]
                        spans.append(f"{loc['start']['value']}-{loc['end']['value']}")
                feature_counts.append(len(spans))
                evidence = f"UniProt {version} v{record['entryAudit']['entryVersion']} TM={','.join(spans) or 'none'}"
            else:
                evidence = f"No exact primary accession returned by UniProt {version}"
            out.writerow(["member", leaf.accession,
                          f"{tree.nodes[node].long_id} | {tree.ptn_of[node]} | {tree.subfamily_of[node]} | "
                          f"{evidence} | KD windows={','.join(windows) or 'none'}"])
        out.writerow(["root_branch", tree.ptn_of[branch],
                      f"{len(members)} members; {len(feature_counts)} exact UniProt {version} matches, "
                      f"{min(feature_counts)}-{max(feature_counts)} annotated transmembrane segments per match; "
                      f"{min(window_counts)}-{max(window_counts)} non-overlapping hydrophobic windows per "
                      "PANTHER 19.0 sequence."])


if __name__ == "__main__":
    main()
