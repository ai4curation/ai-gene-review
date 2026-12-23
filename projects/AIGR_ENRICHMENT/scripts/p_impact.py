"""Per-set p-values and ranks of every curated expected term, for each annotation variant.

Runs genesets-rs unfiltered on the curated benchmark queries, keeps only the raw p and
the rank (1 = best) of each gold-labelled term in its own set, and writes one TSV row
per (variant, set, term). Terms the engine does not report (overlap < 2) get p = 1 and
rank = number of tested terms + 1.

Usage (from genesets-rs ``python/genesets-workflows``)::

    uv run python p_impact.py EVAL_DIR VARIANT[,VARIANT...]

Appends to ``EVAL_DIR/p_impact.tsv``; ``summarize_p_impact.py`` turns it into
``results/p_impact_summary.json``.
"""
import csv
import os
import sys
from collections import defaultdict
from pathlib import Path

import yaml

GENESETS_RS = Path(os.environ.get("GENESETS_RS", "../.."))
sys.path.insert(0, str(GENESETS_RS / "scripts"))
import run_aigr_changeset_eval as m  # noqa: E402

E2 = Path(sys.argv[1])
VARIANTS = sys.argv[2].split(",")
BIN = GENESETS_RS / "target" / "release" / "genesets-rs"
GD = GENESETS_RS / ".corpus" / "curation" / "genesets"

members = m.read_gmt(E2 / "queries.gmt")
gold: dict[str, dict[str, tuple[str, str]]] = {}
collection: dict[str, str] = {}
for f in sorted(GD.glob("*.yaml")):
    d = yaml.safe_load(f.read_text())
    n = d.get("gene_set_name")
    if n not in members:
        continue
    collection[n] = str(d.get("collection", ""))
    gold[n] = {a["term"]["id"]: (a.get("category") or "", str(a.get("insight") or ""))
               for a in d.get("associations") or [] if a.get("category")}

out_path = E2 / "p_impact.tsv"
new = not out_path.exists()
with out_path.open("a") as out:
    w = csv.writer(out, delimiter="\t", lineterminator="\n")
    if new:
        w.writerow(["variant", "gene_set", "collection", "term_id", "category", "insight", "p_value", "rank", "n_tested"])
    for v in VARIANTS:
        tmp = E2 / "runs" / "pimpact" / v / "unfiltered.tsv"
        tmp.parent.mkdir(parents=True, exist_ok=True)
        m.run_genesets(BIN, E2, v, E2 / "queries.gmt", tmp, None)
        gp: dict[str, dict[str, float]] = defaultdict(dict)
        with tmp.open() as fh:  # pass 1: p of gold terms
            for row in csv.DictReader(fh, delimiter="\t"):
                q, t = row["query_id"], row["target_id"]
                if t in gold.get(q, ()):
                    gp[q][t] = float(row["p_value"])
        better: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        tested: dict[str, int] = defaultdict(int)
        with tmp.open() as fh:  # pass 2: rank = 1 + terms with a strictly smaller p
            for row in csv.DictReader(fh, delimiter="\t"):
                q = row["query_id"]
                if q not in gold:
                    continue
                tested[q] += 1
                p = float(row["p_value"])
                for t, pt in gp[q].items():
                    if p < pt:
                        better[q][t] += 1
        for q, terms in gold.items():
            for t, (cat, ins) in terms.items():
                p = gp[q].get(t)
                rank = better[q][t] + 1 if p is not None else tested[q] + 1
                w.writerow([v, q, collection[q], t, cat, ins, p if p is not None else 1.0, rank, tested[q]])
        out.flush()
        tmp.unlink()
        print("done", v, flush=True)
