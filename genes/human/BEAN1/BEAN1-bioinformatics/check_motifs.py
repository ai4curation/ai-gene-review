"""Report aligned PY motifs from the PANTHER 19.0 BEAN1 reference tree."""

import re

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def main():
    release = PantherRelease(DEFAULT_DB)
    family = "PTHR36464"
    alignment = release.alignment(family)
    tree = release.tree(family)
    accessions = {
        tree.nodes[key].long_id.split("=")[-1]: key for key in alignment
    }
    human = accessions["Q3B7T3"]
    mouse = accessions["Q9EQG5"]
    ancestral_node = tree.mrca(human, mouse)
    ancestor = tree.nodes[ancestral_node]
    columns = [alignment[human].index(motif) for motif in ("PPGY", "PPPY")]
    print(
        f"PANTHER 19.0 | {family} | root {tree.ptn_of[tree.root]} "
        f"({tree.nodes[tree.root].taxon}) | {len(alignment)} reference leaves"
    )
    print(f"Human–mouse MRCA | {tree.ptn_of[ancestral_node]} | {ancestor.event} | {ancestor.taxon}")
    headers = [f"alignment columns {start + 1}–{start + 4}" for start in columns]
    print(" | ".join(["Taxon", "accession", "subfamily", *headers]))
    preserved = 0
    for key in sorted(alignment, key=lambda leaf: tree.nodes[leaf].long_id):
        taxon, _, protein = tree.nodes[key].long_id.split("|")
        motifs = [alignment[key][start:start + 4] for start in columns]
        if all(re.fullmatch(r"PP[A-Z]Y", motif) for motif in motifs):
            preserved += 1
        print(" | ".join([taxon, protein.split("=")[-1], tree.subfamily_of[key], *motifs]))
    print(f"{preserved}/{len(alignment)} reference leaves retain PPxY at both corresponding sites.")


if __name__ == "__main__":
    main()
