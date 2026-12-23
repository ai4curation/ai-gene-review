"""Report model-aligned residues at the two mutagenesis sites in PTHR21392."""

from collections import Counter

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR21392"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    anchors = {"Q47319": (137, 140), "F4IL05": (144, 147), "Q8NBA8": (178, 181)}
    mapped = {}
    for accession, positions in anchors.items():
        node, = [leaf for leaf in leaves if tree.leaf(leaf).accession == accession]
        embedding = alignment.embedding(node)
        if embedding is None:
            raise ValueError(f"No full-sequence embedding for {accession}")
        columns = tuple(embedding.index((pos, True)) for pos in positions)
        pair = "".join(alignment.rows[node][column] for column in columns)
        if pair != "DW":
            raise ValueError(f"Expected D/W at {accession} {positions}, found {pair}")
        mapped[accession] = columns
    if len(set(mapped.values())) != 1:
        raise ValueError(f"The three anchors map to different columns: {mapped}")
    columns = mapped["Q47319"]
    totals = Counter()
    conserved = Counter()
    rows = []
    for node in leaves:
        residues = "".join(alignment.rows[node][c] for c in columns)
        sf = tree.subfamily_of[node].split(":")[-1]
        totals[sf] += 1
        conserved[sf] += residues == "DW"
        leaf = tree.leaf(node)
        rows.append((sf, leaf.organism, leaf.accession, tree.ptn_of[node], residues))

    print("# DTWD2 and TapT residue conservation")
    print()
    print(f"PANTHER {release.manifest()['release']}, {family}. "
          f"One-based model columns {columns[0] + 1} and {columns[1] + 1} "
          "map to E. coli Q47319 D137/W140, Arabidopsis F4IL05 D144/W147 and human Q8NBA8 D178/W181.")
    print()
    print(f"{sum(conserved.values())} of {len(rows)} leaves retain both D and W.")
    for sf in sorted(totals):
        print(f"{sf} retains both residues in {conserved[sf]} of {totals[sf]} leaves.")
    print()
    print("| Subfamily | Organism code | UniProt accession | PAINT leaf | Residue pair |")
    print("|---|---|---|---|---|")
    for row in sorted(rows):
        print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
