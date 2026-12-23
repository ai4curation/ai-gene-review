"""Score annotation variants on curated and external gene sets against a reference variant.

Usage (from genesets-rs ``python/genesets-workflows``, so its environment and the
eval module are importable; set ``GENESETS_RS`` if the checkout is elsewhere)::

    uv run python enrichment_compare.py EVAL_DIR VARIANTS REFERENCE OUT_JSON

``VARIANTS`` is comma-separated and must include ``all`` and ``REFERENCE``.
Curated sets: expected core, confirmatory and mechanistic terms recovered, and
nonspecific hits, at adjusted p < 0.05. External sets: hits kept, their mean
information content and general-term fraction, and the same for hits lost
against ``REFERENCE``, for all sets and for those at least a quarter reviewed.
Writes ``EVAL_DIR/OUT_JSON``. Used with ``REFERENCE=all`` for the IBA
comparison and ``REFERENCE=aigr_base`` for the pair-matched control.
"""

import json
import math
import os
import sys
from collections import defaultdict
from pathlib import Path

GENESETS_RS = Path(os.environ.get("GENESETS_RS", "../.."))
sys.path.insert(0, str(GENESETS_RS / "scripts"))
import run_aigr_changeset_eval as m  # noqa: E402

BIN = GENESETS_RS / "target" / "release" / "genesets-rs"
GOLD_DIR = GENESETS_RS / ".corpus" / "curation" / "genesets"
GENERAL_TERM_SIZE = 1000


def curated(eval_dir: Path, variants: list[str]) -> dict:
    """Expected-term recovery per variant on the curated benchmark sets."""
    gold = m.load_gold(GOLD_DIR)
    nonspec = m.load_nonspecific(GOLD_DIR)
    members = m.read_gmt(eval_dir / "queries.gmt")
    sig = {}
    for v in variants:
        path = eval_dir / "runs" / "curated" / v / "results.tsv"
        path.parent.mkdir(parents=True, exist_ok=True)
        m.run_genesets(BIN, eval_dir, v, eval_dir / "queries.gmt", path, 0.05)
        sig[v] = {q: set(t) for q, t in m.read_results(path).items()}
    names = [n for n in members if n in gold and sig["all"].get(n)]
    out = {}
    for v in variants:
        tot = dict(core=0, confirmatory=0, mechanistic=0, nonspecific=0, hits=0)
        for n in names:
            hits = sig[v].get(n, set())
            core = set().union(*gold[n]["rec"].values()) if gold[n]["rec"] else set()
            tot["core"] += len(core & hits)
            for label in ("confirmatory", "mechanistic"):
                tot[label] += len(gold[n]["ins"].get(label, set()) & hits)
            tot["nonspecific"] += len(nonspec.get(n, set()) & hits)
            tot["hits"] += len(hits)
        out[v] = tot
        print("curated", v, tot, flush=True)
    return out


def breadth(eval_dir: Path, variants: list[str], reference: str) -> dict:
    """Hits kept and lost per variant on the external (unlabelled) gene sets."""
    anc = m.read_closure(eval_dir / "closure.tsv")
    size: dict[str, int] = defaultdict(int)
    for _gene, terms in m.read_pairs(eval_dir / "all" / "gene_terms.tsv").items():
        for t in m.propagate(terms, anc):
            size[t] += 1
    n_bg = len(m.read_ids(eval_dir / "background_all_goa_symbols.txt"))

    def ic(t: str) -> float:
        return -math.log2(max(size.get(t, 1), 1) / n_bg)

    cutoff = 0.05 / sum(1 for x in size.values() if x > 0)
    reviewed = m.read_ids(eval_dir / "reviewed_genes.txt")
    acc = {tier: {v: defaultdict(float) for v in variants} for tier in ("all_sets", "ge25")}
    for coll in sorted(p.name for p in (eval_dir / "breadth").iterdir() if (p / "queries.gmt").exists()):
        queries = eval_dir / "breadth" / coll / "queries.gmt"
        members = m.read_gmt(queries)
        sig = {}
        for v in variants:
            path = eval_dir / "runs" / f"breadth_{coll}" / v / "results_perset.tsv"
            path.parent.mkdir(parents=True, exist_ok=True)
            m.run_genesets(BIN, eval_dir, v, queries, path, None, cutoff)
            sig[v] = {k: set(t) for k, t in m.read_results(path).items()}
        for n, genes in members.items():
            tiers = ["all_sets"] + (["ge25"] if len(genes & reviewed) / len(genes) >= 0.25 else [])
            ref_hits = sig[reference].get(n, set())
            for v in variants:
                hits = sig[v].get(n, set())
                lost = ref_hits - hits
                for tier in tiers:
                    a = acc[tier][v]
                    a["sets"] += 1
                    a["sets_with_hits"] += 1 if hits else 0
                    a["hits"] += len(hits)
                    a["kept_ic_sum"] += sum(ic(t) for t in hits)
                    a["kept_general"] += sum(size.get(t, 0) > GENERAL_TERM_SIZE for t in hits)
                    a["lost"] += len(lost)
                    a["lost_ic_sum"] += sum(ic(t) for t in lost)
                    a["lost_general"] += sum(size.get(t, 0) > GENERAL_TERM_SIZE for t in lost)
        print("breadth done", coll, flush=True)
    out: dict = {}
    for tier, by_variant in acc.items():
        for v, a in by_variant.items():
            out.setdefault(tier, {})[v] = {
                "sets": int(a["sets"]),
                "sets_with_hits": int(a["sets_with_hits"]),
                "hits": int(a["hits"]),
                "kept_mean_ic": round(a["kept_ic_sum"] / a["hits"], 3) if a["hits"] else None,
                "kept_general_frac": round(a["kept_general"] / a["hits"], 4) if a["hits"] else None,
                f"lost_vs_{reference}": int(a["lost"]),
                "lost_mean_ic": round(a["lost_ic_sum"] / a["lost"], 3) if a["lost"] else None,
                "lost_general_frac": round(a["lost_general"] / a["lost"], 4) if a["lost"] else None,
            }
    return out


def main(eval_dir: Path, variants: list[str], reference: str, out_name: str) -> None:
    """Run both arms and write the JSON report."""
    report = {"reference": reference, "curated": curated(eval_dir, variants), "breadth": breadth(eval_dir, variants, reference)}
    (eval_dir / out_name).write_text(json.dumps(report, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2].split(","), sys.argv[3], sys.argv[4])
