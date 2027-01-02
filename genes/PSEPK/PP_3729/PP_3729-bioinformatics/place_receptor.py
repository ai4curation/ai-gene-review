"""Place Q88GJ3 on each edge of the fixed PANTHER 19 PTHR35936 tree by parsimony."""

from io import StringIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from Bio import SeqIO
import numpy as np

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


FAMILY = "PTHR35936"
AMINO_ACIDS = np.array(list("ACDEFGHIKLMNPQRSTVWY"))


def align_query(reference, sequence):
    with TemporaryDirectory() as directory:
        query = Path(directory) / "query.fa"
        query.write_text(f">Q88GJ3\n{sequence}\n")
        alignment = Path(directory) / "reference.fa"
        alignment.write_text("".join(f">{k}\n{v}\n" for k, v in reference.items()))
        result = subprocess.check_output(
            ["mafft", "--thread", "1", "--quiet", "--amino", "--add", str(query),
             "--keeplength", str(alignment)], text=True,
        )
    rows = {r.id: str(r.seq).upper() for r in SeqIO.parse(StringIO(result), "fasta")}
    target = rows.pop("Q88GJ3")
    assert rows == reference
    return target


def leaf_cost(row):
    """Gaps allow any state. At an observed residue only that amino acid is allowed."""
    residues = np.array(list(row))[:, None]
    return np.where((residues == AMINO_ACIDS) | (residues == "-"), 0, 1000)


def edge_cost(cost):
    """Minimum cost seen from the other end of a one-substitution edge."""
    return np.minimum(cost, cost.min(axis=1, keepdims=True) + 1)


def placement_costs(tree, reference, query):
    # Inside and outside costs evaluate the unmodified multifurcating tree.
    ordered = sorted(tree.nodes, key=tree.depth)
    inside = {}
    for node in reversed(ordered):
        children = tree.nodes[node].children
        inside[node] = (sum(edge_cost(inside[c]) for c in children)
                        if children else leaf_cost(reference[node]))
    outside = {tree.root: np.zeros_like(inside[tree.root])}
    baseline = inside[tree.root].min(axis=1)
    query_cost = edge_cost(leaf_cost(query))
    extra = {}
    for parent in ordered:
        for child in tree.nodes[parent].children:
            from_parent = outside[parent] + inside[parent] - edge_cost(inside[child])
            outside[child] = edge_cost(from_parent)
            # Insert a new node on this edge and attach the query as its third neighbor.
            at_join = edge_cost(from_parent) + edge_cost(inside[child])
            assert np.array_equal(at_join.min(axis=1), baseline)
            extra[child] = (at_join + query_cost).min(axis=1) - baseline
    return extra


def main():
    release = PantherRelease(DEFAULT_DB)
    assert release.manifest()["release"] == "19.0"
    tree = release.tree(FAMILY)
    references = release.alignment(FAMILY)
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "PP_3729-uniprot.txt", "swiss")
    assert target.id == "Q88GJ3" and target.annotations["sequence_version"] == 1
    assert tree.find_leaf("UniProtKB:Q88GJ3") is None
    query = align_query(references, target.seq)
    extra = placement_costs(tree, references, query)
    print(f"{len(references)} reference leaves, {len(extra)} edges, "
          f"{len(query)} columns, {len(query.replace('-', ''))} aligned query residues")
    scores = {edge: int(per_site.sum()) for edge, per_site in extra.items()}
    best = min(scores, key=scores.get)
    leaves = sorted(tree.nodes[leaf].long_id.split("|")[-1] for leaf in tree.leaves_below(best))
    print("Best edge descendants: " + ", ".join(leaves))
    for edge, score in sorted(scores.items(), key=lambda x: (x[1], x[0]))[:10]:
        print(f"{score:3}  {tree.ptn_of[tree.nodes[edge].parent]} -> {tree.ptn_of[edge]} "
              f"({edge}, {len(tree.leaves_below(edge))} descendant leaves)")
    for acc in ("P0AEM9", "P0AEQ3", "P0AEU0"):
        leaf = tree.find_leaf("UniProtKB:" + acc)
        print(f"{acc}: " + " -> ".join(tree.ptn_of[n] for n in tree.lineage(leaf)))


if __name__ == "__main__":
    main()
