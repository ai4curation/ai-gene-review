"""Compare KT2440 binding proteins, permeases and ATPases with experimentally studied systems."""

import argparse
import gzip
import json
from pathlib import Path
from urllib.request import Request, urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

FAMILY = "PTHR30472"
NODE = "PTN002020428"
COMPARISONS = {
    "Q88K73": ["P37028", "Q92XA6", "P15028"],
    "Q88K74": ["P06609", "Q92XA5", "P15030", "P15029"],
    "Q88K75": ["Q92XA4"],
}


def read_sequence(accession, directory):
    if directory:
        return SeqIO.read(directory / f"{accession}.txt", "swiss").seq
    with urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta", timeout=30) as response:
        return "".join(response.read().decode().splitlines()[1:])


def walk(node):
    yield node
    children = node.get("children", {}).get("annotation_node", [])
    for child in children if isinstance(children, list) else [children]:
        yield from walk(child)


def rank_native_hits(proteome_path, records):
    """Rank every native sequence by local alignment score for each Cbt donor."""
    opener = gzip.open if proteome_path.suffix == ".gz" else open
    with opener(proteome_path, "rt") as handle:
        # BLOSUM62 has no selenocysteine score. Use its unknown-residue score.
        proteins = [(r.id.split("|")[1], str(r.seq).replace("U", "X")) for r in SeqIO.parse(handle, "fasta")]
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print(f"Native proteome: {len(proteins)} sequences")
    for donor in ("Q92XA6", "Q92XA5", "Q92XA4"):
        query = read_sequence(donor, records)
        ranked = sorted(((aligner.score(query, seq), acc) for acc, seq in proteins),
                        key=lambda hit: (-hit[0], hit[1]))
        print(donor, *[f"{acc}:{score:g}" for score, acc in ranked[:3]], sep="\t")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--records", type=Path, help="Directory of UniProt flat files named by accession")
    parser.add_argument("--tree", type=Path, help="PANTHER treeinfo JSON for PTHR30472")
    parser.add_argument("--rank-proteome", type=Path, help="Rank CbtJ/K/L against a KT2440 UniProt FASTA or FASTA.gz and exit")
    args = parser.parse_args()
    if args.rank_proteome:
        rank_native_hits(args.rank_proteome, args.records)
        return
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print("Target\tComparator\tIdentical\tResidue pairs\tTarget length\tComparator length")
    for target, comparators in COMPARISONS.items():
        seq = read_sequence(target, args.records)
        for comparator in comparators:
            other = read_sequence(comparator, args.records)
            alignment = aligner.align(seq, other)[0]
            counts = alignment.counts()
            print(target, comparator, counts.identities, counts.identities + counts.mismatches,
                  len(seq), len(other), sep="\t")
    if args.tree:
        data = json.loads(args.tree.read_text())
    else:
        tree_request = Request(
            f"https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family={FAMILY}",
            headers={"User-Agent": "ai-gene-review/1.0 (+https://github.com/ai4curation/ai-gene-review)"},
        )
        with urlopen(tree_request, timeout=60) as response:
            data = json.load(response)
    tree = data["search"]
    print("PANTHER release", tree["product"]["version"])
    graft = next(n for n in walk(tree["tree_topology"]["annotation_node"]) if n["persistent_id"] == NODE)
    print(NODE, graft["tree_node_type"], graft["event_type"], graft["sf_id"])
    for annotation in graft["PANTHER_GO_SLIM_BP"].split(";"):
        if annotation:
            print(annotation)
    for leaf in walk(graft):
        if "node_name" in leaf:
            print(leaf["persistent_id"], leaf["node_name"])


if __name__ == "__main__":
    main()
