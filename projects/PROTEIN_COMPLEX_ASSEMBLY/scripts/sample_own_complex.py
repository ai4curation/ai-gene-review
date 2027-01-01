"""Draw the fixed random sample of own-complex mutant rows that was read by hand.

Prints the sampled rows in order. The judgements are in
``data/calibration_sample.yaml``; ``--check`` confirms that file covers exactly
this sample and prints the tally.

Usage:
    uv run python projects/PROTEIN_COMPLEX_ASSEMBLY/scripts/sample_own_complex.py --check
"""

import csv
import random
from collections import Counter
from pathlib import Path

import typer
import yaml

DATA = Path(__file__).resolve().parent.parent / "data"


def draw(rows: list[dict], size: int, seed: int) -> list[dict]:
    """Sample IMP and IGI rows that cite a PMID.

    >>> rows = [{"evidence_type": "IMP", "supporting_references": "PMID:1"},
    ...         {"evidence_type": "IDA", "supporting_references": "PMID:2"}]
    >>> draw(rows, 1, 0) == rows[:1]
    True
    """
    pool = [r for r in rows
            if r["evidence_type"] in ("IMP", "IGI") and "PMID:" in r["supporting_references"]]
    return random.Random(seed).sample(pool, size)


def main(
    size: int = typer.Option(32), seed: int = typer.Option(31629),
    check: bool = typer.Option(False, help="Compare with the recorded judgements."),
) -> None:
    """Print the sample, or check the judgement file against it."""
    with (DATA / "own_complex_experimental.tsv").open() as fh:
        sample = draw(list(csv.DictReader(fh, delimiter="\t")), size, seed)
    keys = [(r["db_object_symbol"], r["ontology_class_ref"], r["supporting_references"])
            for r in sample]
    if not check:
        for r, key in zip(sample, keys):
            typer.echo("\t".join([r["database"], *key, r["label"]]))
        return
    judged = yaml.safe_load((DATA / "calibration_sample.yaml").read_text())["rows"]
    pairs = sorted((gene, term, ref) for gene, term, refs in keys
                   for ref in refs.split("|") if ref.startswith("PMID:"))
    if pairs != sorted((j["gene"], j["term_id"], j["reference"]) for j in judged):
        raise typer.BadParameter("calibration_sample.yaml does not match the sample")
    typer.echo(yaml.safe_dump(dict(Counter(j["verdict"] for j in judged)), sort_keys=True))


if __name__ == "__main__":
    typer.run(main)
