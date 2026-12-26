#!/usr/bin/env python3
"""Extract the curated causal-activity graph from the cached S. cerevisiae GO-CAMs.

This materializes exactly what the "virtual yeast" Perspective (Nature 655, 2026) asks for
and then does NOT use: an ontology/knowledge graph "encoding causal relationships among
genes, pathways and organelles", hand-curated, with ECO evidence and PMID provenance. A
GO-CAM already is that graph: each activity is (gene product) --enables--> (molecular
function) --occurs_in--> (cellular location) --part_of--> (biological process), and
activities are linked by typed RO causal relations (directly positively/negatively
regulates, provides input for, causally upstream of, ...).

Nodes (gene/MF/BP/CC labels) are joined from gocams/index.tsv; causal EDGES (activity ->
predicate -> downstream activity, with evidence) are parsed from each model's -src.yaml,
since the index has no edges. Nothing is hardcoded or invented.

RO predicate labels were resolved via the OLS MCP (ontology lookup), not guessed:
  RO:0002411 causally upstream of          RO:0002629 directly positively regulates
  RO:0002413 provides input for            RO:0002630 directly negatively regulates
  RO:0002304 causally upstream of, +effect RO:0002305 causally upstream of, -effect
  RO:0012009 constitutively upstream of    RO:0012010 removes input for

Run: python3 extract_gocam_causal_graph.py [--gocams gocams] [--taxon NCBITaxon:559292]
       [--out-edges projects/VIRTUAL_YEAST/yeast_gocam_causal_edges.tsv]
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import Counter, defaultdict

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required")

RO_LABELS = {  # resolved via OLS; see module docstring
    "RO:0002411": "causally upstream of",
    "RO:0002629": "directly positively regulates",
    "RO:0002413": "provides input for",
    "RO:0002630": "directly negatively regulates",
    "RO:0002304": "causally upstream of, positive effect",
    "RO:0002305": "causally upstream of, negative effect",
    "RO:0012009": "constitutively upstream of",
    "RO:0012010": "removes input for",
}
# Sign grouping for summary (based on the resolved RO semantics).
POSITIVE = {"RO:0002629", "RO:0002304", "RO:0002413", "RO:0012009"}
NEGATIVE = {"RO:0002630", "RO:0002305", "RO:0012010"}
NEUTRAL = {"RO:0002411"}


def load_index(index_path: str, taxon: str):
    """activity_id -> node dict; and the set of model_ids for the taxon."""
    node = {}
    models = set()
    with open(index_path) as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["taxon"] != taxon:
                continue
            models.add(row["model_id"])
            node[row["activity_id"]] = {
                "gene": row["gene_product"],
                "gene_label": (row["gene_label"] or "").replace(" Scer", "").strip(),
                "mf": row["molecular_function"],
                "mf_label": row["mf_label"],
                "bp": row["biological_process"],
                "bp_label": row["bp_label"],
                "cc_label": row["cc_label"],
            }
    return node, models


def iter_causal_edges(gocams_dir: str, model_id: str):
    path = os.path.join(gocams_dir, model_id, f"{model_id}-src.yaml")
    if not os.path.exists(path):
        return
    try:
        doc = yaml.safe_load(open(path)) or {}
    except yaml.YAMLError as e:
        print(f"WARN unparseable {path}: {e}", file=sys.stderr)
        return
    title = doc.get("title", "")
    for act in doc.get("activities") or []:
        up = act.get("id")
        for ca in act.get("causal_associations") or []:
            pred = ca.get("predicate")
            down = ca.get("downstream_activity")
            if not pred or not down:
                continue
            ev = ca.get("evidence") or []
            ecos = ";".join(sorted({e.get("term", "") for e in ev if e.get("term")}))
            refs = ";".join(sorted({e.get("reference", "") for e in ev if e.get("reference")}))
            yield title, up, pred, down, ecos, refs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gocams", default="gocams")
    ap.add_argument("--taxon", default="NCBITaxon:559292")
    ap.add_argument("--out-edges",
                    default="projects/VIRTUAL_YEAST/yeast_gocam_causal_edges.tsv")
    args = ap.parse_args()

    node, models = load_index(os.path.join(args.gocams, "index.tsv"), args.taxon)
    if not models:
        print("No models for taxon (inconclusive).")
        return

    edges = []
    pred_counts = Counter()
    gene_pairs = set()
    out_degree = Counter()
    with_ref = 0
    for m in sorted(models):
        for title, up, pred, down, ecos, refs in iter_causal_edges(args.gocams, m):
            u, d = node.get(up, {}), node.get(down, {})
            edges.append({
                "model_id": m, "model_title": title,
                "upstream_activity": up,
                "upstream_gene": u.get("gene", ""), "upstream_gene_label": u.get("gene_label", ""),
                "upstream_mf": u.get("mf", ""), "upstream_mf_label": u.get("mf_label", ""),
                "upstream_location": u.get("cc_label", ""),
                "predicate": pred, "predicate_label": RO_LABELS.get(pred, pred),
                "downstream_activity": down,
                "downstream_gene": d.get("gene", ""), "downstream_gene_label": d.get("gene_label", ""),
                "downstream_mf": d.get("mf", ""), "downstream_mf_label": d.get("mf_label", ""),
                "evidence_eco": ecos, "evidence_ref": refs,
            })
            pred_counts[pred] += 1
            if u.get("gene_label") and d.get("gene_label"):
                gene_pairs.add((u["gene_label"], pred, d["gene_label"]))
                out_degree[u["gene_label"]] += 1
            if refs:
                with_ref += 1

    n = len(edges)
    models_with_edges = len({e["model_id"] for e in edges})
    print(f"# Yeast GO-CAM causal graph  (taxon {args.taxon})")
    print(f"# models (total / with >=1 causal edge): {len(models)} / {models_with_edges}")
    print(f"# causal activity->activity edges: {n}")
    print(f"# distinct (gene, predicate, gene) causal triples: {len(gene_pairs)}")
    if n:
        print(f"# edges with a PMID reference: {with_ref} ({100*with_ref/n:.0f}%)")
    print(f"\n# Predicate distribution (sign)")
    for pred, c in pred_counts.most_common():
        sign = "+" if pred in POSITIVE else "-" if pred in NEGATIVE else "o"
        print(f"  {c:3d}  [{sign}] {pred}\t{RO_LABELS.get(pred, pred)}")

    print(f"\n# Top regulator genes by causal out-degree")
    for g, c in out_degree.most_common(12):
        print(f"  {c:2d}\t{g}")

    if args.out_edges:
        os.makedirs(os.path.dirname(args.out_edges), exist_ok=True)
        cols = ["model_id", "model_title", "upstream_gene", "upstream_gene_label",
                "upstream_mf", "upstream_mf_label", "upstream_location",
                "predicate", "predicate_label",
                "downstream_gene", "downstream_gene_label", "downstream_mf",
                "downstream_mf_label", "evidence_eco", "evidence_ref",
                "upstream_activity", "downstream_activity"]
        with open(args.out_edges, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
            w.writeheader()
            w.writerows(edges)
        print(f"\n# wrote {n} edges -> {args.out_edges}", file=sys.stderr)


if __name__ == "__main__":
    main()
