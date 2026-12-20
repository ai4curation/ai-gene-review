"""Compare the three KT2440 subunits with PA4911–PA4913 and extract native fitness."""
import argparse
import csv
import json
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices


HERE = Path(__file__).resolve().parent
PAIRS = (("braE", "PP_4865", "Q9HUQ2"), ("braD", "PP_4866", "Q9HUQ1"), ("PP_4867", "PP_4867", "Q9HUQ0"))
SUBSTRATES = {"L-Ornithine", "L-Leucine", "L-Isoleucine", "L-Valine", "L-Phenylalanine",
              "L-Alanine", "D-Alanine", "L-Serine", "L-Proline", "L-Threonine", "Glycine"}
LEAVES = {"PTHR11795": "PTN002273394", "PTHR30482": "PTN002412038"}


def placements(node):
    yield node
    children = node.get("children", {}).get("annotation_node", [])
    for child in children if isinstance(children, list) else [children]:
        yield from placements(child)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="Borchert et al. data/raw_data directory")
    parser.add_argument("--trees", type=Path, help="Directory containing the two PANTHER treeinfo JSON responses")
    args = parser.parse_args()
    refs = SeqIO.to_dict(SeqIO.parse(HERE / "comparators.fasta", "fasta"))
    align = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                            open_gap_score=-10, extend_gap_score=-0.5)
    for symbol, locus, acc in PAIRS:
        native = SeqIO.read(HERE.parents[1] / symbol / f"{symbol}-uniprot.txt", "swiss")
        counts = align.align(native.seq, refs[acc].seq)[0].counts()
        print(f"{locus} and {acc} share {counts.identities}/{counts.identities + counts.mismatches} identical aligned residue pairs.")
    for family, leaf in LEAVES.items():
        if args.trees:
            response = json.loads((args.trees / f"{family}.json").read_text())
        else:
            with urlopen(f"https://www.pantherdb.org/services/oai/pantherdb/treeinfo?family={family}", timeout=60) as stream:
                response = json.load(stream)
        tree = response["search"]
        node = next(n for n in placements(tree["tree_topology"]["annotation_node"]) if n["persistent_id"] == leaf)
        print(f"{family} {tree['product']['version']} {leaf} {node['tree_node_type']} {node['node_name']} {node['prop_sf_id']}")
    with (args.data / "rb_tn_Seq_332.csv").open(newline="") as file:
        scores = {r["locusId"]: r for r in csv.DictReader(file) if r["locusId"] in {p[1] for p in PAIRS}}
    print("| Experiment | Nitrogen source | PP_4865 | PP_4866 | PP_4867 |")
    print("| --- | --- | ---: | ---: | ---: |")
    with (args.data / "updated_sample_table.csv").open(newline="") as file:
        for r in csv.DictReader(file):
            if r["expGroup"] == "nitrogen source" and not r["condition_2"] and r["condition_1"] in SUBSTRATES:
                exp = r["expName"]
                values = [f"{float(scores[locus][exp]):.2f}" for _, locus, _ in PAIRS]
                print("|", " | ".join([exp, r["condition_1"], *values]), "|")


if __name__ == "__main__":
    main()
