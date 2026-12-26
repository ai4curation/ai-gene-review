"""Compare KT2440 PP_1843 against assayed CorA proteins and recover its PANTHER source."""
import argparse
import csv
import json
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def compare(records):
    target = sequence(Path(__file__).resolve().parents[1] / "PP_1843-uniprot.txt", "Q88LT4")
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for acc in ("Q9WZ31", "P0A2R8", "Q88IP4", "Q88L50"):
        other = sequence(records / acc, acc)
        alignment = aligner.align(other, target)[0]
        counts = alignment.counts()
        print(f"{acc} vs PP_1843: {counts.identities}/{counts.identities+counts.mismatches} identical aligned residue pairs.")
        if acc == "Q9WZ31":
            indices = alignment.indices
            for position in (89, 253, 312, 313, 314):
                column = list(indices[0]).index(position - 1)
                index = int(indices[1, column])
                if index < 0:
                    raise ValueError(f"No target residue opposite position {position}")
                print(f"{other[position-1]}{position} aligns to {target[index]}{index+1}.")


def nodes(obj):
    if isinstance(obj, dict):
        yield obj
        for value in obj.values():
            yield from nodes(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from nodes(value)


def summarize(tree, fitness):
    node = next(n for n in nodes(json.loads(tree.read_text())) if n.get("persistent_id") == "PTN008207578")
    print(node["persistent_id"], node["tree_node_type"], node["event_type"], node["prop_sf_id"])
    for n in nodes(node["children"]):
        if n.get("tree_node_type") == "LEAF":
            print(n["node_name"])
    with (fitness / "updated_sample_table.csv").open(newline="") as stream:
        descriptions = {r["expName"]: r["expDesc"] for r in csv.DictReader(stream)}
    with (fitness / "rb_tn_Seq_332.csv").open(newline="") as stream:
        row = next(r for r in csv.DictReader(stream) if r["locusId"] == "PP_1843")
    values = sorted((float(v), name) for name, v in row.items() if name != "locusId" and v not in {"", "NA"})
    print(f"{len(values)} scored samples.")
    for value, name in (values[0], values[-1]):
        print(f"{name}: {value:.3f} ({descriptions[name]}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, help="UniProt flat files named by accession")
    parser.add_argument("tree", type=Path, help="PANTHER treeinfo JSON for PTHR46494")
    parser.add_argument("fitness", type=Path, help="Borchert et al. raw_data directory")
    args = parser.parse_args()
    compare(args.records)
    summarize(args.tree, args.fitness)
