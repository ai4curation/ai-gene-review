"""Benchmark description and benchmark x method x metric grid for the AIGR enrichment study.

Reads an eval directory prepared by genesets-rs ``scripts/prepare_aigr_changeset_eval.py``
and scored by ``enrichment_compare.py`` and ``p_impact.py`` (cached runs under
``runs/``, per-term p-values in ``p_impact.tsv``) plus the curated gene-set corpus,
and writes one JSON with:

- ``benchmarks``: one row per collection, with provenance class, number of sets,
  median size in the background, median share of genes with an AIGR review, and
  (labelled corpus) target-term counts by insight.
- ``labelled``: per provenance class and method, on the curated sets: (a) target
  terms recovered at Bonferroni-adjusted p < 0.05, (b) median rank of target terms
  among all terms tested and the share ranked in the top 10, (c) per-set median
  change in -log10 p against the full GOA. Targets are curated terms other than
  nonspecific and false associations; mechanistic targets are reported separately.
- ``unlabelled``: per provenance class and method, on the external sets: hits at
  a fixed per-set cutoff, hits kept against full GOA, mean information content
  of hits, and the share of hits on terms annotating more than 1,000 genes.

Usage::

    python benchmark_grid.py EVAL_DIR CORPUS_GENESETS_DIR OUT_JSON
"""

import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import yaml

METHODS = ["all", "aigr_base", "aigr_drop_moa", "iba_iea", "iba", "iba_aigr"]
NULLS = {"pairnull_moa": [f"pairnull_moa_{i:02d}" for i in range(5)], "rand_iba": [f"rand_iba_{i:02d}" for i in range(3)]}
NOT_TARGET = {"nonspecific", "false_association"}
GENERAL_TERM_SIZE = 1000

# Provenance of each collection: measured (one study's expression, screen or genetic
# data), knowledge (compiled from literature or pathway databases), computational
# (motif predictions or modules mined from expression compendia).
CORPUS_PROVENANCE = {"H": "knowledge", "C5:HPO": "knowledge", "CTD:chem_gene_ixns": "knowledge", "C4:CM": "computational"}
EXTERNAL_PROVENANCE = {
    "c3_regulatory": "computational", "c7_immunologic": "measured", "c8_celltype": "measured",
    "cgp_other": "measured", "chem": "measured", "onco": "measured", "cp_pathways": "knowledge",
    "hallmark": "knowledge", "reactome": "knowledge", "sc_allen_brain_human": "measured",
    "sc_tabula_sapiens": "measured", "sc_cellmarker2024": "knowledge", "sc_hubmap_augmented": "knowledge",
}


def corpus_provenance(collection: str) -> str:
    """Provenance class of a curated-corpus collection.

    >>> corpus_provenance("C2:CP:KEGG_LEGACY"), corpus_provenance("LIT:GENETIC"), corpus_provenance("C4:CM")
    ('knowledge', 'measured', 'computational')
    """
    if collection in CORPUS_PROVENANCE:
        return CORPUS_PROVENANCE[collection]
    return "knowledge" if collection.startswith("C2:CP") else "measured"


def external_provenance(collection: str, set_name: str, corpus_collection: dict[str, str]) -> tuple[str, str]:
    """(benchmark label, provenance class) of one external set."""
    if collection == "benchmark":
        c = corpus_collection.get(set_name, "unknown")
        return f"corpus {c}", corpus_provenance(c)
    if collection == "c4_cancer_modules":
        return ("c4_3ca", "measured") if set_name.startswith("GAVISH_3CA") else ("c4_modules", "computational")
    return collection, EXTERNAL_PROVENANCE[collection]


def read_gmt(path: Path) -> dict[str, set[str]]:
    """Gene set name -> genes."""
    out = {}
    for line in path.read_text().splitlines():
        parts = line.split("\t")
        if len(parts) > 2:
            out[parts[0]] = set(parts[2:])
    return out


def read_ids(path: Path) -> set[str]:
    """Ids from a one-column file with a header line."""
    return {x.strip() for x in path.read_text().splitlines()[1:] if x.strip()}


def read_hits(path: Path) -> dict[str, set[str]]:
    """Query -> significant term ids from a genesets-rs results table."""
    out: dict[str, set[str]] = defaultdict(set)
    with path.open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            out[r["query_id"]].add(r["target_id"])
    return out


def term_sizes(eval_dir: Path) -> dict[str, int]:
    """Propagated number of genes per term under the full GOA."""
    anc: dict[str, set[str]] = defaultdict(set)
    with (eval_dir / "closure.tsv").open() as fh:
        for r in csv.reader(fh, delimiter="\t"):
            if len(r) >= 2 and r[0].startswith("GO:"):
                anc[r[0]].add(r[1])
    genes: dict[str, set[str]] = defaultdict(set)
    with (eval_dir / "all" / "gene_terms.tsv").open() as fh:
        next(fh)
        for line in fh:
            g, t = line.rstrip("\n").split("\t")[:2]
            genes[g].add(t)
    size: dict[str, int] = defaultdict(int)
    for terms in genes.values():
        for t in set().union(*(anc.get(x, set()) | {x} for x in terms)):
            size[t] += 1
    return size


def neglog10(p: float) -> float:
    """-log10 p with a floor."""
    return -math.log10(max(p, 1e-300))


def labelled(eval_dir: Path, corpus: dict) -> dict:
    """Metrics a-c on the curated sets, by provenance class and method."""
    rows: dict[str, dict[tuple[str, str], tuple[float, int]]] = defaultdict(dict)
    meta: dict[tuple[str, str], tuple[str, str, str]] = {}
    with (eval_dir / "p_impact.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            key = (r["gene_set"], r["term_id"])
            rows[r["variant"]][key] = (float(r["p_value"]), int(r["rank"]))
            meta[key] = (corpus_provenance(r["collection"]), r["category"], r["insight"])
    targets = {k: v for k, v in meta.items() if v[1] not in NOT_TARGET}
    sets = {k[0] for k in targets}
    out: dict = {}
    variants = METHODS + [v for vs in NULLS.values() for v in vs]
    hits = {v: read_hits(eval_dir / "runs" / "curated" / v / "results.tsv") for v in variants}
    for cls in ["all", "measured", "knowledge", "computational"]:
        for subset in ["all_targets", "mechanistic"]:
            keys = [k for k, (prov, _c, ins) in targets.items()
                    if (cls == "all" or prov == cls) and (subset == "all_targets" or ins == "mechanistic")]
            if not keys:
                continue
            block = {"n_sets": len({k[0] for k in keys}), "n_targets": len(keys)}
            for v in variants:
                ranks = [rows[v][k][1] for k in keys]
                by_set: dict[str, list[float]] = defaultdict(list)
                for k in keys:
                    p0, p1 = rows["all"][k][0], rows[v][k][0]
                    if p0 < 1 or p1 < 1:
                        by_set[k[0]].append(neglog10(p1) - neglog10(p0))
                med = [statistics.median(d) for d in by_set.values()]
                block[v] = {
                    "recovered": sum(k[1] in hits[v].get(k[0], ()) for k in keys),
                    "median_rank": statistics.median(ranks),
                    "top10": round(sum(r <= 10 and rows[v][k][0] < 1 for r, k in zip(ranks, keys)) / len(keys), 4),
                    "median_delta_neglog10p": round(statistics.median(med), 3) if med else None,
                    "sets_weaker": sum(x < -0.5 for x in med),
                    "sets_stronger": sum(x > 0.5 for x in med),
                }
            out.setdefault(cls, {})[subset] = block
    out["_scored_sets"] = len(sets)
    return out


def unlabelled(eval_dir: Path, corpus_collection: dict[str, str], size: dict[str, int], n_bg: int) -> tuple[dict, list]:
    """Metric d on external sets by provenance class and method, plus the benchmark rows."""
    reviewed = read_ids(eval_dir / "reviewed_genes.txt")
    background = read_ids(eval_dir / "background_all_goa_symbols.txt")
    variants = METHODS + [v for vs in NULLS.values() for v in vs] + [f"rand_iba_{i:02d}" for i in (3, 4)]
    acc: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    bench: dict = defaultdict(lambda: {"sizes": [], "exposure": []})
    for cdir in sorted((eval_dir / "breadth").iterdir()):
        members = read_gmt(cdir / "queries.gmt")
        sig = {v: read_hits(eval_dir / "runs" / f"breadth_{cdir.name}" / v / "results_perset.tsv") for v in variants}
        for name, genes in members.items():
            label, prov = external_provenance(cdir.name, name, corpus_collection)
            g = genes & background
            bench[(label, prov)]["sizes"].append(len(g))
            bench[(label, prov)]["exposure"].append(len(g & reviewed) / len(g) if g else 0)
            for cls in ("all", prov):
                for v in variants:
                    h = sig[v].get(name, set())
                    a = acc[cls][v]
                    a["sets"] += 1
                    a["sets_with_hits"] += bool(h)
                    a["hits"] += len(h)
                    a["ic_sum"] += sum(-math.log2(max(size.get(t, 1), 1) / n_bg) for t in h)
                    a["general"] += sum(size.get(t, 0) > GENERAL_TERM_SIZE for t in h)
    out = {}
    for cls, by_v in acc.items():
        out[cls] = {v: {"sets": int(a["sets"]), "sets_with_hits": int(a["sets_with_hits"]), "hits": int(a["hits"]),
                        "hits_kept_vs_all": round(a["hits"] / by_v["all"]["hits"], 4),
                        "mean_ic": round(a["ic_sum"] / a["hits"], 3), "general_frac": round(a["general"] / a["hits"], 4)}
                    for v, a in by_v.items()}
    rows = [{"benchmark": label, "provenance": prov, "n_sets": len(b["sizes"]),
             "median_size": statistics.median(b["sizes"]), "median_reviewed_share": round(statistics.median(b["exposure"]), 3),
             "share_sets_ge25_reviewed": round(sum(x >= 0.25 for x in b["exposure"]) / len(b["exposure"]), 3)}
            for (label, prov), b in sorted(bench.items(), key=lambda kv: (kv[0][1], kv[0][0]))]
    return out, rows


def main(eval_dir: Path, corpus_dir: Path, out: Path) -> None:
    """Write the grid JSON."""
    corpus: dict[str, dict] = {}
    for f in sorted(corpus_dir.glob("*.yaml")):
        d = yaml.safe_load(f.read_text())
        ins = defaultdict(int)
        for a in d.get("associations") or []:
            if a.get("category") not in NOT_TARGET:
                ins[a.get("insight") or "unlabelled"] += 1
        corpus[d["gene_set_name"]] = {"collection": d.get("collection", "unknown"),
                                      "taxon": (d.get("taxon") or {}).get("label"), "insight": ins}
    corpus_collection = {k: v["collection"] for k, v in corpus.items()}
    size = term_sizes(eval_dir)
    n_bg = len(read_ids(eval_dir / "background_all_goa_symbols.txt"))
    unl, bench_rows = unlabelled(eval_dir, corpus_collection, size, n_bg)
    by_coll: dict = defaultdict(lambda: defaultdict(int))
    for v in corpus.values():
        c = by_coll[v["collection"]]
        c["sets"] += 1
        c["non_human_sets"] += v["taxon"] != "Homo sapiens"
        for k, n in v["insight"].items():
            c[f"targets_{k}"] += n
    report = {"benchmarks": bench_rows, "labelled_corpus": {k: dict(v) for k, v in sorted(by_coll.items())},
              "labelled": labelled(eval_dir, corpus), "unlabelled": unl}
    out.write_text(json.dumps(report, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
