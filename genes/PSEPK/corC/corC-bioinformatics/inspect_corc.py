"""Reproduce the CorC sequence, rule, localization and fitness comparisons."""
import argparse
import csv
import json
from pathlib import Path

import openpyxl
from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def record(path, accession):
    with path.open() as stream:
        entry = SwissProt.read(stream)
    if entry.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return entry


def sequences(inputs):
    native = record(Path(__file__).resolve().parents[1] / "corC-uniprot.txt", "Q88DN5")
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for acc in ["Q9HX36", "P0AE78"]:
        other = record(inputs / acc, acc)
        alignment = aligner.align(other.sequence, native.sequence)[0]
        counts = alignment.counts()
        print(acc, counts.identities, "identical /", counts.identities + counts.mismatches, "aligned pairs")
        if acc == "P0AE78":
            for feature in other.features:
                if feature.type == "BINDING" and feature.qualifiers.get("ligand") == "AMP":
                    pos = int(feature.location.start)
                    col = list(alignment.indices[0]).index(pos)
                    idx = alignment.indices[1, col]
                    target = "gap" if idx < 0 else f"{native.sequence[idx]}{idx + 1}"
                    print(f"{other.sequence[pos]}{pos + 1} -> {target}")
    for acc in ["P0AE45", "P37908", "P76389"]:
        entry = record(inputs / acc, acc)
        print(acc, sum(f.type == "TRANSMEM" for f in entry.features), "transmembrane features")


def branches(obj, lineage=()):
    if isinstance(obj, list):
        for item in obj:
            yield from branches(item, lineage)
    elif isinstance(obj, dict):
        if "persistent_id" in obj:
            lineage = (*lineage, obj["persistent_id"])
            yield obj, lineage
        for value in obj.values():
            yield from branches(value, lineage)


def sources(inputs):
    for node, path in branches(json.loads((inputs / "tree").read_text())):
        if any(acc in node.get("node_name", "") for acc in ["Q9HX36", "P0AE78", "P0AE45", "P37908", "P76389"]):
            print(node["node_name"], " > ".join(path))
    domains = json.loads((inputs / "dom-Q88DN5").read_text())["results"]
    for entry in domains:
        spans = [f"{frag['start']}-{frag['end']}" for loc in entry["proteins"][0]["entry_protein_locations"]
                 for frag in loc["fragments"]]
        print(entry["metadata"]["accession"], ", ".join(spans))
    rule = json.loads((inputs / "rule.json").read_text())
    for group in rule["mainRule"]["conditionSets"]:
        values = [v["value"] for c in group["conditions"] for v in c["conditionValues"]]
        if set(values) == {"IPR005170", "IPR036318"}:
            print(rule["uniRuleId"], values, rule["mainRule"]["annotations"][0]["dbReference"]["id"])


def measurements(inputs, fitness):
    book = openpyxl.load_workbook(inputs / "mSystems.00808-19-st003.xlsx", read_only=True, data_only=True)
    rows = iter(book["Average ratio and clustering"].values)
    headers = next(rows)
    for i, values in enumerate(rows, start=2):
        row = dict(zip(headers, values))
        if row["protein_id"] == "P0AE78":
            print("Table S3 row", i, row["protein_id"], row["kmeans_rep"], row["kmeans_rep2"],
                  row["localization (sucrose gradient)"])
            break
    else:
        raise ValueError("P0AE78 missing from Table S3")
    book.close()
    with (fitness / "updated_sample_table.csv").open(newline="") as stream:
        descriptions = {r["expName"]: r["expDesc"] for r in csv.DictReader(stream)}
    with (fitness / "rb_tn_Seq_332.csv").open(newline="") as stream:
        row = next(r for r in csv.DictReader(stream) if r["locusId"] == "PP_4789")
    values = sorted((float(v), k) for k, v in row.items() if k != "locusId" and v not in {"", "NA"})
    print(len(values), "growth measurements")
    for value, name in values:
        if descriptions[name] == "Propandiamine (N)":
            print(name, value, descriptions[name])
    for value, name in (values[0], values[-1]):
        print(name, value, descriptions[name])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="Source files listed in RESULTS.md")
    parser.add_argument("fitness", type=Path, help="Borchert et al. raw_data directory")
    args = parser.parse_args()
    sequences(args.inputs)
    sources(args.inputs)
    measurements(args.inputs, args.fitness)
