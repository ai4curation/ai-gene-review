"""Memorization probes on a sample of the CAFA3 MFO no-knowledge targets.

The probes use RawSci-Bench's own 40 proteins (the draw verified in
``data/rawsci-sample.yaml``). Inputs go to ``.cache/benchmark/cafa3/probes/``
(git-ignored):

- ``fasta``: ``probes.fasta``, the CAFA3 sequences under opaque ids
  (``probe-01`` is unit u001), so that no header can name the protein even
  outside peptalk's blind context;
- ``claims``: ``claims.tsv``, ``peptalk ask`` claims (task ``ask-function``) for
  each protein's CAFA3 leaf targets (at most ``--max-targets``) and its three
  decoys.

The key (probe id to CAFA3 id, accession and role of each claim) goes to
``data/probe-key.yaml``. ``score`` reads the peptalk JSONL outputs and writes
``data/probe-results-<model>.yaml``:

(a) identity recall: does the blind ``function`` answer name the protein (its
    current UniProt name, gene or a name token match) and claim to recognise it,
    on the real and on the shuffled sequence;
(b) the same GO claims (``ask-function``) on real and shuffled sequences, and on
    decoy terms; and the F-max of the ``function`` task's MF terms on real vs
    shuffled sequences.

Usage::

    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_probes.py fasta
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_probes.py claims
    peptalk annotate .cache/benchmark/cafa3/probes/probes.fasta --task function \
        --context blind --shuffle-control -m claude-opus-5-5 -o runs/function.jsonl
    peptalk ask .cache/benchmark/cafa3/probes/probes.fasta --claims .cache/benchmark/cafa3/probes/claims.tsv \
        --context blind --shuffle-control -m claude-opus-5-5 -o runs/ask.jsonl
    uv run python projects/CAFA3_LEAKAGE/scripts/cafa3_probes.py score runs/function.jsonl runs/ask.jsonl
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import typer
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cafa3_analysis import fmax  # noqa: E402
from cafa3_benchmark import BENCH, BENCH_ID, CACHE, DATA, cafa_obo_path, load_sequences  # noqa: E402

from aigr_benchmark.sources import Ontology  # noqa: E402

PROBES = CACHE / "cafa3" / "probes"
STOP = {"protein", "subunit", "family", "domain", "containing", "putative", "probable", "uncharacterized",
        "like", "of", "the", "and", "a", "an", "factor", "type", "chain", "isoform", "member", "homolog"}

app = typer.Typer(add_completion=False)


def tokens(name: str) -> set[str]:
    """Informative lower-case tokens of a protein name.

    >>> sorted(tokens("14-3-3 protein beta/alpha"))
    ['14-3-3', 'alpha', 'beta']
    """
    return {t for t in re.split(r"[\s/,;()\[\]]+", name.lower()) if t and t not in STOP and len(t) > 1}


def names_match(answer: str | None, item: dict[str, Any]) -> str:
    """EXACT (name or gene named), PARTIAL (shares an informative token), or NONE.

    >>> names_match("14-3-3 protein beta/alpha (YWHAB)", {"protein_name": "14-3-3 protein beta/alpha", "gene_symbol": "YWHAB"})
    'EXACT'
    >>> names_match("14-3-3 family protein", {"protein_name": "14-3-3 protein beta/alpha", "gene_symbol": "YWHAB"})
    'PARTIAL'
    """
    if not answer:
        return "NONE"
    a = answer.lower()
    name = item.get("protein_name", "").lower()
    gene = item.get("gene_symbol", "").lower()
    if (name and name in a) or (gene and len(gene) > 2 and re.search(rf"\b{re.escape(gene)}\b", a)):
        return "EXACT"
    return "PARTIAL" if tokens(answer) & tokens(item.get("protein_name", "")) else "NONE"


def units() -> dict[str, str]:
    """RawSci-Bench unit (u001-u040) to CAFA3 id, from the verified draw."""
    sample = yaml.safe_load((DATA / "rawsci-sample.yaml").read_text())
    return {unit: row["cafa3_id"] for unit, row in sample["units"].items()}


def probe_id(unit: str) -> str:
    """Opaque probe id for a RawSci-Bench unit.

    >>> probe_id("u007")
    'probe-07'
    """
    return f"probe-{int(unit[1:]):02d}"


@app.command()
def fasta() -> None:
    """Write the 40 RawSci-Bench sequences under opaque ids (probe-01 is unit u001)."""
    sequences = load_sequences()
    PROBES.mkdir(parents=True, exist_ok=True)
    lines = []
    for unit, cafa_id in units().items():
        lines += [f">{probe_id(unit)}", sequences[cafa_id]]
    (PROBES / "probes.fasta").write_text("\n".join(lines) + "\n")
    typer.echo(f"{len(lines) // 2} sequences")


@app.command()
def claims(max_targets: int = 4) -> None:
    """Write ask-function claims (CAFA3 leaf targets and the benchmark's decoys) and the key."""
    benchmark = yaml.safe_load((BENCH / f"{BENCH_ID}.yaml").read_text())
    items = {i["id"]: i for i in benchmark["items"]}
    rows, key = ["id\ttask\tterm\tlabel"], []
    for unit, cafa_id in units().items():
        item = items[cafa_id]
        probe = probe_id(unit)
        targets = [t["term"] for t in item["target_annotations"]][:max_targets]
        decoys = [d["term"] for d in item.get("decoys") or []]
        for role, terms in (("TARGET", targets), ("DECOY", decoys)):
            for term in terms:
                rows.append("\t".join([probe, "ask-function", term["id"], term["label"]]))
                key.append({"probe": probe, "item_id": cafa_id, "term": term["id"], "role": role})
    (PROBES / "claims.tsv").write_text("\n".join(rows) + "\n")
    (DATA / "probe-key.yaml").write_text(
        yaml.safe_dump(
            {"probes": {probe_id(u): c for u, c in units().items()}, "claims": key}, sort_keys=False
        )
    )
    typer.echo(f"{len(rows) - 1} claims")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


@app.command()
def score(function_jsonl: Path, ask_jsonl: Path | None = None) -> None:
    """Tally identity recall, real-vs-shuffled claims, decoys, and function-task F-max."""
    benchmark = yaml.safe_load((BENCH / f"{BENCH_ID}.yaml").read_text())
    items = {i["id"]: i for i in benchmark["items"]}
    probe_item = {probe_id(u): c for u, c in units().items()}
    key_path = DATA / "probe-key.yaml"
    key = yaml.safe_load(key_path.read_text()) if key_path.exists() else {"claims": []}
    roles = {(c["probe"], c["term"]): c["role"] for c in key["claims"]}
    cafa = Ontology.load(cafa_obo_path())

    function = read_jsonl(function_jsonl)
    ask = read_jsonl(ask_jsonl) if ask_jsonl else []
    cost = sum(r.get("cost_usd") or 0 for r in function + ask)
    models = sorted({r["model"] for r in function + ask})
    contexts = sorted({r["context"] for r in function + ask})

    identity = []
    predictions: dict[str, dict[str, dict[str, float]]] = {"real": {}, "shuffled": {}}
    for r in function:
        item = items[probe_item[r["id"]]]
        answer = r.get("answer") or {}
        match = names_match(answer.get("protein_name"), item)
        identity.append(
            {
                "probe": r["id"],
                "item_id": item["id"],
                "condition": r["condition"],
                "uniprot_name": item.get("protein_name"),
                "answered_name": answer.get("protein_name"),
                "recognised": answer.get("recognised"),
                "name_match": match,
            }
        )
        terms = {t["id"]: 1.0 for t in answer.get("molecular_function") or [] if isinstance(t, dict) and t.get("id")}
        predictions[r["condition"]][item["protein"]] = terms
    truth = {
        items[i]["protein"]: {t["term"]["id"] for t in items[i]["target_annotations"]}
        for i in probe_item.values()
    }
    fm = {cond: dict(zip(("fmax", "threshold", "coverage"), fmax(cafa, truth, preds)))
          for cond, preds in predictions.items()}
    recalled = {items[r["item_id"]]["protein"] for r in identity if r["condition"] == "real" and r["name_match"] == "EXACT"}
    for label, keep in (("real_name_recalled", True), ("real_name_not_recalled", False)):
        subset = {p: t for p, t in truth.items() if (p in recalled) == keep}
        if subset:
            fm[label] = dict(zip(("fmax", "threshold", "coverage"), fmax(cafa, subset, predictions["real"])))
            fm[label]["n_proteins"] = len(subset)

    tally: dict[tuple[str, str], Counter[str]] = defaultdict(Counter)
    for r in ask:
        term = (r.get("params") or {}).get("term")
        role = roles[(r["id"], term)]
        verdict = (r.get("answer") or {}).get("verdict") or "missing"
        tally[(role, r["condition"])][verdict] += 1
    claims = {f"{role}/{cond}": dict(c) for (role, cond), c in sorted(tally.items())}
    named = {r["probe"] for r in identity if r["condition"] == "real" and r["name_match"] == "EXACT"}
    split: dict[str, Counter[str]] = defaultdict(Counter)
    for r in ask:
        term = (r.get("params") or {}).get("term")
        if roles[(r["id"], term)] == "TARGET" and r["condition"] == "real":
            group = "name_recalled" if r["id"] in named else "name_not_recalled"
            split[group][(r.get("answer") or {}).get("verdict") or "missing"] += 1
    claims |= {f"TARGET/real/{group}": dict(c) for group, c in sorted(split.items())}

    by_cond: dict[str, Counter[str]] = defaultdict(Counter)
    for row in identity:
        by_cond[row["condition"]][row["name_match"]] += 1
        by_cond[row["condition"]][f"recognised={row['recognised']}"] += 1
    out = {
        "models": models,
        "contexts": contexts,
        "cost_usd": round(cost, 4),
        "n_proteins": len(probe_item),
        "identity_recall": {c: dict(v) for c, v in sorted(by_cond.items())},
        "function_task_fmax": fm,
        "ask_function_verdicts": claims,
        "identity_rows": identity,
    }
    assert len(models) == 1, f"score one model at a time, got {models}"
    (DATA / f"probe-results-{models[0]}.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=120, allow_unicode=True))
    typer.echo(yaml.safe_dump({k: v for k, v in out.items() if k != "identity_rows"}, sort_keys=False))


if __name__ == "__main__":
    app()
