"""Inspect PTHR11362 assignments, PAINT gain descendants and PEBP alignment sites in release 19."""

import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    embed_row,
    column_of_position,
)

family = "PTHR11362"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
msa = release.alignment(family)
sequences = {k.split("UniProtKB=")[-1]: v for k, v in release.sequences(family).items()}
leaves = tree.leaves_below(tree.root)
by_accession = {tree.leaf(k).accession: k for k in leaves}
print(
    "family",
    family,
    len(leaves),
    len({tree.leaf(k).organism for k in leaves}),
    len({tree.subfamily_of[k] for k in leaves}),
    len(next(iter(msa.values()))),
    sep="\t",
)
for ac in ("Q96DV4", "P30086", "Q96S96", "Q9XFK7"):
    node = by_accession[ac]
    sf = tree.subfamily_of[node]
    count = sum(tree.subfamily_of[k] == sf for k in leaves)
    print(
        "subfamily",
        ac,
        tree.leaf(node).organism,
        tree.ptn_of[node],
        sf,
        count,
        sep="\t",
    )
paint = Path(__file__).with_name(family + "-paint.tsv")
with paint.open() as stream:
    gains = sorted({row["node"] for row in csv.DictReader(stream, delimiter="\t")})
for ptn in gains:
    desc = tree.leaves_below(tree.an_of[ptn])
    groups = Counter(tree.subfamily_of[k] for k in desc)
    print(
        "gain",
        ptn,
        len(desc),
        *[f"{k}={n}" for k, n in sorted(groups.items())],
        sep="\t",
    )
    for k in desc:
        leaf = tree.leaf(k)
        if leaf.organism in {
            "YEAST",
            "HUMAN",
            "MAIZE",
            "RAT",
            "ARATH",
            "ORYSJ",
            "DANRE",
        }:
            print(
                "member",
                ptn,
                tree.ptn_of[k],
                leaf.organism,
                leaf.accession,
                leaf.gene_id,
                tree.subfamily_of[k],
                sep="\t",
            )
for ac, positions in {"Q96DV4": [27, 59], "P93003": [88], "Q9SXZ2": [85]}.items():
    node = by_accession[ac]
    embedding = embed_row(msa[node], sequences[ac])
    for pos in positions:
        col = column_of_position(embedding, pos)
        if col is None:
            print("outside alignment", ac, pos, sequences[ac][pos - 1], sep="\t")
            continue
        sf = tree.subfamily_of[node]
        counts = Counter(msa[k][col] for k in leaves if tree.subfamily_of[k] == sf)
        print(
            "site",
            ac,
            pos,
            sequences[ac][pos - 1],
            "column",
            col + 1,
            sf,
            *[f"{aa}={n}" for aa, n in sorted(counts.items())],
            sep="\t",
        )
        print(
            "BFT at aligned site",
            "Q9FIT4",
            col + 1,
            msa[by_accession["Q9FIT4"]][col],
            sep="\t",
        )
